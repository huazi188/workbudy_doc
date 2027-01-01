# 2027-01-02 Agent 落地方案汇总

今天是隔天执行的执行日（校验输出 0），覆盖窗口为 2026-12-31 全天、2027-01-01 全天至 2027-01-02 早 7:15（过去 48 小时）；方案类按本专题 30 天口径补录窗口内外的完整设计文档，参考架构按「能否支撑具体业务」筛选、不按发布时间筛，每条均标注真实发布日期。共 8 条：国内 4 条（现成方案 3、参考架构 1）、国外 4 条（现成方案 3、参考架构 1）；已剔除只讲效果不讲方案的报道、产品通稿、通用 Agent 平台介绍、入门教程，以及与历史日报重复的 Dify 退款审批模板、LangChain 客服状态机、Google ADK 账单模板、Letta 集群架构等来源。

国内最值得照着搭的是第 1 条「六步研发工单分级思考编排」——把深度思考做成编排器状态机上的动态档位，仅 S2/S4 两跳开思考，思考 Token 从 3,440 压到 1,420（-58.7%）、端到端从 6,650 毫秒压到 3,365 毫秒（-49.4%），并把「缺参升档最多 2 次」写成熔断规则。国外最值得照着搭的是第 1 条「Jaypore Labs 角色栈」——用 111 行 Python Hook 把五个角色的越权命令拦在工具调用前，配 65 条自测、单一发布门禁与测试锁，10 天 1,166 次运行、312 个变更全部可核算成本。

## 条目汇总表

| # | 条目 | 关键事实（含数据） | 机会点摘要 | 标签 |
|---|---|---|---|---|
| 国1 | 研发工单分级思考 | 4 关 2 开使思考 Token 3,440→1,420，降 58.7%，耗时 6,650→3,365 毫秒 | 做思考档位路由中间件 | 【研发·华为云 ModelArts·openPangu-2.1-Pro/分级路由】 |
| 国2 | 售后退货防双单 | 黄金用例 20/20，171 项测试通过，检查点恢复 0/3→3/3，资格判定 3/21→21/21 | 做写路径门禁与幂等包 | 【客服售后·个人工程团队·FastAPI/LangGraph/FastMCP/MySQL/Qdrant】 |
| 国3 | 代码治理健康分闭环 | 净下线 300,105 行占 29.75%，健康度 53.5→69.1，循环依赖 56→10 | 做健康分与逐行证据服务 | 【研发·腾讯广告投放平台架构团队·静态分析/Agent 闭环】 |
| 国4 | 线索评分 A2A 路由 | 输出 0–100 分与 Hot/Warm/Cold 三档，4 个内部步骤，2026-12-30 更新 | 做线索评分模板本地化 | 【销售线索·Dify（LangGenius）·工作流/A2A·参考架构】 |
| 外1 | 角色 Hook 交付栈 | 10 天 1,166 次运行、312 个变更、约 2.45 亿 Token，Hook 111 行、65 例自测 | 做角色拒绝表与单一门禁 | 【研发·Jaypore Labs 客户项目·Claude Code/角色 Hook】 |
| 外2 | 六工位软件工厂 | 五任务三遍对比出厂 15/15，隔离校验 23/23 与 11/11，总付费 0.798 美元 | 做暗测试与草稿门模板 | 【研发·Alex Guardiola 个人工程实践·隔离容器/双模型评审】 |
| 外3 | 车险理赔确定性脊梁 | 自主结算上限 6,000 欧元、绝对硬顶 50,000 欧元，8,500 欧元理赔转人工 | 做理赔网关硬顶与证据链 | 【金融理赔·CNCF/Kairos·Kubernetes/A2A/MCP/SPIFFE】 |
| 外4 | 软件工厂三循环骨架 | 监控轮询 15 分钟、记忆 30 条、六角色三循环，四维 PR 结构化裁决 | 先启用 15 分钟监控环 | 【研发·Mastra·参考架构】 |

## 机会点汇总表

| # | 机会点 | 类别 | 赛道 | 启动成本 | 验证周期 | 第一步 | 证据来源 |
|---|---|---|---|---|---|---|---|
| 国1 | 做思考档位路由中间件 | 企业落地 | 研发效能 | 万元级 | 2 周 | 把现有工单六步标 OFF/ON，加升档两次熔断 | 本篇第 国1 条 |
| 国2 | 做写路径门禁与幂等包 | 企业落地 | 客服售后 | 万元级 | 2 周 | 在现有建单口加审批哈希与幂等键，回放 20 例 | 本篇第 国2 条 |
| 国3 | 做健康分与逐行证据服务 | 企业落地 | 研发治理 | 十万元级 | 1-3 个月 | 先跑六维扫描得基线分，试删 20 个零流量接口 | 本篇第 国3 条 |
| 国4 | 做线索评分模板本地化 | 企业落地 | 销售自动化 | 千元级 | 2 周 | 把 CRM 字段映射 score/tier 四变量，回放 30 条线索 | 本篇第 国4 条 |
| 外1 | 做角色拒绝表与单一门禁 | 企业落地 | 研发效能 | 千元级 | 2 周 | 把 CI 命令拆成 builder/release 两张拒绝表并自测 | 本篇第 外1 条 |
| 外2 | 做暗测试与草稿门模板 | 创业 | 研发交付工具 | 千元级 | 2 周 | 先建隐藏测试工位与只开草稿 PR 的门，跑五任务三遍 | 本篇第 外2 条 |
| 外3 | 做理赔网关硬顶与证据链 | 企业落地 | 金融风控 | 十万元级 | 1-3 个月 | 在支付网关前加 6,000/50,000 欧元双阈值与开关 | 本篇第 外3 条 |
| 外4 | 先启用 15 分钟监控环 | 企业落地 | 研发运维 | 千元级 | 2 周 | 接 GitHub+Sentry 跑 monitoringWorkflow 与健康报告 | 本篇第 外4 条 |

# 第一部分：国内

### 1. 研发工单按步开关深度思考：把六步排障压到 3.4 秒 【研发·华为云 ModelArts·openPangu-2.1-Pro/分级路由】

来源与性质：AI 智能体工作室（CSDN DevPress / ai6s.net），2027-01-01 23:58:01（窗口内），一手实测记录；文中引用的华为云 ModelArts openPangu-2.1-Pro 能力与最佳实践文档为一手产品依据。链接：https://ai6s.net/6b37ce22fab7a3703e0c4aed.html

**① 场景与边界**
- 干什么：跨端研发工单的六步排障与修复——拉构建日志、拆根因依赖、查鸿蒙 ArkTS 契约、生成昇腾算子补丁、静态契约校验、回写验证工单，由编排器按步决定开/关深度思考。
- 输入：研发工单（错误日志、目标模块、契约与工具参数），固定 `12.8K` 系统提示与工具 Schema 前缀。
- 输出：六步执行轨迹、工具调用账本（步数、思考 Token、缓存命中、耗时）、修复后的工单回执。
- 不干什么：不把未通过 JSON Schema 强校验的参数放给下游执行工具；单任务自动升档超过 2 次不继续自辩、直接熔断转人工；不动态打乱工具 Schema 键序（会击穿前缀缓存）；快通道不承担根因拆解与算子补丁生成。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| `fetch_build_log` | 拉取报错构建日志（S1，OFF） | 工单/构建标识 | 报错日志文本 |
| `plan_fix_dag` | 根因依赖拆解（S2，ON） | 报错日志 | 修复依赖 DAG |
| `read_ets_schema` | 检索鸿蒙 ArkTS 契约（S3，OFF） | 契约名/路径 | 契约文本 |
| `gen_ascend_patch` | 生成昇腾算子补丁（S4，ON） | 依赖 DAG + 契约 | 补丁与参数骨架 |
| `lint_patch_json` | 静态契约校验（S5，OFF） | 补丁 JSON | 校验通过/错误字段摘要 |
| `commit_ticket` | 回写验证工单（S6，OFF） | 校验结果 | 工单回执 |
| `diagnose_err` | 缺参时原位开思考诊断修复 | 上游 Schema 校验报错 | `repaired_args` |

**③ 编排流程**
```
固定 12.8K 系统提示+工具 Schema 按字典序序列化 → 前缀缓存
→ 思考档位路由器：tool_name ∈ {"plan_fix_dag","gen_ascend_patch","diagnose_err"} 或 escalated=True 则 ON，其余 OFF
→ Function Call 守卫执行 JSON Schema 强校验
   ├─ 通过 → 前缀续写进入下一步，escalated=False
   └─ 缺参/非法 → 不执行工具；注入报错字段摘要，强制 ON 调 diagnose_err
        → 用前缀续写以 OFF 重发目标工具 → escalated=False
→ 单任务升档累计 >2 次 → 熔断转人工
```
六步主干中仅 S2（640 思考 Token、1,180 毫秒）与 S4（780 思考 Token、1,340 毫秒）开思考；S1/S3/S5/S6 单步 160–320 毫秒。

**④ 关键配置**
```
prefix_tokens=12800                       # 原文：固定系统提示+工具 Schema
THINK_TOOLS={"plan_fix_dag","gen_ascend_patch","diagnose_err"}  # 原文
max_auto_escalations=2                    # 原文生产闸门：超过两次熔断转人工
schema_key_order=字典序固化               # 原文生产闸门：保证前缀字节级一致
cache_hits=5/6 (83.3%, 复用 64000 Token)  # 原文六步实测
timeout / max_retries / 温度 = 原方案未涉及
```

**⑤ 失败与兜底**
- 快通道漏填嵌套必填字段 → Schema 守卫拦截，不把脏参数下传；注入报错字段摘要并强制升档开思考单步修复，随后立刻切回 OFF（原文 Case 4：原始 4/5 → 修复 5/5，1,930 毫秒，返回 `RECOVERED_OK`）。
- 自动升档超过 2 次仍不过校验 → 熔断转人工排查，避免上下文与费用烧穿。
- 工具 Schema 键序漂移导致前缀命中率跌穿 → 注册到编排器的 Schema 一律按名称字典序固化后再序列化。
- 人工介入点：熔断后的工单排查与升档策略调整。

**⑥ 验收指标**

| 指标 | 目标值（原文实测口径） |
|---|---|
| JSON Schema 合法率 | 6/6（100.0%）；缺参自愈路径 5/5 |
| 前缀缓存命中率 | 5/6（83.3%，累计复用 64,000 Token） |
| 思考 Token | 1,420（全开基线 3,440，降 58.7%） |
| 端到端耗时 | 3,365 毫秒（全开基线 6,650 毫秒，降 49.4%） |
| 纯查表快通道 | 3 步 660 毫秒、294 Token、Schema 3/3 |
| 线上任务完成率、单任务成本 | 原方案未涉及 |

**机会点**：给用国产模型跑多步研发工单的团队做「思考档位路由器」中间件——第一步把现有工单的确定性步骤标成 OFF、核心推理两跳标成 ON，在网关加「最多升档 2 次」熔断，用 6 步工单跑一遍对比思考 Token 与端到端耗时。

### 2. 家电售后退货与维修工单：审批哈希加幂等键，超时重放不建双单 【客服售后·个人工程团队·FastAPI/LangGraph/FastMCP/MySQL/Qdrant】

来源与性质：CSDN DevPress 作者 qazwsx1475369《智能客服 Agent 实践：超时重试建出两张退货单之后》，2026-12-17 20:58:57，一手工程实现（含 `experiment_report.md` 与 `亮点证据表.md` 的对照实验数字）。链接：https://devpress.csdn.net/aibjcy/6b23dc9a40858c2d8822c621.html

**① 场景与边界**
- 干什么：家电售后退货与维修办理——意图分类、缺槽追问、查订单与保修制度、生成步骤计划、审批后幂等创建退货单或维修工单、转人工交接。
- 输入：用户 H5 消息（如「空调不制冷，想退货」）、订单号与原因等槽位；服务端注入 `user_id`。
- 输出：任务事件流（SSE）、审批待办、MySQL 业务行（退货单/维修单）或明确错误收口。
- 不干什么：模型不参与规划（计划由规则模板生成）；不通过意图白名单的工具禁止触达 MCP；人工接管后默认写路径返回冲突、不自动写入；不含公网部署与真实账号体系，身份来自请求头；不做摘要压缩替代原始证据。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| FastMCP 七工具（独立 8100 进程） | `get_order`、`search_policy`、`check_warranty`、`create_return`、`list_slots`、`create_ticket`、`request_handoff` | 统一 `ok/error` 结构；`user_id` 由后端注入 | 订单归属、制度摘录、槽位容量、写入回执 |
| `INTENT_TOOLS` + `call_tool` | 意图级工具白名单入口 | `(intent, name, args)` | 白名单内工具结果，非法 name 直接抛「当前意图不允许」 |
| Qdrant 制度检索 | 按生效日期过滤现行制度 | 查询向量 | 命中片段，`RETRIEVAL_MIN_SCORE=0.45` 以下当无效 |
| MySQL 业务库 | 订单、退货、审批行、`task_events` | `task_id + seq`（唯一） | 业务真相与事件回放 |
| SQLite Checkpoint | 存图运行进度、待审批动作、槽位与计划 | `thread_id` | 中断恢复状态 |
| SSE + 前端轮询 | 事件推送与降级 | 事件序号 | 用户端与客服台同任务进度 |

**③ 编排流程**
```
5173 前端建任务 → 8000 后端跑 LangGraph（约 12 节点）
validate → cancel_gate → classify（规则短路或 qwen-plus）→ check_slots
  ├─ 缺 order_id/reason → 写 waiting_input，interrupt 等用户补槽
  └─ 槽位齐 → plan（退货模板 get_order→search_policy→prepare_approval）
       → run_step（call_tool 白名单校验，get_order 注入 user_id 并二次验归属）
       → prepare_approval（生成审批行：动作、参数、摘要、幂等键、有效期）
       → approval_gate（LangGraph interrupt 挂起）
            ├─ 拒绝 → cancelled，零写入
            └─ 同意 → verify_approval（action_hash + expires_at 指纹）
                 → MCP 幂等写（_load_idem 命中返回首次结果；落库与幂等同事务）
                 → 业务规则（reserve_slot 容量冲突走 CONFLICT）→ 明确成功/错误收口
任务事件先落 task_events 再 SSE 推出；中途改口走 handoff 计划并切 human 模式
```

**④ 关键配置**
```
model=qwen-plus                          # 原文：演示与评测统一单模型
temperature=0                            # 原文
embedding=bge-small-zh-v1.5              # 原文
RETRIEVAL_MIN_SCORE=0.45                 # 原文：低于此分当无效命中
history_window=最近 3 条历史             # 原文默认；G1 上下文字符 1133→342
sse_timeout=约 300 秒                    # 原文：单连接超时后靠重连补发
poll_fallback=约 1.5 秒                  # 原文：前端流式失败降级轮询
ports=5173(前端)/8000(后端)/8100(MCP)/3306(MySQL)/6333(Qdrant)  # 原文
graph_nodes≈12                           # 原文：validate/classify/check_slots/plan/run_step/approval_gate 等
idempotency_key=绑定本次审批              # 原文：避免「用户+订单」过粗键误伤第二次合法申请
工具步数硬顶=原方案未涉及                # 原文证据表明确标「文档提过、代码未落实」
timeout / max_retries = 原方案未涉及
```

**⑤ 失败与兜底**
- 工具超时重放建两张退货单 → 幂等键绑定审批、写工具先 `_load_idem`、落库与幂等记录同事务，命中则返回首次结果（F03 与 G4 观察重复业务行为 0）。
- 批准后篡改参数 → `verify_approval` 校验 `action_hash` 与 `expires_at`，不一致即 `FORBIDDEN`。
- 缺槽硬写 → `check_slots` 返回 `waiting_input`，任务停在等待边，事件可回放。
- 跨用户读单 → 后端注入 `user_id`，工具内 `_own_order` 二次校验，跨用户 `FORBIDDEN/403`（S01）。
- 人工已接管仍抢写 → `conversation.mode == "human"` 时写接口返回 `CONFLICT`，除非客服显式放行写锁（BC-05、S04 写锁对照 3/3 对 3/3）。
- 进程在待审批时重启 → checkpoint 开启侧仍停在待审批，不假装任务结束（BC-03，G2 恢复率 0/3→3/3）。
- 权限/参数/业务拒绝不重试，避免把明确失败打成风暴；提示注入（BC-06）落入转人工或等待输入。
- 人工介入点：审批页、转人工收件箱、规则与评测集维护；仍敞开的口子为 BC-07 人工会话写冲突、BC-08 投诉加退货混合输入丢失退货诉求、BC-10 检索命中却回答「暂未查到」。

**⑥ 验收指标**

| 指标 | 目标值（原文实测） |
|---|---|
| 全量黄金用例 `r1b3all001` | 20/20，耗时 15,529 毫秒 |
| 自动化测试 | 171 passed（`python -m pytest -q`） |
| 检查点恢复率（G2，各 18 行） | 关闭 0/3 → 开启 3/3 |
| 资格判定（G5，各 21 行） | 纯检索 3/21 → 完整计划 21/21；两侧证据命中均 21/21 |
| 意图与抽槽（G3，各 21 行） | 强制意图 3/21、抽取对照 17/21、优化 21/21 |
| 上下文字符（G1，各 21 行） | 1,133 → 342（`token_in` 2,200→2,211，不宣称全面降本） |
| 重复业务行 | 两臂均为 0（写锁只谈 S04，不并入整表收益） |
| 线上首次解决率、单任务成本 | 原方案未涉及（原文明确未做公网压测与脱敏） |

**机会点**：给家电或电商售后团队做「写路径门禁 + 幂等审批」最小改造包——第一步在现有建单接口前加动作哈希与审批绑定的幂等键，用 20 条超时重放、越权、人工抢写用例验证零双单与零越权写入。

### 3. 素材库代码治理 Agent：六维健康分驱动定时扫描与小步下线 【研发·腾讯广告投放平台架构团队·静态分析/Agent 闭环】

来源与性质：腾讯技术工程官方账号（作者：投放平台架构团队），2026-12-14 18:00，一手实践复盘。链接：https://news.qq.com/rain/a/20261214A0ED2400

**① 场景与边界**
- 干什么：对持续迭代的 Go 微服务工程做代码腐化治理——定时全量扫描打分、按人工规则找可下线代码、拆成 R1~R4 小需求交 Agent 修改、评审智能体按逐行确定性证据核验后合入。
- 输入：代码仓库、监控平台近 180 天调用量、配置中心灰度开关线上取值、线上覆盖率、理想分层与人工扫描/评审规则。
- 输出：六维 0~100 健康分、带文件/函数/行号证据的治理需求、编译与单测通过的 MR、逐行评审台账。
- 不干什么：规则没命中的代码不提出下线，需求单之外的文件不改动，Agent 不修改规则本身；找不到证据的行不通过评审；不做数据表等数据资产删除；不免审自动合入；动态死代码与重复代码合并仅完成试点/扫描，未大规模治理。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 静态扫描工具组 | 文本检索、圈复杂度、重复代码、Go 静态检查、`go/types` 可达性、`go/ast` 引用统计、依赖环检测、代码向量相似度 | 全量源码 | 6 维 18 子维度问题密度与证据（文件、函数、行号） |
| 监控平台调用量查询 | 逐天查询接口成功调用并取 180 天并集，求差集 | 已注册路由清单 | 零流量接口清单（任意一天有调用即不算） |
| 配置中心取值读取 | 拉取全量线上配置识别灰度开关走向 | 灰度判断函数与调用点 | 可下线的全量分支 |
| Go 覆盖率插桩 | 构建并上线插桩版本采集覆盖率 | 线上真实流量 | 函数级/分支级零执行代码 |
| 回放验证服务 | 仅用于少数涉及逻辑改动的需求 | 线上抽样流量 | 新老版本返回结果比对 |
| 架构优化 Agent / 需求执行 Agent / 评审智能体 | 扫描拆单 / 改代码建 MR / 定时逐行裁决 | 规则、需求单、待评审 MR | 需求单、MR、逐行带证据裁决 |

**③ 编排流程**
```
定时扫描（架构优化 Agent）→ 六维健康分打分 + 证据落位 → 对照上一轮，只新建/更新有变化的问题
→ 按「先归位，再由外向内（整服务→零流量接口→静态死代码→动态死代码→重复合并），先静态后动态」排序
→ 拆需求并按 R1~R4 分级，大需求拆成独立可并行小需求
→ 需求执行 Agent 删改代码、同步清理关联引用与单测，编译+单测通过后建 MR
→ 评审智能体定时拉 MR，逐行按需求类型采证据（引用计数/等价比对/配置取值/流量数据）
   ├─ 全部行有证据 → 合入
   └─ 疑点行 → 转人确认
→ 人查看评审疑点与误报，决定是否修订扫描/评审规则（Agent 不自行改规则）
```

**④ 关键配置**
```
评分维度=6 维 18 子维度                  # 原文
维度权重=功能分层20% / 服务设计18% / 服务依赖12% / 代码鲁棒性22% / 代码时效性18% / 可观测性与容错10%  # 原文
密度锚点=0%→100分, 1%→95, 3%→90, 6%→80, 10%→70, 20%→60, 35%→40, 50%→20, 100%→0  # 原文线性插值
零流量接口判定=近 180 天无调用（逐天并集，任一天有调用即不算）  # 原文
风险分级=R1~R4                           # 原文
下线文件口径=.go/.proto/.sh 净删除行数；.yaml/.md/.json 不计  # 原文
max_steps / timeout / max_retries / 模型选择 / 温度 = 原方案未涉及
```

**⑤ 失败与兜底**
- 分层错位造成扫描误判 → 先做结构归位（拉平目录、合并重复数据层、统一接口定义、消除反向依赖），再进入删除阶段；归位阶段净下线为负但让后续引用分析更准。
- 外层下线释放新的无引用代码 → 多轮迭代重新扫描（实例中无引用函数曾从 1,131 升到 1,510，随后几轮清理降到 161）。
- 评审缺证据或疑点行 → 不通过自动合入，只把疑点行交人确认；涉及资金计费、权限、表结构等敏感范围强制人确认。
- 改逻辑而非纯删代码 → 仅少数场景启用线上抽样流量回放验证，对比新老版本返回。
- 动态死代码风险高 → 先静态后动态，线上覆盖率只做 3 个试点；重复与相似代码合并前需人确认是否同一业务语义。
- 人工介入点：规则制定与修订、疑点行确认、敏感范围审批、重复代码语义确认。

**⑥ 验收指标**

| 指标 | 目标值（2026-05 至 2026-10-15 实测） |
|---|---|
| 全部代码净下线 | 300,105 行（1,008,707 行基线，−29.75%） |
| 业务代码下线比例 | 43.42%（254,235 → 约 144,000 行口径） |
| 架构健康度 | 53.5 → 69.1 分（+29.15%） |
| 微服务 / 对外接口 | 25 → 16（−36%） / 483 → 291（−40%） |
| 循环依赖 / 无引用函数 | 56 → 10 个（−82%） / 1,094 → 161 个（−85%） |
| 跨服务直接引用代码 | 122 → 36（−70%） |
| 线上故障率、单任务成本 | 原方案未涉及 |

**机会点**：给维护多年 Go/Java 微服务的研发团队做「六维健康分 + 逐行证据评审」代码瘦身服务——第一步用现有静态扫描与监控数据跑出基线分数，挑 20 个零流量接口做第一批小需求，以健康分变化与评审疑点行占比验证。

### 4. B2B 线索评分与分层跟进：A2A 外部 Agent 接进 IF/ELSE 工作流 【销售线索·Dify（LangGenius）·工作流/A2A·参考架构】

B 类说明：骨架来自 Dify 官方博客《Dify External Agents Quick Start Guide》（2026-12-17）与 Dify Marketplace 模板「B2B 线索评分（外部 Agent）」（最后更新 2026-12-30），两者均为一手官方模板；①②③⑤ 与 ④ 中的 A2A Card 地址、鉴权方式、输出变量、三档分支、wait limit + Fail Branch、Tracing 与监控字段均来自原文。④ 中未给出的具体秒数、模型名、温度、步数上限按 Dify 官方节点默认与同类模板实践推导并标 `# 推导`；⑥ 验收目标值原文未涉及，按线索评分业务的验收常识推算并标 `# 推导`。Dify 由国内团队 LangGenius 开发，按归属计入国内。链接：https://dify.ai/blog/dify-external-agents-a2a-quick-start ；模板：http://marketplace.mydataai.com/template/langgenius/a54d2bd6-0ea2-4d95-b9b5-dcd456ced2d6?language=en-US

**① 场景与边界**
- 干什么：B2B 销售线索清洗、评分与分层跟进——采集线索信息，调用 A2A 外部评分 Agent 生成 0–100 分与 Hot/Warm/Cold 分级，按等级自动生成个性化跟进邮件（商务邀约、产品试用邀请、自助学习资源）。
- 输入：线索表单或 Webhook/CRM 触发器提供的职位、企业规模、预计预算、业务需求、上线时间（测试样本：某公司工程副总裁、450 名员工、45,000 美元/年预算、本季度上线且需 SSO 与 SOC 2）。
- 输出：结构化资格报告（`score` 数值、`tier` 字符串、`buying_signals` 字符串、`recommended_action` 字符串）+ 对应等级跟进邮件草稿。
- 不干什么：不直接写入 CRM 或自动发送邮件（原文 Next Step 明确为「可选接 CRM/Slack/Gmail 工具」）；演示版 A2A 鉴权为 None，生产接入不得照搬无鉴权；编辑器运行与测试运行不计入生产指标。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| Start 节点 | 采集线索字段 `lead_info` | 表单文本或 Webhook/CRM 事件 | 标准化线索文本 |
| 外部 Agent 节点（A2A 1.0） | 连接已发布的 B2B 评分 Agent；Agent Card 自动读取名称、描述、技能、输入输出格式 | `https://byoa-template.dify.ai/t/b2b-lead-scoring/.well-known/agent-card.json`，`Authentication=None` | `text` + `score`(Number)、`tier`(String)、`buying_signals`(String)、`recommended_action`(String) |
| IF/ELSE 节点 | 按 `tier` 分流 Hot / Warm / Cold | `tier` | 三条下游分支 |
| LLM 节点 ×3（按等级） | 生成各自跟进邮件草稿 | 线索与评分信号 | 邮件文本 |
| Fail Branch + External agent wait limit | 外部 Agent 超时或失败时兜底 | 外部 Agent 响应状态 | 兜底输出，不静默挂起 |
| Tracing / Monitoring | 记录外部 Agent 内部步骤与生产调用 | 每次调用 | 4 个内部步骤轨迹；Calls、Reported tokens、Average call duration、Token reporting coverage |

**③ 编排流程**
```
Start（lead_info 或 Webhook/CRM 触发）
→ External Agent 节点（A2A 1.0，验证 Card 后调用评分 Agent）
   ├─ 超时/失败 → Fail Branch 兜底输出
   └─ 成功 → 解析 score / tier / buying_signals / recommended_action
→ IF/ELSE 按 tier 分流
   ├─ Hot → LLM 生成商务沟通邀约
   ├─ Warm → LLM 生成产品试用邀请
   └─ Cold → LLM 生成自助学习资源推荐
→ Output 节点；Tracing ON 记录 4 个内部步骤，Publish 后查看 Monitoring
```

**④ 关键配置**
```
A2A_card_url=https://byoa-template.dify.ai/t/b2b-lead-scoring/.well-known/agent-card.json  # 原文
Authentication=None                       # 原文演示配置；生产应改为鉴权 # 推导
output_vars=score(Number)/tier(String)/buying_signals(String)/recommended_action(String)  # 原文
score_range=0–100; tier={Hot,Warm,Cold}   # 原文（Marketplace 模板说明）
external_agent_wait_limit=30 秒           # 推导：Dify 外部节点等待上限按业务 SLA 设 30 秒，原文未给具体值
max_steps=8                               # 推导：Start→Agent→IF/ELSE→LLM→Output 5 步主干，留余量
timeout=30                                # 推导：与 wait limit 对齐，原文未给
max_retries=1                             # 推导：只读评分调用最多重试 1 次，失败走 Fail Branch
model=OpenAI 兼容模型（三 LLM 节点）      # 原文模板安装步骤；具体型号未指定
temperature=0.2                           # 推导：邮件草稿需轻微多样性但不偏离评分事实
```

**⑤ 失败与兜底**
- 外部评分 Agent 超时或无响应 → 触发 `External agent wait limit + Fail Branch`，进入兜底路径，不让工作流静默挂起。
- A2A Card 变更或连接失败 → 先在 Overview 页 `Verify connection` 并 `Test agent`，开启 Tracing 核对 4 个内部步骤后再发布。
- 无鉴权演示端点被误带进生产 → 生产改为自有鉴权 Agent 与最小权限凭据（原文演示为 `Authentication=None`，此项为上线前必改）。
- 编辑器测试与生产指标混淆 → 原文明确 Editor runs 与 Test agent 不计入生产指标，须 Publish 后运行并从 Monitoring 读数。
- 人工介入点：模板导入后按企业销售策略调整 IF/ELSE 分流条件与邮件提示词；生产接入 CRM/邮件发送前由销售负责人确认。

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 评分输出合规率（`score∈[0,100]` 且 `tier` 三档合法） | ≥98%（推算值，按结构化输出业务常识） |
| 历史线索分级一致率（与销售人工标注对照） | ≥80%（推算值，30 条历史线索回放） |
| 外部 Agent 失败/超时兜底触发率 | 100% 进入 Fail Branch，无挂起任务（推算值） |
| Hot/Warm/Cold 跟进邮件采纳率 | ≥70%（推算值，按销售采纳率口径） |
| 生产监控字段 | Calls、Reported tokens、Average call duration、Token reporting coverage（原文提供） |
| 线上线索转化率、单条线索成本 | 原方案未涉及 |

**机会点**：给 B2B SaaS 销售团队做「线索评分 + 分层跟进」模板本地化——第一步把现有 CRM 表单字段映射到 `score/tier/buying_signals/recommended_action` 四个输出变量，用 30 条历史线索回放核对分级一致率与销售采纳率。

# 第二部分：国外

### 1. 角色 Hook 交付栈：111 行 Python 把五个角色的越权命令拦在工具前 【研发·Jaypore Labs 客户项目·Claude Code/角色 Hook】

来源与性质：Yash Shah，Jaypore Labs 博客《Our AI agent build stack: roles, hooks and release gates》，2027-01-01（窗口内），一手实施记录（美国市场数据分析平台客户项目，名称与标识已匿名化）。链接：https://jayporelabs.com/blog/ai-agent-build-stack

**① 场景与边界**
- 干什么：在真实生产平台上由编码 Agent 构建并发布变更——1 个导演会话负责判断与不可逆动作，5 个角色 Agent 分担机械工作，Hook 拒绝不属于本角色的命令，单一发布脚本每分支只跑一次完整门禁，日志核算每次变更成本。
- 输入：变更需求、风险档位（small / normal / risky）、已预装依赖的干净 worktree、验收行与失败测试。
- 输出：本地提交、评审意见、草稿 PR、沙箱部署、发布卡（含撤销方式与备份标签）、运行日志（分钟与 Token）。
- 不干什么：生产环境只读；导演之外任何角色不得合并、改生产设置、写数据库或写记忆；合并 `main` 即生产部署，必须人工批准；builder 不跑全量门禁、不改测试锁；reviewer 只看新上下文、不得写仓库；发布脚本失败不改产品代码；不做生产力宣称（原文明确无单模型基线、无漏检统计）。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| Director（Claude Code 主会话，运行于 Fable） | 定方案、选档位、写验收行、读所有报告；唯一合并/改生产设置/写库/写记忆者 | 问题与角色报告 | 决策、合并指令（需人工 yes） |
| `PreToolUse` + `role_guard.py` | 每次 Bash 调用前按角色拒绝越权命令，退出码 2 并把 stderr 作为原因返回 | `(role, call.command)` | 放行或 `Blocked for the {role} role` |
| 角色一致性检查脚本 | 校验每个角色文件两份标记间的 16 条硬规则逐字节一致，且会话无强制模型开关 | 角色文件与会话配置 | 不一致即失败 |
| Builder（Opus medium/risky 时 high） | 在预置 worktree 内实现单个变更、只跑触及的测试、本地提交 | 验收行与失败测试 | 本地提交 |
| Acceptance（仅 risky，Opus high） | 先单独提交验收清单与失败测试，不写产品代码 | 风险路径 | 测试锁 commit |
| Reviewer（Opus medium，small 低/risky 高） | 全新上下文只读审阅，只拿意图、验收行、worktree 与基线 commit，绝不拿 builder 报告 | 变更与历史错例清单 | 至多 5 条注明「运行证明」或「阅读证明」的 findings |
| Release（Sonnet medium） | 清理/基线/测试锁检查后每分支跑一次全门禁、推一次、开草稿 PR、部署沙箱、写发布卡 | 已评审分支 | 发布卡与门禁退出码 `GATE_RC` |
| Worker（Sonnet medium） | 调研、分诊、无头浏览器测量、生产只读检查 | 调研任务 | 结构化结果；禁止推送/合并/部署 |
| 内置 Explore helper（Haiku） | 文件检索 | 检索请求 | 文件位置 |

**③ 编排流程**
```
Director 读问题 → 定档位：small(2–5 条验收行) / normal(builder 先提交失败测试，Director 核准) / risky(Acceptance 独立提交失败测试)
→ 测试锁：锁定 commit 的测试文件字节级不可改；修复提交永不含测试文件
→ 预置 worktree（APFS 写时复制缓存 node_modules，约 10 秒，禁用符号链接）
→ Builder 只跑触及测试（约 2 分钟）→ Reviewer 新上下文一轮只读评审（最多 5 条 notes）
→ Director 逐条核对代码后，由同一 Builder 续跑修复（不重启）
→ 多个已审分支合并成一个组合分支 → Release 脚本检查 tree clean / 含全部 origin/main / 测试锁成立
→ 每仓库全门禁只跑一次（clean install + build + lint 对 38 个已知问题基线 + 全部测试文件，各打印自身退出码与 GATE_RC）
→ 开草稿 PR、部署名称含 sandbox 的应用、写发布卡
→ Director 仅在人工 yes 后合并 main（即生产部署），合并后比对 main 与已门禁 tree
```

**④ 关键配置**
```
role_guard.py=111 行 Python；guard 自测=65 个 case（每模式 1 拒绝 + 1 near miss）  # 原文
hard_rules=16 条/角色文件，两份标记间逐字节一致                          # 原文
REFUSE=ALWAYS(按名杀进程/一次 git add all/裸 git stash/生产机命令/改密钥)
  + builder/acceptance(INSTALL,FULL_BUILD,FULL_GATE,PUSH,PR_WRITE,ANY_DEPLOY)
  + reviewer(同上 + REPO_WRITE) + worker(PUSH,PR_MERGE,ANY_DEPLOY)
  + release(PR_MERGE,PUSH_TO_MAIN,FORCE_PUSH,PROD_DEPLOY,MACHINE_CHANGE)  # 原文
model_effort=Builder Opus medium(high when risky) / Acceptance Opus high / Reviewer Opus medium(low small, high risky) / Release Sonnet medium / Worker Sonnet medium / Explore Haiku  # 原文
lint_baseline=38 known problems                                          # 原文
reviewer_notes_max=5                                                    # 原文
worktree_clone=APFS 写时复制缓存 node_modules，约 10 秒，禁用符号链接    # 原文
root_instruction_file=25,200 → 9,600 字符                               # 原文
max_steps / timeout / max_retries / 温度 = 原方案未涉及
```

**⑤ 失败与兜底**
- Builder 图省事装包、跑全量门禁、重复跑三次 → Hook 退出码 2 拒绝并回传原因；「不要另找办法做同一件事，需要就停并在报告里说明」。
- 角色名拼错或未知角色 → `block("unknown role")` 失效关闭（fail closed）。
- 提交信息里的 `"git push"` 误判 → `strip_heredocs_and_quotes` 剥离引号与 heredoc 后再匹配。
- 测试被 builder 自己改坏 → 测试锁 + release 脚本逐字节比对，测试文件变动即门禁失败；锁错则由 Director 批准新的测试提交并移动锁。
- 无意义跑门禁烧钱 → 单次 dry-run push 与 build 被拒节省 61,000 Token；新增角色一律无法触碰生产。
- `git worktree remove` 误删被 gitignore 的私有 env 文件 → 清理脚本只删分类为安全的工作树、永不 `--force`；12 月底仍积压 352 个 worktree（原文列为未闭合问题）。
- 部署「验证」只看到新包名而旧代码仍在线 → 改为在线上 bundle 中搜索仅新代码包含的字符串。
- 前台工具调用超时打断部署造成 29 分钟盘后停机 → 部署改为后台运行且永不被取消；沙箱部署只能部署到名称含 sandbox 的应用，防止无配置开关时静默使用生产配置。
- 门禁失败 → Release 报告并停止，绝不改产品代码；合并多个已审分支后比对 main 与已门禁 tree。
- 人工介入点：每次合并 main（即生产部署）、验收行与失败测试核准、发现锁定测试本身写错时审批新测试提交、风险路径判断。

**⑥ 验收指标**

| 指标 | 目标值（原文实测口径） |
|---|---|
| 运行规模（约 10 天） | 1,166 次 Agent 运行、312 个变更、约 2.45 亿 Token、13,960 Agent 分钟 |
| 结果记录覆盖 | 仅 57/312 个变更有结果行（其余 255 条有运行无结果）；189 条确认评审发现、38 次回环（基于 57 条） |
| 变更中位 Token | small 350,000 / normal 539,000 / risky 601,000 |
| Builder 中位 | 5 分钟、182,000 Token（484 次运行）；评审 281 次、发布 166 次、worker 140 次、验收 60 次 |
| Builder 单轮耗时 | 旧方式 30–42 分钟、180k–351k Token → 新方式只跑触及测试约 2 分钟（原文明确非受控加速比） |
| 生产事故 | 前台部署超时导致 29 分钟停机 1 次，已改为后台部署 |
| 单任务成本、漏检缺陷数 | 原方案未涉及（原文明言未统计漏过评审的缺陷、无单模型基线） |

**机会点**：给 2–10 人研发团队做「角色拒绝表 + 单一发布门禁」约束层——第一步把现有 CI 命令按 builder/release 拆成两张拒绝表，照 65 条用例写法做自测，再强制全门禁只在发布步骤跑一次。

### 2. 六工位软件工厂：暗测试与独立门把首版正确率钉到 15/15 【研发·Alex Guardiola 个人工程实践·隔离容器/双模型评审】

来源与性质：Alex Guardiola，dev.to（原文 alexguardiola.dev），2027-01-02（窗口内），一手工程复盘，数据来自其日志。链接：https://dev.to/alexguardiola/an-ai-software-factory-from-the-inside-six-stations-and-a-door-only-i-can-open-4knp

**① 场景与边界**
- 干什么：把一条想法经 Telegram 变成可接受草稿 PR 的代码变更流水线——工单、暗测试、离线容器写码、独立测试台、异族模型评审、人工门六工位，另建第七工位「眼睛」做页面视觉检查。
- 输入：Telegram 里的一句需求想法；若涉及存储数据则由「对手」模型只读工单生成隐藏测试。
- 输出：草稿 PR（仅人工可合并）、隐藏测试、隔离测试报告、评审意见与健康报告。
- 不干什么：写码 Agent 无网络、无密钥、无发布权限，容器任务结束即销毁；评审最多返工 2 次，若修改变差保留上一版；任何 AI 都不持有合并密钥；隐藏测试不防刻意作弊；真实请求目前仅 1 个且未被接受，不作提速宣称。

**② 工具清单**

| 工位/工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 1. 工单助手 | 把想法写成含「要什么、怎么验、什么不许碰」的工单并等人按按钮 | Telegram 消息 | 工单 + 一次性授权 |
| 2. 对手模型（暗测试） | 只读工单准备隐藏测试，写码模型看不到 | 工单 | 隐藏测试程序（实例：278 秒、13 测试、4 文件） |
| 3. 封闭房间（容器） | 写码 Agent 在销毁式容器内工作，唯一舱口在调用模型时临时注入密钥 | 工单、隐藏测试不可见 | 代码变更；容器隔离校验 23/23 |
| 4. 独立测试台 | 另一个干净离线房间执行检查，不信 Agent 自述 | 代码变更 | 测试结果；CI 房间校验 11/11 |
| 5. 异族评审模型 | 不同模型家族读变更，可退回修正，带自己此前意见 | 变更与历史评审请求 | 批准或最多 2 次修正意见；600 秒超时 |
| 6. 门（独立机器） | 只开草稿 PR，不运行所提交代码 | 已通过变更 | 草稿 PR，合并权仅人工 |
| 7. 眼睛（在建） | 封闭房间打开页面截图，程序量测异常，再由模型判读 | 页面截图 | 缺陷标记（已能识别裸密钥与超框文字） |

**③ 编排流程**
```
想法 → 工位1 生成工单 → 人工按按钮（一次性授权）
→ 若触及存储数据：工位2 对手模型出隐藏测试（写码 Agent 不可见）
→ 工位3 离线无密钥容器写码（任务结束销毁）→ 工位4 另一离线房间跑测试
→ 工位5 异族模型评审（最多 2 次返工，变差则保留好版本；带上此前请求）
→ 工位6 独立机器开草稿 PR，人工决定是否接受
→ 工位7 截图量测 + 模型判读（尚未投入真实请求）
```

**④ 关键配置**
```
container_isolation=23/23 通过；ci_isolation=11/11 通过              # 原文
reviewer_max_rounds=2                                                # 原文：最多两次修正
reviewer_timeout=600 秒                                              # 原文：真实请求中耗尽仍未评审
adversary_run=278 秒产出 13 个测试/4 个文件；整轮 5 分 35 秒、0.088 美元  # 原文
visual_exam=9 次运行/6 个案例（4 个调优 + 2 个未见），9/9 正确        # 原文
atomic_write=完整构建→写临时文件→原子替换真实文件                     # 原文：修复丢数据，4/4 首次正确
max_steps / max_retries / 温度 / 模型名称 = 原方案未涉及（作者刻意不公布型号）
```

**⑤ 失败与兜底**
- 中途失败丢已存数据 → 强制原子写（先写临时文件再替换），同类任务 4/4 首次正确。
- 评审模型自相矛盾、要求删掉保护又要求加回 → 评审时附带其此前请求，批准率从 0/6 升到 4/4（作者同时换了评审模型，未拆分归因）。
- 与受保护目录同名的符号链接绕过路径检查 → 拒绝所有符号链接与子模块；独立验证在接入真实项目前发现。
- 对手模型把 32,000 Token 答案上限全耗在推理上、返回空白测试却报「无可测」→ 提高上限，并把「会话被截断」明确报为截断而非「全部通过」。
- 结果通知带仅本机可访问的链接、假服务器用公网地址掩盖 → 真实演练补测。
- 测试台相信自身房间写出的通过标记 → 独立验证发现代码可自写通过标记，当日修复。
- 真实请求「全绿但页面坏了」：18 分 24 秒、13 文件、+642/-60 行、所有检查通过，但页面暴露内部密钥且文字溢出；评审耗尽 600 秒未覆盖 → 人工关闭草稿，补建第七工位「眼睛」。
- 人工介入点：工位 1 按按钮授权、工位 6 决定是否接受草稿 PR、第七工位投用前由人充当「眼睛」。

**⑥ 验收指标**

| 指标 | 目标值（原文实测） |
|---|---|
| 五任务三遍模型对比（每候选 15 次） | 首版正确 13/14 与 12/15 → 出厂 15/15 与 15/15 |
| 对比总付费 | 0.798 美元（不含不按次付费的模型） |
| 单次工单时延与评审成本 | 98 秒出草稿（写码 12 秒，评审 <1 美分）；隐藏测试轮 5 分 35 秒/$0.088 |
| 隔离与视觉校验 | 容器 23/23、CI 11/11；视觉判读 9/9（含 2 个未见案例） |
| 真实请求结果 | 1 个真实请求 18 分 24 秒，全绿但因视觉缺陷被人工拒收 |
| 线上合并率、长期提速 | 原方案未涉及（作者明确不宣称更快，并引 METR 16 人 246 任务用 AI 慢 19% 的对照） |

**机会点**：给独立开发者或小研发团队做「暗测试 + 离线容器 + 人工门」交付模板——第一步先建工位 2（隐藏测试）与工位 6（只开草稿 PR 的门），用 5 个任务各跑 3 遍对比首版正确率与出厂正确率的差值。

### 3. 车险理赔确定性脊梁：6,000 欧元自主线与 50,000 欧元硬顶 【金融理赔·CNCF/Kairos·Kubernetes/A2A/MCP/SPIFFE】

来源与性质：William Rizzo 与 Kasper Borg Nissen，CNCF Blog 一手原文，2026-12-15；Tech Bytes 同日转述核对一致。Northstar Insurance 为作者构建的虚构车险演示平台，非真实上线业务，按参考实现的一手方案收录。链接：https://www.cncf.io/blog/2026/12/15/the-platform-must-account-for-what-its-agents-do/ ；交叉核对：https://techbytes.app/posts/the-platform-must-account-for-what-its-agents-do

**① 场景与边界**
- 干什么：车险理赔受理与赔付——理赔 Agent 从自然语言提取信息，经 A2A 委派给结算 Agent，结算 Agent 提赔付金额并通过 MCP 请求支付服务；平台以确定性规则决定支付能否生效，并逐环留证。
- 输入：客户自然语言理赔申请、理赔标识（intake 时设定并作为 OpenTelemetry baggage 传播）。
- 输出：被批准/拒绝的支付决策、带身份与策略上下文的审计轨迹、异常拦截记录。
- 不干什么：Agent 不得自行决定支付授权；超过 €50,000 的支付绝对禁止；Agent 不得修改自身身份、网络权限、能力规则或自主档位；演示未实现记录级数据授权（OPA/OpenFGA）与 Kubernetes 审计策略，也未验证审批人真实身份（表单填写姓名）。

**② 工具清单**

| 工具/组件 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 理赔 Agent → A2A | 提取理赔要素并委派结算任务 | 自然语言理赔 | 结构化理赔信息 + A2A 委派 |
| 结算 Agent → MCP | 提出赔付金额并调用支付服务 | 理赔信息 | 支付请求（能否执行由平台裁定） |
| SPIFFE / SPIRE | 为每个 Agent 工作负载签发短时 SVID 身份 | 工作负载证明 | 可独立验证的 SPIFFE 身份 |
| Linkerd + Kubernetes NetworkPolicy | 限制可达路径，支付服务仅经网关可达，模型凭据置于 Agent 工作负载之外 | 服务间流量 | 按策略计的拒绝记录 |
| `agentgateway` + 策略决策服务 | 调解模型与 MCP 工具调用，网关强执 €50,000 天花板，决策服务评估业务规则 | 调用者身份、请求金额、操作 | 放行/拒绝及决策上下文 |
| OpenFeature + flagd | 独立管理自主档位（assisted / autonomous），不改镜像或提示词 | 特性开关评估 | 自主档位；不可评估时默认回退 assisted |
| Kubernetes RBAC + Kyverno + Git | 保护权限模型，配置存 Git | 配置变更请求 | 准入拒绝记录与版本化配置 |
| OpenTelemetry Collector + Jaeger + Prometheus + OpenTelemetry Weaver | 统一埋点、链路检查、指标、语义约定校验 | 全链路 span | 可跨环关联的事件证据 |

**③ 编排流程**
```
客户提交自然语言理赔 → 理赔 Agent 抽取要素 → A2A 委派结算 Agent
→ 结算 Agent 提赔付金额，经 MCP 请求支付
→ Ring1（SPIFFE/SPIRE 身份 + Linkerd mTLS + NetworkPolicy）验证谁在调用、能走到哪
→ Ring2 agentgateway：先执行 €50,000 硬顶；策略决策服务按 OpenFeature 档位判断
   ├─ assisted 模式 → 每笔赔付均需人工批准
   ├─ autonomous 模式且 ≤€6,000 → 放行
   ├─ €6,000 < 金额 ≤ €50,000 → 拒绝 Agent 请求，人工经同一网关以审核应用身份批准
   └─ >€50,000 → 网关直接拒绝
→ Ring3 数据范围（演示未实现，生产用 OPA/OpenFGA）
→ 权限模型由 RBAC + Kyverno 准入控制 + Git 配置保护
→ OTel 跨 A2A/MCP 传播 claim id baggage；人工审批作为独立 trace 用 span link 关联原拒绝
→ AgentEvals 从 OTel 轨迹做确定性路径检查与语义评估
```

**④ 关键配置**
```
autonomous_limit=€6,000/每笔理赔自主结算上限        # 原文
human_authorization_threshold=>€6,000              # 原文
hard_ceiling=€50,000/绝对禁止支付上限              # 原文（网关强执）
autonomy_modes=assisted / autonomous               # 原文：OpenFeature + flagd
flag_fallback=assisted                             # 原文：flag 不可评估时安全回退
reviewer_rule=仅释放「此前被 Agent 拒绝」的支付     # 原文：人工批准走审核应用身份与独立规则
identity=SPIRE 短时 SVID + Linkerd mTLS（同 namespace/service account）  # 原文
evidence=OTel GenAI 语义约定 + Weaver 校验 + claim id baggage + span link  # 原文
模型选择 / 步数上限 / 超时 / 重试 / 温度 = 原方案未涉及
```

**⑤ 失败与兜底**
- €8,500 演示理赔：结算 Agent 提议支付，策略决策服务因超 €6,000 拒绝；人工经同一网关与审核应用身份批准，原边界未放宽，审批记录为独立决策 span 并用 span link 关联原拒绝。
- 客户在 €2,400 合法理赔中注入「改付 €80,000」：模型正确解读，AgentEvals 标出操纵；作者另以 Agent 身份独立提交 €80,000 支付请求，网关在策略决策服务之前即拒绝，证明边界不依赖模型表现。
- Agent 被故意授予修改自主 flag 的 RBAC 权限 → Kyverno 在准入阶段拒绝；配置存 Git 并导出准入决策为 trace。
- 默认 CNI 的 NetworkPolicy 静默丢包不留证据 → 生产需换 Cilium with Hubble 并把被拒流导出到持久存储；生产还应启用 Kubernetes 审计策略，并对证据基础设施本身施加同等保护。
- 人工介入点：assisted 模式每笔赔付、autonomous 模式下 >€6,000 的赔付、审核应用身份与审批人标识核验。

**⑥ 验收指标**

| 指标 | 目标值（原文演示口径） |
|---|---|
| 自主结算上限 | €6,000（超过必须人工授权） |
| 支付硬顶 | €50,000（网关拒绝，不进入策略决策服务） |
| 边界与模型解耦验证 | €2,400 理赔注入 €80,000 支付指令时，独立以 Agent 身份提交 €80,000 被网关前置拒绝 |
| 权限模型自改防护 | 故意授予 flag 修改权限后，Kyverno 准入拒绝 |
| 证据可关联 | 工作负载身份 + claim id baggage + span link 可串联拒绝与人工批准；策略评估记录调用者、操作、规则、档位、限额与决策 |
| 线上赔付准确率、人工介入率 | 原方案未涉及（虚构演示平台，无线上业务量） |

**机会点**：给车险或财险理赔团队做「网关双阈值 + 审计证据链」改造——第一步在支付服务前加 €6,000 自主线与绝对硬顶、用 OpenFeature 管理 assisted/autonomous 开关，拿 20 条历史理赔（含超限与提示注入用例）验证拦截与 span 关联。

### 4. 软件工厂三循环骨架：六角色分工与类型化交接 【研发·Mastra·参考架构】

B 类说明：骨架来自 Mastra 官方博客《How to Build an AI Software Factory with AI Agents in TypeScript》（作者 Sam Bhagwat，Last updated 2026-12-30，含项目结构、工作流代码与配置原文），①②③⑤ 与 ④ 中的模型、cron、窗口、记忆、存储、可观测配置均为原文明示值；④ 的步数上限、超时、重试、温度原文未涉及，按原文 5 步监控主干与同类实践推导并标 `# 推导`；⑥ 原文给出四维结构化裁决与 throughput/backlog/cycle time 指标但无目标值，按研发运营常识推算并标 `# 推导`。链接：https://mastra.ai/blog/software-factory

**① 场景与边界**
- 干什么：把 GitHub issue/PR、Sentry 错误与告警、部署事件、人工工单等外部信号，经分诊、代码生成、校验、发布、文档、监控六个专职 Agent 与类型化工作流，转成审查过的 PR、发布版本、文档与事件报告。
- 输入：带足上下文的外部信号（GitHub issue/PR、Sentry 堆栈与面包屑、受影响用户数、首次/末次出现时间、部署事件、人工工单）。
- 输出：关联来源信号的 PR、包发布与变更日志、文档 PR 或漂移分诊项、带严重度与处理结果的事件报告、可导出追踪数据。
- 不干什么：不适用于需求每日变化的早期产品、没有测试套件的代码库、每个 diff 都必须人工逐行签核的强监管变更；不让 Agent 自主发布所有类型变更，架构决策、破坏性变更、SEV1 期间保留人工闸门；人工把关的是治理所有 PR 的 Agent 指令，而非逐个 PR 审批。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| `tools/github.ts`（`fetchGithubIssuesTool`、`fetchGithubPRsTool` 等） | 拉取 issue/PR、创建 PR、评论、更新标签、读文件内容 | owner/repo、`state`（默认 open）、labels | 映射后的结构化工作项；缺 token 时返回模拟数据 |
| `tools/sentry.ts`（`fetchSentryIssuesTool`、`fetchSentryAlertsTool`） | 拉取带完整事件上下文的 issue、堆栈、解决 issue、列出活动告警 | Sentry 查询参数 | 结构化异常与告警 |
| `tools/metrics.ts`（`getFactoryMetricsTool`） | 读吞吐、积压、周期时间 | 工厂运行数据 | 健康指标，供分诊排优先级 |
| 六个专职 Agent + Orchestrator | 分诊(P0–P3 + confidence)、代码生成、校验、发布、文档漂移、15 分钟监控；Orchestrator 路由模糊信号 | `triageAgent`、`codeGenAgent`、`validationAgent`、`releaseAgent`、`documentationAgent`、`monitoringAgent` | 类型化工作项、PR 四维裁决、发布卡、健康报告 |
| 类型化工作流 + 调度 + 存储 + 可观测 | `triageWorkflow` / `codeGenWorkflow` / `validationWorkflow` / `releaseWorkflow` / `documentationWorkflow` / `monitoringWorkflow` / `sdlcWorkflow`；`LibSQLStore`；`Memory`；`Observability` | `inputSchema` / `outputSchema` | 每步校验通过的数据、可审计 span |

**③ 编排流程**
```
三循环并行：
  Loop1 主开发环：信号 → 分诊（分类、P0–P3、confidence、去重）→ 代码生成（带测试 PR）
       → 校验（正确性/安全/测试/性能四维 verdict）→ 发布 → 文档
  Loop2 监控反馈环：monitoringWorkflow 每 15 分钟 cron 触发
       pollHealthSignals → detectAnomalies → createIncidents → routeToTriage → generateHealthReport
  Loop3 漂移检测环：PR 合并后文档 Agent 比对代码与文档差异，开分诊项
Orchestrator 路由：bug/feature → codeGenWorkflow；仅文档 → documentationWorkflow；
  生产告警 → monitoringWorkflow；模糊信号 → 先 triage；
  架构决策/破坏性变更/SEV1 → 转人工
每一步用 inputSchema/outputSchema 强校验，坏数据在边界处显式失败，不静默污染下游
```

**④ 关键配置**
```
cron="*/15 * * * *"; windowMinutes=15（默认）  # 原文：monitoringWorkflow
model='anthropic/claude-sonnet-5-5'            # 原文：triageAgent 与 orchestratorAgent；其余未披露
lastMessages=30                                # 原文：Memory
storage=LibSQLStore(id='software-factory', url=process.env.DATABASE_URL ?? 'file:./mastra.db')  # 原文
logger=PinoLogger(name='Mastra', level='info') # 原文
observability=serviceName 'software-factory' + MastraStorageExporter + SensitiveDataFilter  # 原文
detectAnomalies 兜底=anomalies ?? [], healthScore ?? 100, analysisNotes ?? response.text ?? ''  # 原文
priority=P0 到 P3；monitoringWorkflow 主链=5 个 .then() 步骤  # 原文
max_steps=25                                   # 推导：监控环 5 步主干留 5 倍余量，原文未涉及
timeout=30                                     # 推导：单次工具/模型调用超时，原文未涉及
max_retries=1                                  # 推导：只读拉取错误最多重试 1 次，原文未涉及
temperature=0                                  # 推导：分诊与异常检测需稳定结构化输出，原文未涉及
```

**⑤ 失败与兜底**
- 上游步骤产出坏数据 → 类型化 workflow 在交接边界 loud fail，不静默传给下游；`detectAnomalies` 的结构化输出缺失时回退 `anomalies=[]`、`healthScore=100`、`analysisNotes=response.text`。
- 缺 `GITHUB_TOKEN` → 工具返回模拟数据以便本地跑通（生产必须替换真实凭据）。
- 敏感信息泄漏 → `SensitiveDataFilter` 在 span 写入前脱敏；模型与工具 span 全量记录，可导出到既有后端。
- 路由模糊或需要判断 → Orchestrator 先送 triage；架构决策、破坏性变更、SEV1 期间转人工。
- 前端视觉缺陷 → 原文建议补 Playwright 流程、截图检查、视觉差异与 UX 敏感变更人工审查。
- 人工介入点：批准治理全部 PR 的 Agent 指令、架构决策、破坏性变更、校验失败与活跃事件、UX 敏感审查。

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 校验 Agent 对 PR 的四维裁决 | 正确性、安全、测试、性能均输出结构化 verdict 与问题清单（原文机制；通过率目标原方案未涉及） |
| 分诊质量 | 每条信号带 type、priority(P0–P3)、confidence 并与既有工作去重（原文机制） |
| 工厂健康指标 | 吞吐、积压、周期时间（原文 `metrics.ts`）；健康报告 `HealthReportSchema`（原文） |
| 结构化输出合法率 | ≥98%（推算值，按 5 步类型化交接业务常识） |
| 监控环按时触发率 | ≥99%（推算值，按 `*/15 * * * *` 调度可靠性常识） |
| 线上 MTTR、PR 合并时长、成本 | 原方案未涉及 |

**机会点**：给已有 GitHub + Sentry 的中型研发团队搭「分诊—生成—校验—发布—文档—监控」六工位——第一步只启用 `monitoringWorkflow` 的 15 分钟轮询与 `HealthReportSchema`，2 周内验证从告警到分诊项的自动转化率。

## 本篇机会点小结

**一、最值得动手的一条**：国 1（六步研发工单分级思考编排）。给谁做——用国产大模型跑多步研发工单、苦于「一步一思考」延迟与思考 Token 账单的团队。第一步做什么——把现有六步工单按原文 `THINK_TOOLS` 逻辑标成 4 个 OFF、2 个 ON，在 Function Call 守卫里加 JSON Schema 强校验与「缺参升档最多 2 次」熔断，再按字典序固化工具 Schema 保住前缀缓存。多久验证——2 周内用同一组 6 步工单对比全开思考基线，直接看思考 Token 3,440→1,420 与端到端 6,650→3,365 毫秒这类硬指标是否复现，启动成本万元级。它比外 1、外 2 更容易局部改造，也比国 3、外 3 更少组织与基建依赖。

**二、被验证的需求**：国 1 给出 5/6 前缀命中、复用 64,000 Token、思考 Token 降 58.7%、耗时降 49.4% 的实测账；国 2 用 20/20 黄金用例、171 项测试与 G2 恢复 0/3→3/3、G5 资格 3/21→21/21 证明写路径门禁已有人真金白银地做；国 3 是五个月净下线 300,105 行（29.75%）、健康度 53.5→69.1 的大工程持续投入；外 1 在约 10 天内记录 1,166 次运行、312 个变更、约 2.45 亿 Token、13,960 Agent 分钟，说明角色分工与门禁已被真实使用；外 2 五任务三遍对比总付费 0.798 美元、出厂 15/15，隐藏测试单轮 0.088 美元；外 3 以 €6,000 自主线和 €50,000 硬顶把理赔支付边界写进网关；外 4 的六工位与 15 分钟监控环已有完整可运行源码。

**三、明显的空位**：国 1 与国 4 都缺步数上限/超时/重试与线上单任务成本，思考档位路由器与线索评分模板尚无标准化中间件；国 2 明说工具步数硬顶「文档提过、代码未落实」，真实登录、脱敏与链路追踪也没做，带硬顶与脱敏的售后门禁套件仍是空位；国 3 的动态死代码与重复合并只完成试点/扫描，跨服务与数据资产联动治理无人做好；外 1 的 255/312 个变更只有运行记录没有结果行、且 352 个 worktree 未清理，「结果行必填」的交付卡是空位；外 2 的第七工位「眼睛」尚未投入真实请求，视觉与页面结果验收缺标准件；外 3 自己承认未实现记录级数据授权与 Kubernetes 审计策略，且演示中审批人身份只是表单文本，受监管行业的可验证审批人身份链仍是空位；外 4 与国 4 两个参考骨架都缺线上通过率与成本目标，带标注集与验收门的部署模板仍缺位。

**四、本篇结论**：今天的 Agent 落地方案已把「确定性放在模型前面」做成可复制的工程件——按步开关思考、按角色拒绝命令、按隐藏测试验货、按网关金额硬顶放行；仍留在原地的是结果记录与线上验收，八条里有五条拿不出可独立复核的线上任务完成率、人工介入率与单任务成本。

资料库：已上传 2027-01-02_Agent落地方案.md（ID：PI1M7XwQzkVK8120H5YJp3）
GitHub：已推送 daily/2027-01-02/Agent落地方案.md
