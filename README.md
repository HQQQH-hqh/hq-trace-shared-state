# HQ Trace 取证工作链

**目标**　在普通电脑和移动硬盘上，让 DSH 后台队员自动协作，尽快给出正确、有来源、可复核的答案。主对话保持可用，HQ 只需在原生结果页看进度。正确率优先，其次是速度，成本设上限。

**接手顺序**　先读 [当前状态](STATE.md) 和 [协作规矩](PROTOCOL.md)，再读 [总计划与阶段进度](PLAN.md)。本机共享仓库可从 `D:\Desktop\hq-trace-shared-state` 进入。

**2026-12-30 交接**　HQ 最近确认日常运行 learn.11，候选 [Review-12 learn.16](PLUGIN.md) 已交付。可查[字段库](KNOWLEDGE.json)、[正反例](KNOWLEDGE_CHECKS.json)和[更新办法](LEARNING.md)。八条经验均为候选，只有 HQ 能批准。

## 要找师兄的插件或做功能矩阵

直接读 [已整理的 40 项功能对照](FEATURE_MATRIX.md)，再对照本机原件。A 至 D 是原版能力，E 是 HQ 改进与补充需求。无需重新搜盘或请 HQ 转发资料。

| 材料 | HQ 电脑上的位置 |
| --- | --- |
| 本机路径总表 | `D:\Desktop\hq-trace-shared-state\LOCAL_PATHS.md` |
| 师兄插件分析报告 | `D:\Desktop\ds日常工作目录\师兄自动化内核-静态分析.md` |
| 师兄原版安装目录 | `D:\dsh\profiles\desktop\node_modules\@local\dsh-forensic-mode` |
| DSH 功能矩阵原表 | `D:\Desktop\HQ-FLOW04-R01\delivery\0.4.0-flow04-r01\docs\功能对照-FLOW04-R01.csv` |

若当前副本缺文档，先检查 `git status -sb` 和 `git fetch origin main`。有未推送提交时可直接用 `git show origin/main:PLAN.md` 或 `git show origin/main:FEATURE_MATRIX.md` 查看远端内容，保留本地改动。不要用旧副本覆盖远端。

## 文件

| 文件 | 用途 |
|---|---|
| [STATE.md](STATE.md) | 当前状态、工作版本、阻碍和待决事项。 |
| [PLAN.md](PLAN.md) | 研发目的、历程、后续顺序、角色分工、完成条件与评估口径。 |
| [TASKS.md](TASKS.md) | 已完成工作、当前交接、待 HQ 决定事项和实验顺序。 |
| [FEATURE_MATRIX.md](FEATURE_MATRIX.md) | 原版与 HQ 对照，含本机分析报告位置、实测范围和待补差异。 |
| [PLUGIN.md](PLUGIN.md) | 插件用途、近期改动、模块和工具、验收边界、下一步。仓库只收文字交接，运行包在本机。 |
| [LOCAL_PATHS.md](LOCAL_PATHS.md) | Windows 本机路径索引。查师兄原版、HQ 日常版、FLOW04 工作副本、交付源码和工具位置。 |
| `EXPERIENCE.jsonl` | 经验库，一行一条 JSON，带状态字段。 |
| `KNOWLEDGE.json` 和 `KNOWLEDGE_CHECKS.json` | 公开字段定义与独立存放的合成辨析。用 `python knowledge_check.py` 离线检查结构。 |
| `EXPERIMENTS.md` | 实验账本：改了什么变量、用什么样本、指标、结论去留。 |
| `PROTOCOL.md` | 四方协作规矩：谁能写什么、候选如何转正、什么绝不入仓。 |

## 核心规矩（摘要，详见 PROTOCOL.md）

- 跨场只带方法。工程和工具位置可查本机路径索引，证据正文、题号、原答案、具体检材路径及个人标识不入仓。
- 经验默认候选（candidate），只有 HQ 批准（approved）后才可被比赛召回；停用（disabled）后不再召回。
- 一次只改一个变量，用按来源隔开的新样本验证；没有可信评分依据就如实写「未测」。
- 目标函数：正确率优先，速度其次，成本设上限。
