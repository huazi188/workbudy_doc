# Agent 落地方案汇总（2026-12-27）

今天是隔天执行的执行日（校验输出 0），覆盖窗口为过去 48 小时（2026-12-25 全天至 2026-12-27 早 7:15）；方案类内容产出慢，另按 30 天口径收录完整设计文档，B 类参考架构不按发布时间筛，每条标注真实发布日期。国内最值得照着搭的是**国内第 2 条 Kitta 代码评审初筛 Agent**：规则优先、token 预算、灰度与验收指标全部给出具体值，边界写死「不阻塞合并、不自动改代码」；国外最值得照着搭的是**国外第 1 条 Claude Managed Agents PR 取证与补丁修复**：四角色分工、云沙箱隔离、单环节预算与「补丁必须通过 pytest」构成可直接复用的硬门槛。共 8 条：国内 4 条（全 A 类）、国外 4 条（A 类 3、B 类 1）；已剔除只讲效果的报道、产品通稿、通用平台介绍，以及与历史日报重复的美团 AIDE、美团 Ontology、Keeta 等来源。

## 条目汇总表

| # | 条目 | 关键事实（含数据） | 机会点摘要 | 标签 |
|---|---|---|---|---|
| 1 | 缺陷与回归测试协同 | bug Agent 近 10 天领 52 个任务、>80% 进入交付，62 场景覆盖率 >99% | 测试 Agent 编排轻量包 | 【研发·HiFox·Claude Code/Codex】 |
| 2 | 代码评审规则优先初筛 | 有效评论率 ≥45%、每变更 ≤5 条，人工评审时长降 ≥15% | 规则优先评审初筛插件 | 【研发·Kitta·规则+模型】 |
| 3 | 订单工单跨会话协同 | 工单 CS-0317 导出由 1000 笔恢复 1001 笔，服务重启后接班实例续办 | 工单协同与重启续办中间件 | 【客服·阿里云云原生·AgentScope Durable】 |
| 4 | 客服意图路由与转人工 | 接管率健康区间 5%~15%，2000 条政策混合检索召回@3 为 0.89 | 接管率看板与状态机模板 | 【客服·CSDN 工程实践·FastAPI/LangGraph/FAISS/Redis】 |
| 1 | PR 取证与补丁修复 | 四 Agent 分工，单环节预算 $1.00/$1.50/$0.10/$1.00，演示成本 $0.26 | 证明规则加沙箱评审修复 | 【研发·Anthropic·Claude Managed Agents】 |
| 2 | 多评审互补聚合 | 140 万 PR 在线实验，$3/PR 混合模型关键 bug 检出 61.3%→66.2% | 多模型互补评审网关 | 【研发·GitHub·多模型投票/聚合】 |
| 3 | 发票异常生产基建栈 | 15 位 FDE 中 14 位开工时基建未就位，100 用例×5 次=500 runs | 网关加可观测加发布门禁 | 【财务·Anthropic·MCP 网关/Eval/CI-CD】 |
| 4 | 路由鉴权批量审计 | 默认 16 并发可配 1~256，schema 重试 5 次、停滞重启 5 次 | 批量鉴权审计工作流脚本 | 【研发·Claude Code Dynamic Workflows·参考架构】 |

## 机会点汇总表

| # | 机会点 | 类别 | 赛道 | 启动成本 | 验证周期 | 第一步 | 证据来源 |
|---|---|---|---|---|---|---|---|
| 1 | 测试 Agent 编排轻量包 | 企业落地 | 研发效能 | 万元级 | 2 周 | 整理 API 清单与回归场景，跑通缺陷到证据闭环 | 本篇第 1 条（国内） |
| 2 | 规则优先评审初筛插件 | 企业落地 | 研发效能 | 万元级 | 2 周 | 圈定高风险目录，用 50 条标注 PR 做灰度 | 本篇第 2 条（国内） |
| 3 | 工单协同与重启续办中间件 | 企业落地 | 客服售后 | 十万元级 | 1-3 个月 | 打通工单号与 CI 回调，做重启续办演练 | 本篇第 3 条（国内） |
| 4 | 接管率看板与状态机模板 | 企业落地 | 客服售后 | 万元级 | 2 周 | 建混合检索基线，按 5%~15% 接管率调阈值 | 本篇第 4 条（国内） |
| 1 | 证明规则加沙箱评审修复 | 企业落地 | 研发效能 | 千元级 | 2 周 | 只对非保护 src 目录启用 verifier 取证 | 本篇第 1 条（国外） |
| 2 | 多模型互补评审网关 | 企业落地 | 研发效能 | 十万元级 | 1-3 个月 | 2~3 模型并行评审历史 PR，票数阈值 2 去重 | 本篇第 2 条（国外） |
| 3 | 网关加可观测加发布门禁 | 企业落地 | 企业 Agent 工程化 | 十万元级 | 1-3 个月 | 写 5 条专家用例与一键跑 transcript 的 eval | 本篇第 3 条（国外） |
| 4 | 批量鉴权审计工作流脚本 | 企业落地 | 研发安全 | 千元级 | 2 周 | 固定 meta 与 schema，在 20 个路由上校准误报 | 本篇第 4 条（国外） |

# 第一部分：国内 / China

### 1. 缺陷处理与回归测试 Agent 协同：把缺陷单交给 bug Agent，由测试 Agent 用统一上下文补齐回归证据 【研发·HiFox·Claude Code/Codex】

来源：HiFox 官方博客（2026-12-07，作者 Vano，一手原文）；A 类，含三层上下文分层、Agent 规模与真实产出数据，未披露运行时步数与超时参数。

**① 场景与边界**
- 干什么：面向研发团队的「缺陷处理 + 回归测试」环节，在一个人机协作工作区内挂载分工 Agent，承接缺陷定位修复、回归用例生成执行与证据产出，人只在关键节点确认。
- 输入：代码仓、需求/缺陷单、约 1000 个 API 的接口清单、62 个测试场景、人工文字指令与截图/录屏素材。
- 输出：缺陷修复提交、可执行回归测试与覆盖率报告、截图/录屏证据、可进入交付的变更清单。
- 不干什么：不替研发负责人做架构决策、不自行上线发布、不改写与缺陷无关的业务代码；原文未披露自动合并策略，故不包含自动合入。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| Claude Code / Codex 运行时 | 执行编码与测试任务 | 任务描述 + 三层上下文 | 代码变更、测试脚本 |
| 代码上下文层 | 提供仓库与变更上下文 | 代码仓、分支 | 文件树、diff、符号信息 |
| 文档上下文层 | 提供需求与接口规范 | 需求文档、API 清单 | 规范文本、接口定义 |
| 任务上下文层 | 记录待办、进度与验收口径 | 缺陷单、任务看板 | 任务状态、交付判定 |
| Bug Agent（案例名「张无忌」） | 领取缺陷单并推进修复 | 缺陷描述 + 复现材料 | 修复提交、验证结论 |
| 测试 Agent（5 个） | 生成并执行回归用例、产出证据 | 接口清单 + 场景集 | 用例、覆盖率、截图/录屏 |
| 共享开发/测试机 | 统一执行环境 | 构建产物、测试脚本 | 运行结果 |

**③ 编排流程**
```
1. 人在工作区录入缺陷/需求 → 任务上下文层生成任务卡与验收口径
2. 主工作区按任务类型派发给对应 Agent（bug Agent / 5 个测试 Agent），并写入共享上下文层
3. Bug Agent 读代码上下文层 + 文档上下文层，定位根因并给出修复提交
4. 测试 Agent 在共享开发/测试机上按 62 个场景执行回归，产出覆盖率与截图/录屏证据
5. 结果回写任务上下文层；满足验收口径标为「可进入交付」，否则退回步骤 3
6. 人工抽取关键交付物做确认，后续发布流程不在本 Agent 边界内
```

**④ 关键配置**
```
context_layers = 3              # 代码 / 文档 / 任务三层（原文）
associated_agents = 200+        # 关联 Agent 总数（原文）
visible_agents = 80+            # 工作区可见 Agent（原文）
automations = 30+               # 自动化条目（原文）
enabled_automations = 20+       # 已启用自动化（原文）
test_agents = 5                 # 测试 Agent 数量（原文）
api_surface = 1000              # 约 1000 个 API（原文）
test_scenarios = 62             # 测试场景数（原文）
runtime = "Claude Code / Codex" # 原文
max_steps / timeout / max_retries / temperature = 原方案未披露
```
缺口：max_steps、timeout、max_retries、temperature 未披露。

**⑤ 失败与兜底**
- 缺陷定位偏差 → 测试 Agent 回归不通过，任务上下文层退回 Bug Agent 重做；未进入交付的任务由人工介入
- 日志挤占上下文 → 代码/文档/任务三层分离，大段测试日志留在各自工作区而非主会话
- 关键交付确认 → 人工检查修复提交与测试证据后决定是否进入交付
- 死循环与重复操作 → 原方案未涉及

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 单个 bug Agent 承接量 | 近 10 天 52 个任务，>80% 进入交付（原文案例） |
| 回归测试场景数 | 62 个（原文） |
| 接口覆盖率 | >99%（原文） |
| 累计测试执行时长 | 25 小时（原文） |
| 单次需求证据产出 | 71 张截图 + 8 段录屏（原文） |
| 首次解决率 / 平均步数 / 单任务成本 / 人工介入率 | 原方案未涉及 |

**机会点**：给中小研发团队做「测试 Agent 编排 + 用例资产沉淀」的轻量落地包——第一步把现有 API 清单与回归场景整理成任务上下文层，先用 1 个 bug Agent + 2 个测试 Agent 跑通「缺陷→修复→回归证据」闭环，用覆盖率与进入交付比例验证。

来源：http://hifox.com/blog/hifox-agent-collaboration-architecture

### 2. 代码评审规则优先初筛 Agent：只做合入前初筛，规则命中才调模型并严控 token 与评论数 【研发·Kitta·规则+模型】

来源：CSDN 技术文章（2026-12-06，作者 Kitta，一手工程实践）；A 类，四层架构、YAML 配置、token 预算与验收指标齐全。

**① 场景与边界**
- 干什么：PR 合入前的代码评审初筛，按风险与规则挑出值得人工关注的问题并控制评论数量。
- 输入：PR diff、仓库 YAML 配置、符号与调用链上下文、近 90 天历史提交约定。
- 输出：不超过上限的评审评论清单（含位置、依据、严重度），不输出合并结论。
- 不干什么：**不阻塞合并、不自动修改代码、不下「通过/拒绝」结论**；风险低于阈值时跳过模型，不做全量语义评审。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 变更解析器 | 切分 diff、提取文件路径与改动行 | PR diff | 变更单元列表 |
| 上下文召回器 | 按符号深度、调用深度、历史窗口召回上下文 | 变更单元、repo 配置 | 符号/调用链/历史约定片段 |
| 规则引擎 | 高风险路径与静态规则初筛 | 路径、风险规则 | 风险分级与是否进入模型 |
| 模型评审器 | 在 token 预算内对候选问题做语义判断 | 上下文包、`temperature=0.2` | 候选评论 |
| 聚合降噪器 | 去重并裁剪超量评论 | 候选评论 | 最终评论清单 |
| 灰度与评测脚本 | 用标注变更做回归评测 | 50–100 条标注变更 | 有效评论率、误报率 |

**③ 编排流程**
```
1. 变更解析：按文件/函数切分 diff，过滤无关改动
2. 上下文召回：symbol_depth=1、caller_depth=1、history_window_days=90、history_max_items=3
3. 规则优先：命中 high_risk_paths（billing/auth/migration）才进模型；risk_level<1 且 skip_model_below_risk=1 直接跳过模型
4. 模型评审：unit_token_limit=10000 内组装 system/rules ~600、diff ≤3000、symbols ≤2500、call-chain ≤1500、history/conventions ≤1200、output reserve ~800；temperature=0.2、max_retries=2、timeout_seconds=45
5. 聚合降噪：去重后按 max_comments_per_file=3、max_comments_total=8 裁剪
6. fail_open=true：超时或异常放行，不阻塞 PR
7. 灰度放量 + 50–100 条标注变更评测
```

**④ 关键配置**
```
budget.unit_token_limit = 10000        # 单变更总预算 8000~12000（原文）
budget.max_units_per_change = 40       # 防死循环上限（原文）
budget.max_comments_per_file = 3
budget.max_comments_total = 8
context_split = "system/rules ~600; diff ≤3000; symbols ≤2500; call-chain ≤1500; history/conventions ≤1200; output reserve ~800"
risk.high_risk_paths = ["**/billing/**", "**/auth/**", "**/migration/**"]
risk.skip_model_below_risk = 1
recall.symbol_depth = 1
recall.caller_depth = 1
recall.history_window_days = 90
recall.history_max_items = 3
model.temperature = 0.2
model.max_retries = 2
model.timeout_seconds = 45
model.fail_open = true
```

**⑤ 失败与兜底**
- 模型超时或报错 → `fail_open=true`，跳过评审、不阻塞合并
- 低风险变更 → 规则层判定风险不足即跳过模型，控制成本与噪声
- 评论过多 → 每文件 ≤3 条、总量 ≤8 条硬上限裁剪
- 单变更反复拆解 → `max_units_per_change=40` 封顶，避免死循环
- 高风险路径漏过 → billing/auth/migration 强制进入模型评审
- 人工介入点 → 人类评审者决定是否采纳评论并合并代码

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 有效评论率 | ≥45%（原文） |
| 单次变更评论数 | ≤5 条（原文评测口径；配置上限总量 8） |
| 人工评审时长下降 | ≥15%（原文） |
| 评测样本量 | 50–100 条标注变更（原文） |
| 平均步数 / 单任务成本 / 人工介入率 | 原方案未涉及 |

**机会点**：给有自研代码平台的团队做「规则优先 + fail_open」评审初筛插件——第一步从 billing/auth/migration 三类目录与 50 条历史标注 PR 起步，按有效评论率 ≥45% 与人工评审时长降幅灰度验收。

来源：https://blog.csdn.net/weixin_28829903/article/details/171951057

### 3. 订单售后工单 Super-agent：主会话跟进工单，四个异步 Worker 分工核查并在服务重启后续办 【客服·阿里云云原生·AgentScope Durable】

来源：阿里云云原生（掘金，2026-12-07，作者刘军、巳酉，一手工程文章）；A 类，含工单 CS-0317 完整编排与 Java 代码骨架，未披露步数/超时等运行参数。

**① 场景与边界**
- 干什么：订单客服工单的跨团队协同推进（如商户反馈导出漏行），主会话 Router 记住目标、验收条件与已派任务，异步 Worker 分头复现、找对账样表、修复与评审。
- 输入：工单号（案例 CS-0317）、商户反馈与订单号、导出文件、财务补充要求、CI 回归通知。
- 输出：给客服的阶段性答复与最终核实结论、写回工单的证据与版本记录。
- 不干什么：不执行正式上线发布、不替财务确认月结、不直接改订单数据；工单在商户确认对账成功前不办结。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 工单接入服务 | 按工单号找回 Session，接收 CI 通知并按时复查 | 工单号、事件 ID、CI 回调 | DurableTurn、状态写回 |
| Router（`orders-router` v1） | 主会话跟进、记住目标与已派任务、投递新线索 | 商户/财务输入 | 派工指令、阶段答复 |
| reproduce Worker | 复现导出漏行 | 订单号 + 导出文件 | 根因结论（每页 1000 笔读完第一页即停） |
| compatibility Worker | 找财务对账旧样表 | 工单上下文 | 旧样表文件 |
| fix Worker | 修复翻页并核对表头列名与顺序 | 旧样表、财务要求 | 补丁提交（第一版/第二版） |
| review Worker | 按指定提交重跑导出 | commit、checkName | 核实结果 |
| Durable 后端 | 持久化 Session/Thread/Turn/Job 与检查点 | 状态读写 | 重启后接续执行 |

**③ 编排流程**
```
1. 客服建单 CS-0317 → runtime.createSession(SessionKey("customer-service","CS-0317"), "orders-router")
2. ticket.submit("support:CS-0317:opened", "后台有 1,001 笔订单，导出表只有 1,000 笔...") → 返回 DurableTurn
3. Router 并行派发 reproduce 与 compatibility 两个 async Worker；受理即拿到任务 ID，Router 结束本轮
4. reproduce 回报「第 1001 笔还在订单系统，只是没写进文件」→ Router 先答复商户「先别用这份文件结账」
5. 财务补充「月结脚本按列号取值，列名和顺序都别动」→ 接入服务按工单号找回同一 Session，转交原 fix Worker 产出第二版补丁
6. Router 等待第二版 CI 回归并结束本轮；接入服务收通知，通知迟到则按记录的版本与检查名向 CI 复查
7. 服务重启 → 接班实例读等待记录、从已提交检查点接续；忽略第一版通过通知，只认第二版
8. 第二版通过 → 派 review Worker 按指定提交重跑导出，结果写回 CS-0317；工单保持开放直至商户确认对账成功
```

**④ 关键配置**
```
harness = "orders-router" / "v1"
subagents = ["reproduce", "compatibility", "fix", "review"]  # SubagentDeclaration.async
durable_objects = ["Session", "Thread", "Turn", "Job"]
session_key = SessionKey("customer-service", "CS-0317")
backend = "共享 SQLite（离线双 JVM 示例）；生产按实际部署选型"
event_idempotency = "稳定请求 ID，同一事件重投时取回原 Turn"
handoff = "节点租约到期后，加载同版本 Agent 定义的实例从最近检查点接手"
max_steps / timeout / max_retries / temperature = 原方案未披露
```
缺口：max_steps、timeout、max_retries、temperature 未披露。

**⑤ 失败与兜底**
- Worker 慢阻塞主会话 → 异步派工受理即返回任务 ID，先回来的结果先用，只有下一步依赖两份证据才等齐
- CI 通知迟到或乱序 → 接入服务按工单记录的版本与检查名向 CI 复查；第一版通过不触发下一轮，仅认第二版
- 服务重启 → Durable 保存等待记录与检查点，接班实例续办，商户无需重新报障
- 事件重投 → 稳定请求 ID 取回原 Turn，避免重复派工
- 人工介入点 → 财务补充列名/顺序约束、维护者批准上线、商户确认对账成功

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 工单案例结果 | CS-0317 导出从 1000 笔恢复到 1001 笔，列名与顺序与旧样表一致（原文） |
| 跨实例续办 | 服务重启后不丢等待条件、商户无需重复报障（原文） |
| 首次解决率 / 平均步数 / 单任务成本 / 人工介入率 | 原方案未涉及 |

**机会点**：给电商、ERP 或售后团队做「跨会话工单协同 + 重启续办」中间件——第一步把现有工单号与 CI 回调打通，用「派工受理即返回 + 稳定事件 ID + 等待记录持久化」做可复现的重启演练。

来源：https://juejin.cn/post/7716496227805806627

### 4. 客服意图路由与人工接管 Agent：四层架构加显式状态机，把转人工决策收口在路由层 【客服·CSDN 工程实践·FastAPI/LangGraph/FAISS/Redis】

来源：CSDN DevPress / 北京朝阳 AI 社区（2026-12-22，作者七夜zippoe，一手工程实践）；A 类，含完整依赖版本、代码骨架、失败降级表与内部评测数字。

**① 场景与边界**
- 干什么：中后台智能客服的意图路由、多轮填槽、知识检索与业务工具执行，在不确定或异常时平滑转人工。
- 输入：用户消息（微信/网页/App）、鉴权信息、政策知识库、订单/物流/退费等业务接口。
- 输出：可执行的业务动作结果或带引用的回复；异常时输出携带完整上下文的人工接管工单。
- 不干什么：不做单轮 FAQ 问答机器人、不替代规则引擎处理高度重复的小业务；高危动作（退费、账户）不自动执行，强制人工或二次确认；「多轮交互、业务闭环、长尾复杂」三条未全中则不建议投入工程化。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| FastAPI 接入层（`app.py`） | 渠道适配、鉴权、限流、输入脱敏 | HTTP 请求 | 标准化请求与回复 |
| 路由层（`router.py`，LangGraph 0.2.34） | 结构化意图抽取（`gpt-4o-mini`，`temperature=0`）+ 显式状态机 + 接管决策 | 文本、`DialogState` | 意图枚举、下一步状态、handoff 标志 |
| 知识检索（`knowledge.py`，FAISS 1.8） | 混合检索 + 重排，`text-embedding-3-small` 1536 维 | query | 片段与来源 |
| 业务工具（`tools.py`） | 封装订单/物流/退费接口，参数与权限校验 | 槽位参数 | 接口结果 |
| 状态存储（`state_store.py`，Redis 5.0.7） | 保存 `DialogState` 并带 TTL | sid、`DialogState` | 可恢复会话快照 |
| 人工接管队列（`handoff.py`） | 携带上下文入队并去重 | ticket 上下文包 | 排队工单 |

**③ 编排流程**
```
1. 接入层鉴权 / 限流 / 脱敏 → 送路由层
2. 两道闸意图识别：intent not in INTENTS 或 conf < 0.6 → "未知转人工"；否则进入对应意图状态
3. 状态机按「意图→槽位」表追问必填槽位并做字段校验，状态快照写 Redis（ttl=1800）
4. 需知识 → 能力层混合检索 + 重排取 top_k=3，取前 1~2 段拼 prompt，答案带引用
5. 需动作 → 调用业务工具；接口超时在重试预算内重试，第二次异常或预算耗尽转人工
6. 路由层是唯一转人工决策点：入队前告知，入队携带 sid/intent/slots/transcript/knowledge/ts，handoff:{sid} 去重（ex=3600）
7. 人工处理后把最终处理方式标注回流知识库
```

**④ 关键配置**
```
INTENTS = 7 个业务意图 + 1 个"未知转人工"   # 建议收敛到 8~15 个业务意图 + 1 兜底（原文）
threshold = 0.6              # 意图置信度起点，按接管率看板动态调（原文）
temperature = 0              # 意图识别模型 gpt-4o-mini（原文）
state_ttl = 1800             # 秒，30 分钟无交互视为会话结束（原文）
handoff_dedup_ttl = 3600     # 秒，防重复入队（原文）
knowledge_chunk = "200~500 字"    # 语义边界切块（原文）
near_duplicate_merge = 0.95       # 相似度 >0.95 合并（原文）
embedding_dim = 1536         # text-embedding-3-small（原文）
top_k = 3                    # 检索默认；回答拼前 1~2 段（原文）
dependencies = "Python 3.11.9; fastapi==0.111.0; uvicorn==0.30.1; langgraph==0.2.34; faiss-cpu==1.8.0; openai==1.40.0; pydantic==2.7.4; redis==5.0.7"
interface_timeout / tool_retry / rate_limit = 原方案未披露
```
缺口：接口超时秒数、重试次数与间隔、限流数、槽位超时 N 秒未披露。原文对 FastAPI 版本存在「3.0」与「0.111.0」两处不一致，此处取依赖清单锁定版本。

**⑤ 失败与兜底**
- 接入层渠道抖动或刷接口 → 限流 + 队列 + 返回排队提示
- 路由层全低置信 → 直接转人工，不硬猜
- 检索层向量库不可用 → 退回关键词检索或转人工
- 工具层业务接口超时 → 重试预算内重试，超则转人工；状态机第二次异常即转人工并保留已填槽位
- 兜底层人工满负荷 → 排队 + 预计等待时长告知
- 会话过期与重复入队 → Redis TTL 1800 秒自动过期；`handoff:{sid}` 3600 秒去重
- 人工介入点 → 低置信、工具异常、重试预算耗尽、高危动作，均由路由层统一收口

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 接管率健康区间 | 5%~15%（<5% 抽检是否硬编；15%~30% 补知识库/加工具；>30% 重评估是否该 Agent 化） |
| 召回率@3（混合 + 重排） | 0.89（内部 2000 条政策评测；纯 BM25 0.71、纯向量 0.78） |
| 答案准确率（混合 + 重排） | 0.86（同上评测；纯 BM25 0.68、纯向量 0.74） |
| 阶段验收 | 阶段一回答可溯源不硬编；阶段二能完成退查改；阶段三异常必转人工 |
| 平均步数 / 单任务成本 / 首次解决率 | 原方案未涉及 |

**机会点**：给已有客服中后台的团队做「接管率分级运营看板 + 显式状态机」交付模板——第一步把现有 FAQ 与约 2000 条政策建成混合检索基线，以 0.6 置信门槛起步，按 5%~15% 接管率区间调参并上线分级看板。

来源：https://devpress.csdn.net/aibjcy/6b2a2ccbfab7a3703e0a05ce.html

# 第二部分：国外 / International

### 1. PR 取证与补丁修复 Agent：finder/verifier/patcher/runner 四角色分工，只交付经 pytest 验证的补丁 【研发·Anthropic·Claude Managed Agents】

来源：Claude Cookbook（2026-12-07，作者 Omeed Mariani，一手原文）；A 类，云沙箱配置、四角色模型、预算计时器与保护路径清单齐全。

**① 场景与边界**
- 干什么：对 Pull Request 做自动评审、证据验证与补丁修复，只把「已证明 + 已修复 + 测试通过」的结果交给开发者。
- 输入：PR diff、仓库代码、测试命令与依赖约束、预算与计时器配置。
- 输出：经证据验证的 finding 列表、可通过测试的修复补丁、单任务成本账单。
- 不干什么：不自动合并 PR、不修改受保护路径（`tests/*`、`*conftest.py`、`.github/*`、`pyproject.toml`、`pytest.ini`、`setup.cfg`、`tox.ini`、`.pytest.ini`、`pytest.toml`、`pytest.py`）、不联网安装依赖，也不做无证据的猜测性修复。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| `client.beta.environments.create` | 创建 cloud 沙箱 `pr-review` | 环境配置（type=cloud、limited networking） | 环境 ID |
| finder（`claude-sonnet-5-5 high`） | 从 diff 找出候选问题 | PR diff + 代码 | 候选 findings（演示 F1/F2/F3） |
| verifier（`claude-sonnet-5-5 medium`） | 在沙箱内复现并证明问题 | 候选 finding + 沙箱 | 证据或证伪结论 |
| patcher（`claude-sonnet-5-5 high`） | 对已证问题生成补丁 | 已证 finding + 保护路径清单 | 补丁 diff |
| runner（`claude-haiku-5-5 low`） | 执行 pytest 验证补丁 | 补丁 + 沙箱（`pytest==9.2.0`、Python ≥3.11） | 测试通过/失败 |
| `toolset()` / `custom()` | 定义受控工具集 | 工具声明 | Agent 可调用工具 |
| 预算与计时器 | 限制单环节花费与时长 | 见④ | 截断信号 |

**③ 编排流程**
```
1. 建云环境 pr-review：networking.type="limited"，allowed_hosts=[]，allow_package_managers=False
2. finder 扫 PR diff → 产出候选 F1/F2/F3（find 预算 $1.00 / 10 分钟）
3. verifier 对候选逐条复现取证，最多取 MOST_PROOFS=3 条进入证明（prove 预算 $1.50 / 12 分钟）
4. 仅「已证明」的 finding 进入修复：patcher 生成补丁，避开 PROTECTED 清单（fix 预算 $1.00 / 10 分钟，MOST_FIXES=2）
5. runner 在隔离沙箱用 TEST 命令跑 pytest 验证补丁（run_once 预算 $0.10 / 8 分钟）
6. 汇总「已证明 + 已修复 + 测试通过」的结果交开发者；演示总花费 $0.26
```

**④ 关键配置**
```
env.config = {type:"cloud", networking:{type:"limited", allowed_hosts:[], allow_package_managers:false}}
finder   = "claude-sonnet-5-5 high"    # budget find     = $1.00, timer = 10 min
verifier = "claude-sonnet-5-5 medium"  # budget prove    = $1.50, timer = 12 min
patcher  = "claude-sonnet-5-5 high"    # budget fix      = $1.00, timer = 10 min
runner   = "claude-haiku-5-5 low"      # budget run_once = $0.10, timer = 8 min
MOST_PROOFS = 3
MOST_FIXES  = 2
TEST = "python -P -m pytest -q -p no:cacheprovider"   # pytest==9.2.0, Python >= 3.11
PROTECTED = ["tests/*","*conftest.py",".github/*","pyproject.toml","pytest.ini","setup.cfg","tox.ini",".pytest.ini","pytest.toml","pytest.py"]
temperature / max_retries = 原方案未披露
```

**⑤ 失败与兜底**
- 候选问题无法复现/证明 → verifier 证伪即丢弃，不进入 patcher（演示中仅 F1 被证明并修复）
- 命中受保护路径 → PROTECTED 清单禁止改动测试与配置文件，防止「改测试让用例通过」
- 补丁测试不通过 → runner 的 pytest 结果为硬门槛，不通过不交付
- 预算或计时器耗尽 → `$1.00/$1.50/$0.10/$1.00` 与 10/12/8/10 分钟上限截断单环节
- 沙箱外泄或装包 → limited networking、空 allowed_hosts、禁包管理器
- 人工介入点 → 开发者审阅已证明 findings 与补丁后决定是否合入

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 单 PR 评审修复成本 | $0.26（原文演示） |
| 单环节预算上限 | find $1.00 / prove $1.50 / run_once $0.10 / fix $1.00 |
| 单环节时长上限 | 10 / 12 / 8 / 10 分钟 |
| 证明与修复数量上限 | MOST_PROOFS=3、MOST_FIXES=2 |
| 测试验证 | `python -P -m pytest -q -p no:cacheprovider` 通过 |
| 线上召回率 / 精确率 / 人工介入率 | 原方案未涉及（cookbook 演示未披露大规模线上指标） |

**机会点**：给 Python 研发团队做「证明规则 + 云沙箱」的 PR 评审修复流水线——第一步只对 `src/` 非保护路径与单一 pytest 基线仓启用 verifier 取证，以 $0.26/PR 级成本与「补丁必须通过 pytest」为准入门槛。

来源：https://platform.claude.com/cookbook/managed-agents-cma-review-pull-requests

### 2. 多评审 Agent 互补聚合：多个独立 reviewer 并行找 bug，再用投票或聚合 Agent 合成一份低噪声评审 【研发·GitHub·多模型投票/聚合】

来源：GitHub 官方博客（2026-11-30，作者 Alejandro Carderera de Diego、Timothée Defoin，一手原文）；A 类，含三档模型编排、投票阈值实验、140 万 PR 在线实验与成本/耗时口径。

**① 场景与边界**
- 干什么：PR 合入前的 AI 代码评审，用互补的独立评审 Agent 并行找 bug，再合成一份去重、分级的评审。
- 输入：PR diff、仓库上下文（团队约定、允许的例外、历史高频错误）、档位配置。
- 输出：去重并按 critical/moderate/low 分级的评审意见清单，附 addressed/ignored/false positive 判定。
- 不干什么：不自动修改代码、不自动合并；三档使用相同工具与评审 prompt，档位只改变投入强度；原文未披露自动阻塞合并策略。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 独立评审 Agent 池 | 并行扫描 diff，互补模型覆盖不同盲区 | PR diff + 仓库上下文 | 候选 findings |
| 投票聚合器 | one-shot LLM 调用去重，低于票数阈值的抑制 | 全部候选 findings、阈值 | 保留 findings |
| Agentic 聚合器 | 用模型核对、消歧、复核每个 finding | 全部候选 findings + 关联文件 | 精修后评审 |
| 严重度分级 Agent | 按 rubric 标 critical/moderate/low | finding | 严重度标签 |
| 处置判定 Agent | 判断评论被修复、忽略还是误报 | 评论 + 合并后 PR 状态 | addressed/ignored/false positive |
| ReviewBench 与线上实验 | 离线基准 + 在线 A/B 评估 | 代表性 PR、生产对齐指标 | Recall、Precision、成本 |

**③ 编排流程**
```
1. 按档位并行启动独立 reviewer（Lite 4× / Balanced 3× / Max 8×），共用同一工具与评审 prompt
2. 汇总全部候选 findings 并去重
3. 按档位选择聚合：Lite 用投票（低于票数阈值抑制）；Balanced/Max 用 agentic 聚合（复核关联文件、消除误报与低价值 nit）
4. 严重度分级 Agent 给每条 finding 打 critical/moderate/low
5. 输出一份 cohesive review；合并后由处置判定 Agent 标 addressed/ignored/false positive
6. 用 ReviewBench 定初版配置，再经线上实验调优档位与投票阈值
```
原文投票阈值示例：阈值 1 → 2 真阳性 + 1 误报（精确率 67%、召回率 100%）；阈值 2 → 2 真阳性 + 0 误报（精确率 100%、召回率 100%）；阈值 3 → 1 真阳性 + 0 误报（精确率 100%、召回率 50%）。

**④ 关键配置**
```
Lite     = 4× GPT-5.6 Luna + voting
Balanced = 3× GPT-6.1 Sol + GPT-6 Astra (agentic aggregation)
Max      = 4× GPT-6.1 Sol + 2× Claude Opus 5.5 + 2× GPT-6 Astra + GPT-6.1 Sol (agentic aggregation)
independent_run_prob = "1-(1-p)^n；p=0.6 时 n=2→84%、n=3→94%，同模型第 3 次后边际递减"
target_cost_step = "目标成本每档约 6× 递增"
duration = "Lite/Balanced 约 4 分钟；Max 中位 12 分钟、P90 20 分钟"
voting_threshold = "按 PR 动态选择，原文示例 1/2/3"
工具层 timeout / retries / temperature = 原方案未涉及
```

**⑤ 失败与兜底**
- 单模型盲区 → 混合不同厂商模型互补；ReviewBench 上 $3/PR 混合比单模型上限高 4.9 个百分点
- 重复评论与误报 → 投票按阈值抑制低票发现；agentic 聚合复核关联文件剔除误报（如已有 404 guard 却报「空指针崩溃」）
- 噪声过多 → 按严重度分级并控制每评审条数（Lite/Balanced 约 1.1~1.2 条，Max 约 2 条）
- 延迟过高 → Lite/Balanced 约 4 分钟用于迭代中高频评审，Max 仅作合并前终审
- 人工介入点 → 开发者读评审并决定是否修复；被用户明确标为无效的评论计入 false positive

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| 混合模型收益（ReviewBench，$3/PR） | 关键 bug 检出率 61.3% → 66.2%（+4.9 个百分点） |
| 在线实验规模 | 140 万 PR（9/16–10/7，Lite/Balanced）+ 3 万次内部评审（10/2–10/7，Max） |
| 每评审评论数 | Lite/Balanced 约 1.1~1.2 条；Max 约 2 条 |
| 评审耗时 | Lite/Balanced 约 4 分钟；Max 中位 12 分钟 / P90 20 分钟 |
| 各档位线上精确率与召回率 | 缺口：正文以图表呈现，未披露具体数值 |
| 各档位具体单价 | 缺口：正文仅称约 6 倍递进，未列具体数值 |

**机会点**：给自建 Git 服务或代码平台的企业做「多模型互补评审 + 投票门槛」网关——第一步用 2~3 个不同厂商模型对同一批历史 PR 并行评审，以票数阈值 2 去重，在内部样本上对比关键 bug 检出与误报率。

来源：https://github.blog/2026-11-30-more-agents-fewer-blind-spots-inside-github-copilot-code-review

### 3. 应付账款发票异常 Agent 的生产基础设施栈：用 MCP 网关、transcript 可观测与评测门禁把假想场景推到生产 【财务·Anthropic·MCP 网关/Eval/CI-CD】

来源：Claude 官方博客（2026-12-14，作者 Alexander Bricken，一手原文）；A 类基础设施方案。原文以「制造商应付账款团队处理发票异常」为**假设示例**讲解生产就绪栈；以下六段按该示例的业务骨架整理，原文未披露的模型与阈值不补编。

**① 场景与边界**
- 干什么：调查供应商发票与采购订单或收货记录不匹配的异常，读取三方文档与合同条款，判断原因（缺收货记录、运费、重复发票）并提出解决建议。
- 输入：发票、采购订单、收货记录、供应商合同条款、历史 closed case 与人工决定。
- 输出：异常原因判定与解决方案建议、每次运行的 transcript 与评分。
- 不干什么：不直接过账、付款或修改真实业务系统；eval 期间 Agent 的更改只写入 log 由 grader 检查；不替代业务专家定义规则与评分标准。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| Purchasing MCP server | 提供采购订单与收货记录 | 订单/收货查询参数 | PO 与收货记录 |
| Invoices MCP server | 提供发票行与付款状态 | 发票查询参数 | 发票行、付款状态 |
| Supplier master MCP server | 提供供应商详情与合同条款 | 供应商标识 | 合同条款 |
| MCP gateway | 单一受治理入口，统一认证/授权/日志/路由（冻结副本 vs 生产） | tool call + 环境 credential | 路由结果 + 调用日志 |
| Agent runtime | 以相同方式规模化跑 eval 与生产，pin harness、容器化、network policy、resource limits | harness + 配置 + 测试用例 | 可复现 runs |
| Observability platform | 保存每次 run 的 transcript 与产生它的版本，供专家单页评审 | transcript、tool call/response、版本 | 可检索记录、专家 right/wrong 与原因 |
| Evaluation harness | 一键加载 test case、启动 trial、跑 grader、写结果；用于发布门禁与 shadow mode | test cases、config、grader | score、grading results |
| Agent release CI/CD | 对新 tag 版本跑回归 eval，仅放行达阈值版本 | 新版本 + 回归集 + 阈值 | promotion 或阻断 |

**③ 编排流程**
```
1. 第一周并行请求 8 项基础设施：生产只读数据、后端 API 与容量、test case schema + 专家 5 条用例、MCP gateway、agent runtime、observability、eval harness、书面安全合规要求
2. MCP gateway 统一认证与路由：eval 走冻结数据副本，生产走实时系统；credential 从 secrets vault 在 runtime 启动时获取
3. Agent 经 gateway 调 Purchasing / Invoices / Supplier master 三个 MCP server，读发票、PO、收货与合同条款
4. 判断异常原因（缺收货 / 运费 / 重复发票），提出解决方案；eval 时写操作只落 log
5. evaluation harness 一条命令跑 100 个 test cases × 5 次 trials = 500 runs，grader 评分并写 observability
6. 专家同一页查看 test case、Agent 答案、expected answer、transcript，标 right/wrong 并写理由
7. shadow mode 与人工流程并行评分；CI/CD 仅 promotion 通过阈值的版本；抽样生产失败转成新 test cases
8. 第二个 Agent 读 transcripts 找共性失败模式并转成 evals，保留 holdout set 防过拟合
```

**④ 关键配置**
```
mcp_servers = 3                  # Purchasing / Invoices / Supplier master（原文）
gateway = "单一 authenticated endpoint，eval 与 production 各自独立 credential"（原文）
credential = "secrets vault，runtime 启动时获取，不写入 Agent 代码或配置"（原文）
test_cases = 100                 # 示例规模（原文）
trials_per_case = 5
total_runs = 500                 # 100 × 5（原文）
week_one_expert_cases = 5        # 专家首周手写用例（原文）
start_from = "20~50 个来自真实失败的简单任务（引用 Demystifying evals for AI agents）"（原文）
eval_write_mode = "写操作保存到 log 而非真实系统，由 graders 检查 log"（原文）
release_threshold = "the thresholds you're comfortable with；具体数值未披露"
model / temperature / max_steps / timeout / retries = 原方案未披露
```

**⑤ 失败与兜底**
- 基础设施未就位 → 15 位 FDE 中 14 位开工时未就位（数据访问约 5 个月、生产 MCP 约 2 个月），第一周即书面请求 8 项依赖
- 后端容量不足或限流不支持并发 Agent → 估算 peak load，首次生产前在 replica 上做 bursts + retries 负载测试
- 测试答案泄漏 → 运行 Agent 时隐藏每个 closed case 的 resolution 及其后记录，防止查到答案
- 工具失败被摘要掩盖 → 靠 transcript 定位具体失败调用（原文案例：抓取数据的 tool 因 input key 需 trim 每次失败，一行代码修复）
- 每系统单独集成导致 eval→prod 切换复杂 → MCP gateway 统一路由与 credential
- 发布回归或过拟合 → CI/CD 回归门禁 + holdout set + 专家定期复查 grader + 抽样生产失败回灌 test set
- 人工介入点 → 专家写 5 条用例并评审 transcript、业务拥有 test set、data owners 管访问与保留、compliance 定存储与审批

**⑥ 验收指标**

| 指标 | 目标值 |
|---|---|
| production-ready 定义 | 经一条受治理路由访问系统 + 每次运行留 transcript + 在真实业务数据上有质量 eval 结果 |
| 发布门禁 | evaluation harness 可 gate 每次发布；CI/CD 仅 promotion 通过自定阈值的版本 |
| 首周可交付 | 专家 5 条 test cases、书面安全合规要求、eval 与 production 双路由 |
| 评测规模基线 | 100 test cases × 5 trials = 500 runs；起步 20~50 条来自真实失败的简单任务 |
| 具体及格分数 / 单任务成本 / 人工介入率 | 原方案未披露 |

**机会点**：给要把 Agent 推进生产的金融、制造或财务团队做「MCP 网关 + transcript 可观测 + 发布门禁」三件套——第一步只做 5 条专家用例与一个能一键跑出 transcript 的 eval harness，2 周内用专家单页评审把第一批失败模式转成回归用例。

来源：https://claude.com/blog/dont-let-infrastructure-slow-down-your-agent-build

### 4. 代码库路由鉴权批量审计 Agent：用工作流脚本编排大量子 Agent 逐个审计路由处理器 【研发·Claude Code Dynamic Workflows·参考架构】

来源：Claude Code 官方文档「Orchestrate subagents at scale with dynamic workflows」（B 类参考架构，官方文档不按发布时间筛）；骨架来自文档 `audit-routes` 示例（含 `meta`、`agent()`、`pipeline()` 与 JSON Schema），原文给出并发、上限、重试与重启等默认值，但业务侧超时/温度与验收指标缺席。本条**补全第④段中的 max_steps、timeout、temperature，以及第⑥段全部指标**，均标注 `# 推导` 并写明依据；第⑤段的误报复核与人工确认同为 `# 推导`。

**① 场景与边界**
- 干什么：对一个代码库中所有路由处理器批量审计「是否缺失鉴权检查」，由脚本编排大量子 Agent 并行扫描并汇总清单。
- 输入：目标目录（如 `src/routes/`）、审计规则描述、`meta` 名称与说明。
- 输出：带文件路径的缺失鉴权清单（`audits.filter(Boolean)`）。
- 不干什么：脚本本身不直接访问文件系统或 shell、不能在运行时接收用户输入、不自动修复代码；只产出审计清单。

**② 工具清单**

| 工具 | 作用 | 输入 | 输出 |
|---|---|---|---|
| 工作流脚本（`export const meta` + JS 原语） | 固化编排逻辑，可读取与重跑 | 任务描述、args | 结构化结果 |
| `agent()` | 启动单个子 Agent 并返回结构化输出 | prompt、schema、label | 符合 schema 的 JSON |
| `pipeline()` | 对列表逐项跑 `agent()`（上限 4096 项） | 文件列表、映射函数 | 结果数组 |
| `parallel()` | 并行执行多个任务（上限 4096 项） | 任务列表 | 结果数组 |
| `phase()` / `log()` | 分组阶段与记录进度 | 阶段名、日志内容 | 进度输出 |
| `schema` 校验 | 强制结构化输出，失败自动重试 | JSON Schema | 校验通过或重试 |

**③ 编排流程**
```
1. export const meta = {name:'audit-routes', description:'Audit every route handler for missing auth checks'}
2. 发现阶段：found = await agent('List every .ts file under src/routes/.', {schema:{type:'object', required:['files'], properties:{files:{type:'array', items:{type:'string'}}}}})
3. 审计阶段：audits = await pipeline(found.files, file => agent(`Audit ${file} for missing authentication checks.`, {label:file}))
4. 汇总：return audits.filter(Boolean)
5. 运行时在后台执行脚本，用户会话保持响应；脚本可读取、可重跑
```
规模指引（原文）：small <5 agents、medium <10、large <50；>25 agents 或预计 >150 万 token 时给出大工作流警告。

**④ 关键配置**
```
max_concurrent_agents = 16        # 默认；可配置范围 1~256（原文）
pipeline_parallel_items = 4096    # pipeline()/parallel() 单项上限（原文）
agent_calls_per_run = 1000        # agent() 单次运行调用上限（原文）
schema_validation_retries = 5     # 默认 5 次（原文）
stalled_agent_restart_max = 5     # 停滞自动重启最多 5 次，第 6 次失败（原文）
large_workflow_warning = ">25 agents 或预计 >150 万 tokens"（原文）
prompt_cache_ttl = "5 min"        # 默认；可设 subagentPromptCacheTtl="1h"（原文）
size_guideline = "small<5 / medium<10 / large<50"（原文）
max_steps = 1000                  # 推导：取 agent() 单次运行调用上限 1000，避免超出文档硬限制
timeout = 600 秒                  # 推导：按 16 并发与评审类长任务量级（本篇国外第 2 条 Max 中位 12 分钟）取 10 分钟保守值
temperature = 0.2                 # 推导：审计要求稳定可复现，参照本篇国内第 2 条 Kitta 评审配置 temperature=0.2
```

**⑤ 失败与兜底**
- `schema` 输出不合规 → 自动重试，默认最多 5 次（原文）
- 子 Agent 停滞 → 自动重启最多 5 次，第 6 次判失败（原文）
- 达到用量限额 → 暂停等待（原文）
- 大规模运行成本高 → >25 agents 或预计 >150 万 token 触发警告，按 small<5 / medium<10 / large<50 控规模（原文）
- 脚本无法中途问答 → 运行中无用户输入，须在派发前把审计规则与边界写进 prompt（原文限制推导为设计约束）
- 误报或漏报复核 → `# 推导`：抽检至少 20 个路由文件与人工审计结论比对，漏报路由补入规则后重跑
- 人工介入点 → `# 推导`：对标记为「缺失鉴权」的路由逐条由安全负责人确认后再提单

**⑥ 验收指标**（均为 `# 推导`）

| 指标 | 目标值 | 依据 |
|---|---|---|
| 目录文件覆盖率 | 100%（`found.files` 中每个文件均有一次 pipeline 结果） | 推导：工作流目标为全量路由审计 |
| 结构化输出成功率 | ≥95%（5 次 schema 重试后仍失败 <5%） | 推导：依文档默认重试 5 次 |
| 鉴权缺失检出召回 | ≥90%（以人工审计的 20 个路由样本为基准） | 推算值：审计类任务可接受下限 |
| 误报率 | ≤15%（人工复核驳回标记占比） | 推算值：参照本篇国内第 2 条评审方案噪声控制口径 |
| 单文件平均成本 | 原方案未涉及 | 官方文档未披露 |
| 人工介入率 | 仅对被标记缺失鉴权的路由介入 | 推导：审计清单交人工确认 |

**机会点**：给安全或研发效能团队做「按路由清单批量鉴权审计」可复用工作流脚本——第一步把 `audit-routes` 的 meta 与 schema 固定下来，先在 20 个已知路由上对照人工结论校准召回与误报，再放量到全仓。

来源：https://code.claude.com/docs/en/workflows

## 本篇机会点小结

**一、最值得动手的一条**：选**国内第 2 条 Kitta 代码评审规则优先初筛 Agent**。给有自研代码平台的中大型研发团队做，收益可直接用「人工评审时长下降 ≥15%」和「有效评论率 ≥45%」验收。第一步圈定 billing/auth/migration 三类高风险目录与 50 条历史标注 PR，照抄原文 YAML（`unit_token_limit=10000`、`fail_open=true`、`temperature=0.2`），2 周内即可按灰度评论率验证。它参数最全、边界最硬，且不需要先建整套基础设施。

**二、被验证的需求**：**国内第 1 条** HiFox 已在实际研发中运行（bug Agent 近 10 天 52 个任务、>80% 进入交付，62 场景、>99% 覆盖率、累计 25 小时）；**国内第 2 条** Kitta 给出 50–100 条标注变更下有效评论率 ≥45%、人工评审时长降 ≥15%；**国内第 4 条**在内部 2000 条政策上实测混合+重排召回@3 为 0.89、答案准确率 0.86；**国外第 1 条**给出 $0.26/PR 的评审修复账单；**国外第 2 条**以 140 万 PR 在线实验验证多模型混合在 $3/PR 处把关键 bug 检出从 61.3% 提到 66.2%；**国外第 3 条**的 15 位 FDE 中 14 位遇到基础设施未就位、数据访问约 5 个月与生产 MCP 约 2 个月，说明企业在这块确实在投入时间与人力。

**三、明显的空位**：**国内第 3 条**跨会话工单协同目前只有单案例与离线双 JVM 示例，首次解决率、平均步数、单任务成本均未披露，通用中间件仍是空位；**国外第 3 条**指出发布阈值、grader 算法、成本口径普遍缺席，「受治理入口 + 每次留痕 + 发布门禁」三件套缺可照抄的成品；**国外第 4 条**官方工作流只有通用示例，缺业务验收基线、单文件成本与误报校准方法；**国内第 4 条**虽有接管率分级区间，但接口超时秒数、重试预算与限流值未披露。

**四、本篇结论**：Agent 落地方案正从「单 Agent 跑通」转向「多角色分工 + 持久化接续 + 评测门禁」的工程化组合，代码评审已是参数与指标最成熟的第一梯队，而工单协同、财务与批量审计仍普遍缺公开的量化验收阈值与成本口径。

资料库：已上传 2026-12-27_Agent落地方案.md（ID：tvxsEXSDQK4jUYTzTMu6Cx）
GitHub：已推送 daily/2026-12-27/Agent落地方案.md
