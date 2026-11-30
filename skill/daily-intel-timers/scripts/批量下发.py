#!/usr/bin/env python3
"""
批量下发模板到定时任务 prompt。

用法:
  python3 批量下发.py status          # 只对比，不修改：报告每个任务的存档段落与模板是否一致
  python3 批量下发.py apply --yes     # 把 11 个任务的【存档要求】段落替换为模板渲染结果

原理:
  每份 prompt 的「存档要求」固定是最后一节。替换 = 找到 '【存档要求】' 截断 + 追加模板渲染结果。
  模板文件 /workspace/templates/存档要求.md 中的 {任务名} 按任务名渲染（任务名取 name 去掉（中英双语）后缀）。
"""
import json, subprocess, sys, re, os

SCRIPTS = "/root/.codebuddy/skills/automation-task-manager/scripts"
TEMPLATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "存档要求.md")
MARK = "【存档要求】"
MARK2 = "【存档与接力】"   # 新版模板段头
MARK0 = "【逐条机会点标注】"  # 模板最前段头（其后接【本篇机会点小结】）
SECTION_MARKS = [MARK, MARK2, MARK0, "【语言：", "【条目汇总表", "【机会点汇总表"]  # 模板可能以任一段开头，取最早出现者定位

# 11 个日报+机会点任务 ID（机会点任务的 prompt 结构不同，不在本脚本范围内）
TASK_IDS = ["12797241","12798183","12799919","12800851","12800341",
            "12802823","12798493","12802319","12801285","12801679","13369341","15144621","15144749","15217119","15217447","15217673","15217733","15672451","15802215","15868693","15868855","15871167","16171769","16173121","16173755","16173995","16535419","16590325","16631795"]

# 显式命名映射：任务ID → 归档文件短名（与 /workspace/daily/ 实际文件名保持一致）
SHORT_NAMES = {
    "12797241": "国内新闻",
    "12798183": "AI新闻",
    "12799919": "AI创业档案",
    "12800851": "科技前沿",
    "12800341": "个人创业观察",
    "12802823": "Agent落地方案",
    "12798493": "AI应用落地案例",
    "12802319": "AI硬件落地应用",
    "12801285": "大企业AI落地",
    "12801679": "AI硬件汇总",
    "13369341": "FDE落地案例",
    "15144621": "AI营销案例",
    "15144749": "AI电商案例",
    "15217119": "AI电商企业落地",
    "15217447": "AI电商小企业落地",
    "15217673": "AI营销企业落地",
    "15217733": "AI营销小企业落地",
    "15672451": "AI工业化场景",
    "15802215": "一人公司OPC落地",
    "15868693": "AI电商选品",
    "15868855": "FDE中小企业落地",
    "15871167": "FDE工厂落地",
    "16171769": "电商Agent落地方案",
    "16173121": "跨境电商Agent落地",
    "16173755": "工厂Agent落地",
    "16173995": "大厂Agent落地",
    "16535419": "美国出口情报",
    "16590325": "美国出口成功案例",
    "16631795": "欧洲出口成功案例",
}

def api(*args):
    import time
    last = None
    for attempt in range(4):
        r = subprocess.run(["./scheduler-api.sh", *args], cwd=SCRIPTS,
                           capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        last = r.stderr.strip()[:300]
        if "524" in last or "timeout" in last.lower():
            time.sleep(5 * (attempt + 1))   # 网关超时，退避后重试
            continue
        raise RuntimeError(last)
    raise RuntimeError(f"重试 4 次仍失败: {last}")

def get_task(tid):
    d = json.loads(api("get", "--id", tid))["data"]
    return d["name"], d["agentConfig"]["prompt"]

def short_name(name):
    return re.sub(r"（中英双语）$", "", name).replace("每日", "")

def render_template(tid, task_name):
    t = open(TEMPLATE_PATH, encoding="utf-8").read().rstrip("\n")
    short = SHORT_NAMES.get(tid) or re.sub(r"（中英双语）$", "", task_name).replace("每日", "")
    return t.replace("{任务名}", short)

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    tpl = open(TEMPLATE_PATH, encoding="utf-8").read()
    if "{任务名}" not in tpl:
        sys.exit("模板文件缺少 {任务名} 占位符")

    diff, same = [], []
    for tid in TASK_IDS:
        name, prompt = get_task(tid)
        i = min([x for x in (prompt.find(mk) for mk in SECTION_MARKS) if x >= 0], default=-1)
        if i < 0:
            diff.append((tid, name, "无存档/接力段落"))
            continue
        current = prompt[i:].rstrip("\n")
        expect = render_template(tid, name)
        if current == expect:
            same.append(tid)
        else:
            diff.append((tid, name, f"不一致（现 {len(current)} 字 / 模板 {len(expect)} 字）"))

    print(f"与模板一致: {len(same)} 个任务 {same if same else '（无）'}")
    if diff:
        print("与模板不一致:")
        for tid, name, why in diff:
            print(f"  {tid}  {name}  {why}")
    else:
        print("全部一致 ✓")

    if cmd == "apply":
        if "--yes" not in sys.argv:
            sys.exit("apply 需要显式 --yes 才会写入")
        for tid, name, why in diff:
            if why == "无存档/接力段落":
                print(f"  跳过 {tid}（无段落）")
                continue
            name, prompt = get_task(tid)
            cut = min([x for x in (prompt.find(mk) for mk in SECTION_MARKS) if x >= 0], default=-1)
            new_prompt = prompt[:cut] + render_template(tid, name)
            with open("/tmp/prompt_apply.txt", "w") as f:
                f.write(new_prompt)
            out = api("update", "--id", tid, "--prompt", open("/tmp/prompt_apply.txt").read())
            ok = json.loads(out).get("success")
            print(f"  {'✓' if ok else '✗'} 已更新 {tid} {name}")
        print("完成。请用 status 复核。")

if __name__ == "__main__":
    main()
