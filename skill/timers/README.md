# 情报日报定时器 Skill 集

由 29 个定时任务 + 1 个待创建任务逐个派生的 Skill。每个目录的 SKILL.md 与对应定时器 prompt 逐字一致（2026-12-01 更新，含【搜索与数据获取】章节：工具分工、专属来源、检索式、读取方法、抽取字段），**token 已脱敏**为占位符，使用前请在存档脚本中替换为你的 GitHub classic token。体系级管理（新增专题、批量对齐、排查缺件）见 `skill/daily-intel-timers/`。

| Skill 目录 | 定时器 ID | 时间 | 任务 | 说明 |
|---|---|---|---|---|
| `domestic-news` | 12797241 | 06:00 | 每日国内新闻汇总 | 国内时政经济要闻日报 |
| `ai-news` | 12798183 | 06:15 | 每日AI新闻汇总 | 全球 AI 动态日报 |
| `ai-startup-profiles` | 12799919 | 06:30 | 每日AI创业档案 | 创业公司档案与融资日报 |
| `tech-frontier` | 12800851 | 06:45 | 每日科技与AI前沿汇总 | 论文、模型、硬件前沿日报 |
| `solo-founder-watch` | 12800341 | 07:00 | 每日个人创业观察 | 一人公司/小团队打法观察日报 |
| `agent-adoption-playbook` | 12802823 | 07:15 | 每日Agent落地方案 | 全行业通用 Agent 工程化方案骨架日报 |
| `ai-enterprise-cases` | 12798493 | 07:30 | 每日AI应用落地案例 | 企业级 AI 应用案例日报 |
| `ai-hardware-cases` | 12802319 | 07:45 | 每日AI硬件落地应用 | 硬件产品落地案例日报 |
| `bigco-ai-adoption` | 12801285 | 08:00 | 每日大企业AI落地 | 大企业 AI 投入与商务动态日报 |
| `ai-hardware-roundup` | 12801679 | 08:15 | 每日AI硬件汇总 | 硬件赛道全景汇总日报 |
| `fde-cases` | 13369341 | 08:30 | 每日FDE落地案例 | FDE 驻场交付案例日报 |
| `ai-marketing-cases` | 15144621 | 08:45 | 每日AI营销案例 | 营销侧 AI 案例日报 |
| `ai-ecommerce-cases` | 15144749 | 09:00 | 每日AI电商案例 | 电商侧 AI 案例日报 |
| `ai-ecommerce-enterprise` | 15217119 | 09:15 | 每日AI电商企业落地 | 电商 × 中大型企业日报 |
| `ai-ecommerce-smb` | 15217447 | 09:30 | 每日AI电商小企业落地 | 电商 × 小微企业日报 |
| `ai-marketing-enterprise` | 15217673 | 09:45 | 每日AI营销企业落地 | 营销 × 中大型企业日报 |
| `ai-marketing-smb` | 15217733 | 10:00 | 每日AI营销小企业落地 | 营销 × 小微企业日报 |
| `ai-industrial` | 15672451 | 10:15 | 每日AI工业化场景 | 制造业产线 AI 落地日报 |
| `one-person-company` | 15802215 | 10:30 | 每日一人公司OPC落地 | 一人公司业务链日报 |
| `ai-product-selection` | 15868693 | 10:45 | 每日AI电商选品 | 选品方法与需求发现日报 |
| `fde-smb` | 15868855 | 11:00 | 每日FDE中小企业落地 | 中小企业驻场交付日报 |
| `fde-factory` | 15871167 | 11:15 | 每日FDE工厂落地 | 工厂车间驻场交付日报 |
| `ecommerce-agent-plans` | 16171769 | 11:30 | 每日电商Agent落地方案 | 电商环节 Agent 方案日报 |
| `cross-border-agent-plans` | 16173121 | 11:45 | 每日跨境电商Agent落地 | 跨境环节 Agent 方案日报 |
| `factory-agent-plans` | 16173755 | 12:00 | 每日工厂Agent落地 | 工厂环节 Agent 方案日报 |
| `bigtech-agent-plans` | 16173995 | 12:15 | 每日大厂Agent落地 | 大厂内部 Agent 实践日报 |
| `us-export-intel` | 16535419 | 12:30 | 每日美国出口情报 | 出口美国规则情报日报 |
| `us-export-success-cases` | 16590325 | 12:45 | 每日美国出口成功案例 | 美国市场成功案例日报 |
| `eu-export-success-cases` | 16631795 | 13:00 | 每日欧洲出口成功案例 | 欧洲市场成功案例日报 |

| `ai-small-ecommerce-case` | 待创建 | 13:15 | AI小电商成功案例（新增） | 小微电商用 AI 跑通的成功案例日报 |

使用方式：把对应目录放进你的 skills 目录，说「跑一下 xx日报」即可手动生成同款报告；接入定时调度则按 SKILL.md 原文执行（含隔天校验）。
