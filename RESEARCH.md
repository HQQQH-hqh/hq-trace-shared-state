# HQ Trace　工具选型与研究依据

2026-12-28　GPT 根据 HQ 要求整理。研发从当前问题出发，同时找现有工具的改进版和能更好完成该步骤的新工具。正文只写影响取舍的依据。复测数据见实验账本，未执行的选项保留为调研。

## 怎样判断值得换

### 2027-01-01　方法批准与专家代理的作用

**HQ 提问，GPT 只读调研。** 现行批准权来自[项目约定](PROTOCOL.md)，不属于模型学习的技术前提。自动复盘可以产生和比较候选。批准回答的是某个修订可否在未来匹配的场景主动提示。它不训练模型、不认证某条结论，也不授权额外操作。此处没有改变审批、派工或运行方式。

**共享记录与本机记录分开。** [共享候选](EXPERIENCE.jsonl)现有八条，均未批准。插件另有本机复盘和提示记录，不能把八条换算成结果页有八项待办。查阅字段资料与改进取数程序另行验证。以 H31 为例，进程报告的空退出栏、未知时间和时区处理可以通过程序改进，归纳出的 exp-0007 仍是候选。G62 的合成判断只给必要条件为 48/48，另加生成技巧为 46/48，出现两次误拒，未合入。验证先查效果，批准决定使用范围。见[实验账本](EXPERIMENTS.md)。

静态核对 Review-07 learn.11 和 Review-12 learn.16 两份交付工作副本。后者 `r16/flow04-learn.js` 第 605 至 673、754 至 819 行显示，封卷后筛查和复验通过才可能出现本机候选。HQ 确认具体修订后，后续同构建新场次还要匹配工具、条件与当前状态，原始回执优先。这些提示只帮助选择方法，不能当作证据。旧版手动查询另走 `flow02-experience.js`，不能当作这条主动提示链。未检查日常运行数据。

| 相近做法 | 解决哪一步 |
| --- | --- |
| [Cursor 1.2 发布说明](https://cursor.com/changelog/1-2) | 历史版本为后台生成的记忆加入用户确认 |
| [Hermes Agent 1.1.2 技能](https://github.com/NousResearch/hermes-agent/blob/v1.1.2/apps/docs/content/en/user-guide/features/skills.md#gating-agent-skill-writes-skillswrite_approval)与[记忆](https://github.com/NousResearch/hermes-agent/blob/v1.1.2/apps/docs/content/en/user-guide/features/memory.md#controlling-memory-writes-write_approval) | 两项写入审批分别可选，默认关闭。开启后允许先审阅技能变更再写入 |
| [GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory) | 使用仓库记忆时核对引用与当前分支。该判断也会出错 |
| [阿里巴巴 skill-up 1.1.0](https://github.com/alibaba/skill-up/blob/v1.1.0/README.md) | 对同一批样例比较有无技能的表现。可借鉴对照方式，实测与授权分别记录 |

**专家能力和增派队员分开考察。** “你是某领域专家”只改变提示。[九模型、二十七项任务的角色提示研究](https://arxiv.org/abs/2508.19764v1)发现效果随模型和细节变化。原队员可以按需查字段定义、操作方法和反例。确需独立查证时，[OpenCode](https://opencode.ai/docs/agents/) 和 [Claude Code](https://code.claude.com/docs/en/sub-agents) 的子代理可用单独的上下文和指定工具。[DSH 上游参考](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.4.1-alpha.1/packages/subagent/tool-subagent/README.md)还区分子代理预设与模型选择。[Qwen4 模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)所说的混合专家是模型内部按词元选择的计算模块，与队员数量无关。

在两份交付副本中，`r16/match-control.js` 第 285 至 337 行通过 `planMaterials` 按检材派工，再由 `buildWorkerPrompt` 生成任务说明。此处未逐领域指定不同模型或专家预设。队员名称体现来源，不能证明经过独立专业训练。

[数字取证 AutoGen 框架论文](https://forensicsandsecurity.com/publications/DigitalForensicsAutoGenAI.pdf)按协调、翻译任务、执行和报告分工，未证明按四个取证领域常驻四名队员更好。[BenchAgent v2，表 2](https://arxiv.org/html/2606.05670v2)在十项通用基准上固定 GPT-4.1 和工具、评分接口，每种配置每轮 3,302 个样例，重复三轮。六种多代理流程中仅 EvoAgent 的汇总准确率高于单代理，76.65% 至 79.70%，记录的词元用量为 1.27 倍。其余五种均低于单代理。词元开销不等，不能外推为取证成绩或最佳人数。

**研究取舍。** [跨任务技能迁移研究 v2](https://arxiv.org/abs/2608.20274v2)支持优先考察可复用的小步骤。举例说，按主记录汇总金额时，先核每条主记录在连接后出现几次，再用两笔同额记录检验有无误去重。原队员可以直接查这些边界。另起会话的价值在于独立来源、不同方法或不看初稿先复核。两个队员重复同一份结果不能增加独立证据。

待恢复实操后，联网与纯本地各自比较原队员、仅加角色称呼、原队员按需取得专业资料与工具、另开具备相同资料和工具的独立队员。固定检材、模型、可用证据、权限和预算，保留原样重跑。分别核有据答对、新增错误、误拒、首条有据正确答复、封卷时间和资源。收益只出现在资料和工具环节时，保留给原队员即可。

### 2027-01-01　联网与纯本地分别研究

见[同一模型为什么会有不同表现](MODEL_RESEARCH.md)。联网先区分模型服务、接口、缓存和多轮等待。纯本地先区分权重、模板与解析、可用窗口和断网依赖。两条路线共用取证核对标准，各自完成全程。文献、社区测速和项目历史数据分别列出。本轮未作新实验。

### 2027-01-01　局部离线复核的部署选择

下文是同日较早的设想。按 HQ 新方向，短证据留作诊断，混合模式暂缓。

**先比较什么。** 现有改答复验、只读取数与有效提交保持原样。拟把单题、来源行、必要的字段说明与允许的未决状态单独交给本地推理，先观察值、来源和无依据作答，再比较首个可用结果、完整耗时、峰值内存和读盘。是否采用仍待本机同题对照。H47 是历史用量核对，G80 至 G82 是原网关上的合成题基线，都没有运行本地千问。见[实验账本](EXPERIMENTS.md)。

**模型。** [Qwen4-35B-A3B 模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)标注主干 35B，每步激活约 3B，另有约 20B n-gram 嵌入与 2B 多 token 预测部分。不能用激活量估算整包大小。[Unsloth UD-Q4_K_M 两片](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_M)合计约 35.2 GB。[社区文件头分析，4e69bb9](https://github.com/OdeenChang/qwen4-local-fit/blob/4e69bb99d4e7540a4d4fe78aa7e87b67bb91779a/data.js#L1355-L1365)列出的主干约 23.65 GB、嵌入表约 11.52 GB。后者可按需读取。数字是该量化文件的构成，实际常驻量和速度须测。首个低成本候选是 [Qwen3.5-4B 的 Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main)，约 2.74 GB，单会话、纯文本、短输入。[9B 的相同量化](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main)约 5.68 GB，可在小模型出现可复核的理解错误时作对照。参数量和量化位数都不能代替取证判断。

**推理实现。** [llama.cpp v1.3.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0)更新专家缓存、预热和自动适配。[服务参数](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)与[专家缓存](https://github.com/ggml-org/llama.cpp/blob/master/docs/moe-cache.md)支持将部分权重留在主机、缓存常用专家、按需读取大张量。先看冷启动、换新输入及缓存复用三种时延，模型和检材应分开观察读盘。[社区八 GB 案例](https://github.com/ggml-org/llama.cpp/discussions/35718)涉及另一份量化文件与设备，不引用其速度作本机成绩。[KTransformers 的 Qwen4 实现](https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/Qwen4-35B-A3B.md)示例以 KT、SGLang 与 BF16 或 FP8 专家为基础，主机内存和环境要求较高，暂缓。可用 [LM Studio 的内存预估](https://lmstudio.ai/docs/cli/load)初筛，也可用 [Ollama 的上下文配置](https://docs.ollama.com/context-length)固定比较条件，须记录真正加载的窗口。[Fiddler](https://arxiv.org/abs/2402.07033)与 [MoE-Infinity](https://arxiv.org/abs/2401.14361)支持研究计算与权重传输的取舍。[长上下文位置研究](https://aclanthology.org/2024.tacl-1.9/)提示复核时要换序，不因可读入长文本就认定能可靠利用。

**播报与续题。** [OpenCode 插件](https://opencode.ai/docs/plugins/)、[用户级规则](https://opencode.ai/docs/rules/)和[模型服务配置](https://opencode.ai/docs/providers/)分开管理。本轮静态审阅的是播报与自动续题机制。可借鉴及时显示和中断后继续，保留现有原生结果，不移植全局规则或常驻监听。只按题号和时分秒汇总会混淆场次、跨日修订及撤回状态。用户能看见的进度宜来自本次有效回执，是否继续应核对任务状态和剩余题目。外部展示工具和题面变化都不能单独证明底层模型提速。

### 2026-12-30　误拒、字段查阅与替代工具

[经验跟随研究](https://arxiv.org/abs/2505.16067)讨论错误经验累积与不适用经验，另有[子任务迁移研究](https://arxiv.org/abs/2608.20274)比较不同的归纳粒度。对照 [DSPy 的筛选实现](https://github.com/stanfordnlp/dspy/blob/main/dspy/teleprompt/bootstrap.py)，本轮选择自己复算事实、盲测后再展示候选。把整段经验放入新题可能增加无关条件，具体影响见 G64 至 G69。只用于提出可反驳的假设。

[LLMCompiler](https://proceedings.mlr.press/v235/kim24y.html) 将调用依赖与可并行步骤分开处理。G72 与 G73 表明现有 DSH 已可同轮提出数次独立查阅。新入口减少工具次数时仍可能增加模型轮次。保留原有入口说明，不加协调模型。

[Volatility 3](https://github.com/volatilityfoundation/volatility3/releases) 本轮按 2.28.2 版本的 [memmap](https://volatility3.readthedocs.io/en/v2.28.2/_modules/volatility3/plugins/windows/memmap.html) 和 [timeliner](https://volatility3.readthedocs.io/en/v2.28.2/_modules/volatility3/plugins/timeliner.html) 等六处核对映射与合并边界。[MemProcFS 5.19](https://github.com/ufrisk/MemProcFS/releases) 可作为另一实现复核对象，尚未用同源映像证实收益。手机对照 [iLEAPP](https://github.com/abrignoni/iLEAPP/releases) 与 [ALEAPP](https://github.com/abrignoni/ALEAPP/releases) v2026.5.2，先用 [Android 官方媒体列](https://developer.android.com/reference/android/provider/MediaStore.MediaColumns)和[通话列](https://developer.android.com/reference/android/provider/CallLog.Calls)明确同名字段单位。应用或导出器自己的列还要回查其实现。

[Plaso 20261229](https://github.com/log2timeline/plaso/releases) 标记为预发布，暂不替换现有时间线工具。[SOLVE-IT](https://github.com/SOLVE-IT-DF/solve-it) 的技术和错误来源分类可供建立反例时参考，未整体导入知识库。另查 [SQLite 3.55.0](https://www.sqlite.org/releaselog/3_55_0.html) 和 [DuckDB 2.0.1](https://github.com/duckdb/duckdb/releases)。H40 先针对本机 SQLite 3.49.1、3.53.4，依据[连接规则](https://www.sqlite.org/lang_select.html)、[聚合](https://www.sqlite.org/lang_aggfunc.html)和[空值语义](https://www.sqlite.org/lang_expr.html)查错。更换执行引擎不能自动消除关联口径错误，两种新版本均未部署。

### 2026-12-30　原生会话历史复核

本机 Python 3.12 已有 python-zstandard 0.25.0。参照[增量解压接口](https://python-zstandard.readthedocs.io/en/latest/decompressor.html)和 [Python 3.14 起的标准库接口](https://docs.python.org/3/library/compression.zstd.html)。合成截断样本中原有流式读取可只返回完好的前半段。H29 改为逐帧检查 eof 并处理 unused_data，不新增插件依赖。当前实测环境为 Python 3.12，未声称标准库路径已实测。

### 2026-12-30　学习提示能否换一种交接格式

参照[提示格式敏感性研究](https://arxiv.org/abs/2310.11324)，G53 预先固定交接表和逐条描述两种载体，提示之间逐条配对。核对 [Promptfoo 0.128.0 发布](https://github.com/promptfoo/promptfoo/releases/tag/0.128.0)、[断言说明](https://github.com/promptfoo/promptfoo/blob/main/site/docs/configuration/expected-outputs/index.md)及 [Inspect 的评分接口](https://inspect.aisi.org.uk/scorers.html)。二者可按程序实现确定性核对，本轮已有冻结样本、原生调用与独立判分入口，沿用 Python 标准库核对条件和缺失项，保留错误类别，不引入额外评测服务或模型裁判。未测第三方工具耗时。

### 2026-12-29　DSH 首次返回与完整回查

上游快照 `c66d095` 的[默认组合](https://github.com/deepseek-ai/deepseek-harness/blob/c66d0951286d8351e85186dc50d660ae2703ba4c/packages/bundle/base/cordis.patch.yml#L460)配置 12,500 个估计 token。[文本估算](https://github.com/deepseek-ai/deepseek-harness/blob/c66d0951286d8351e85186dc50d660ae2703ba4c/packages/llm/token-meter/src/estimate.ts#L13-L53)对单块用长度除以四上取整再加四。[溢出处理](https://github.com/deepseek-ai/deepseek-harness/blob/c66d0951286d8351e85186dc50d660ae2703ba4c/packages/spill/spill-policy/src/index.ts#L95-L119)在结果超过预算时保留首尾并提供本地路径。因而本机单文本上限为 49,984 个 UTF-16 单元，H17 已独立核对。只适用于当前输出类型和默认宿主条件。

对照 [dsh-tool-output-budget](https://github.com/argszero/dsh-tool-output-budget) 的即时缩减与[观察屏蔽和摘要对照](https://arxiv.org/abs/2508.21433)。保留首尾适合一般日志，取证回执要能解析出原始行、来源与覆盖范围。现有工作台已保存原文，优先精确装页和整行预览，不新增宿主插件或摘要模型。软件工程任务的结果不能用于推算竞赛速度。

### 2026-12-29　长返回的边界

核对 DSH 官方 [历史压缩说明](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/compaction/compaction-basic/README.md)和[工具返回修剪说明](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/compaction/compaction-tool-result-pruner/README.md)。历史压缩、超长请求恢复和本轮工具刚返回时的长度要分开核对。官方默认的溢出恢复阈值不能直接用作本机请求发送前的限制。H12 直接用本机隔离进程和模拟传输核对首次进入请求的字节。

### 2026-12-29　只在取得表名后提示范围

核对 [SQLite PRAGMA 说明](https://www.sqlite.org/pragma.html#pragma_table_list)和 [SQLite 官方源码镜像 pragma.c](https://github.com/sqlite/sqlite/blob/master/src/pragma.c)。在公开模式做小范围隔离实验。按已经返回的名称对 main 使用带参数的 table_list，确认是普通表后再用 table_info。直接的 PRAGMA 可避免同名用户表干扰表值函数。只保留筛选过的普通列名，默认值、建表语句和数据不进入提示。列名不完整，不作不存在的证明，未通过对照前不改日常。

### 2026-12-29　Review-08 等待时间与替代工具

补核 [SQLite 的表值 PRAGMA](https://www.sqlite.org/pragma.html#pragma_table_list) 与 [sqlite_schema 的字段定义](https://www.sqlite.org/schematab.html)。SQLite 3.37.0 起 table_list 能区分普通表、视图、虚表和影子表。在公开模式试验只传普通表和经过筛选的列名，不外发建表语句、样例值和默认值。table_info 不显示隐藏列和生成列。结果一律按局部结构解释，未列出不表示不存在，不能作为取数回执。旧引擎不可用时回到既有结构查询。

[ICML 2024 LLMCompiler](https://proceedings.mlr.press/v235/kim24y.html)说明独立工具请求可以按依赖关系安排并行。对 HQ，两个调用可能已经同轮发出。按首段、收齐参数、工具回执、末轮分别量，不把并发区间相加。保留原生队员与同检材负责人，未另引入调度框架。

核对 [Hayabusa 4.6.1](https://github.com/Yamato-Security/hayabusa/releases/tag/v4.6.1)、[Volatility 3 2.28.2](https://github.com/volatilityfoundation/volatility3/releases/tag/v2.28.2)、[ALEAPP](https://github.com/abrignoni/ALEAPP/releases/tag/v2026.5.1)、[iLEAPP](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.1)、[Plaso](https://github.com/log2timeline/plaso/releases/tag/20261027)、[dissect.target 3.25.1](https://github.com/fox-it/dissect.target/releases/tag/3.25.1) 与 [Velociraptor](https://github.com/Velocidex/velociraptor/releases/tag/v0.77.6) 的发布页。仅为工具跟踪，未执行新引擎、未接管现场设备。当前测到的主要差异在模型提交阶段，替换磁盘或内存解析器须另做同一输入的证据对照。

轻量库另外看 [APSW 3.55.0.0](https://github.com/rogerbinns/apsw/releases/tag/3.55.0.0) 和 [DC3 SQLite Dissect](https://github.com/dod-cyber-crime-center/sqlite-dissect)。后者可追查 WAL 历史，单条已提交值查询与历史恢复分开处理。按 [SQLite 只读 WAL](https://www.sqlite.org/wal.html#read_only_databases) 和 [immutable 条件](https://www.sqlite.org/uri.html#uriimmutable)解释主库与伴随文件，冻结副本才允许针对性做 immutable 反例。未经核对不得把读取主库等同于当前提交视图。与本机只读命令行对照后，保留临时副本和短时复用连接的既有方案。

### 2026-12-29　Review-08 研究问题

逐一核对 HQ 所提供综述中五篇预印本的标题和摘要。[Obs2Act](https://arxiv.org/abs/2612.40783)启发我们分开记录工具能力不足和决策失误。[对话反馈与专长](https://arxiv.org/abs/2612.41207)用于区分局部意见、程序与适用边界。[Skill-CoE](https://arxiv.org/abs/2612.36903)提示保留旧版本并做独立对照。[驾驶验证](https://arxiv.org/abs/2612.41273)仅借鉴有限预算下优先选择高信息量检查。[RIO](https://arxiv.org/abs/2612.39831)促使我们复核字段、实体、引用和实际来源之间的对应关系。以上均非 HQ 的取证成效证明。

参考 [API 时延优化](https://developers.openai.com/api/docs/guides/latency-optimization/)区分首个响应与整个请求。减少重复输出要同时检查主张、证据、误交和重试。另查 [DSPy 3.5.1](https://github.com/stanfordnlp/dspy/releases/tag/3.5.1)、[Prompt flow 1.17.1](https://github.com/microsoft/promptflow/releases/tag/promptflow_1.17.1) 的实验框架。先用现有隔离模型、真实回执和只读复算器做同预算比较，不为测时添加常驻依赖。

### 2026-12-29　Review-07 四类常用题与替代工具

按已交付的材料决定入口。以下为本轮核对的版本与文档，只有服务器备选解析器做了单独运行对照。没有替换日常组件。

| 范围 | 一手资料与可选工具 | 这一轮的取舍 |
| --- | --- | --- |
| 计算机 | [Windows 事件结构](https://learn.microsoft.com/en-us/windows/win32/wes/eventschema-systempropertiestype-complextype)分别定义 EventID 与 EventRecordID。[Chainsaw 2.18.1](https://github.com/WithSecureOpenSource/chainsaw/releases/tag/v2.18.1)和 [evtx 0.18.0](https://github.com/omerbenamram/evtx/releases/tag/v0.18.0)列作原始事件日志的对照工具。 | 区分事件类型与记录定位，保留通道、主机和提供程序。先测已知结构的合成事件 XML 与表。没有实测损坏 EVTX 的恢复能力。 |
| 内存 | [Volatility 3 发布页 2.28.2](https://github.com/volatilityfoundation/volatility3/releases/tag/v2.28.2)，[Windows pslist 源码](https://volatility3.readthedocs.io/en/latest/_modules/volatility3/plugins/windows/pslist.html)列出 PID、PPID、创建和退出时间。[Linux 入口](https://volatility3.readthedocs.io/en/latest/volatility3.plugins.linux.pslist.html)独立。另有 [MemProcFS 5.19](https://github.com/ufrisk/MemProcFS/releases/tag/v5.19)。 | 文档页显示 2.29.0，和发布标签分开。先按系统与原始表头核对进程身份，用导出表时不调原始内存分析。未测大型镜像、分页文件或符号下载。 |
| 手机 | [Android CallLog.Calls](https://developer.android.com/reference/android/provider/CallLog.Calls)中 DATE 和 LAST_MODIFIED 是毫秒，DURATION 为秒。另查 [ALEAPP 2026.5.1](https://github.com/abrignoni/ALEAPP/releases/tag/v2026.5.1)、[iLEAPP 2026.5.1](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.1)。 | 已知库按原列查，完整备份另核平台、清单和应用版本。没有把 Android 时标套用到 iOS，也没有引入全套备份解析依赖。 |
| 服务器 | [Apache 官方格式](https://httpd.apache.org/docs/2.4/mod/mod_log_config.html)说明内部重定向时 `%s` 是原始状态，`%>s` 是最终状态。[NGINX](https://nginx.org/en/docs/http/ngx_http_log_module.html)按实际日志模板解释。[GoAccess 1.13.1](https://goaccess.io/download)可另作整体统计。 | 用 [apachelogs 0.6.1](https://pypi.org/project/apachelogs/0.6.1/) 与 [指令定义](https://apachelogs.readthedocs.io/en/stable/directives.html)独立对照。三行合成日志按两套指令解析，字段逐行一致。`%s` 返回 status，显式 `%<s` 返回 original_status，`%>s` 返回 final_status。区分 `%b` 的短横和 `%B` 的零。没有格式依据时，不把普通 status 默认判成最终状态。 |

跨平台选项查了 [dissect.target 3.25.1](https://github.com/fox-it/dissect.target/releases/tag/3.25.1) 和 [IPED 4.3.1](https://github.com/sepinf-inc/IPED/releases/tag/4.3.1)。在原始文件系统或跨库材料足以复测前，先保留为解析、复核备选。仅凭版本和功能目录无法判断处理更快或覆盖更好。

文件摘要的十六进制字符长度按[微软算法标识](https://learn.microsoft.com/en-us/windows/win32/seccng/cng-algorithm-identifiers)、[MD5 输出说明](https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.md5)与 [Python hexdigest 规则](https://docs.python.org/3/library/hashlib.html)核对。这里只检查已有结果的书写长度与格式。来源对象和原始值另核。

[DFIR-Metric](https://arxiv.org/abs/2505.19973)提示分开评估任务理解与取证表现。[数字取证证据可靠性案例](https://arxiv.org/abs/2602.20202)和 [FActScore](https://arxiv.org/abs/2305.14251)促使我们把字段、对象、证据和正式答栏拆开核实。[有限预算下的截断推理](https://arxiv.org/abs/2610.25768)仅供实验设计参考。截断、完整返回与误判分列，本机模型的实际数据见[实验账本](EXPERIMENTS.md)。

### 2026-12-28　Review-05 的具体选择

- **证据归属**　[AttriMem v3](https://arxiv.org/abs/2607.21106v3) 研究记忆构建中的过程归因，[DeFA](https://arxiv.org/abs/2610.01256) 按步骤依赖定位失败。HQ 采用可直接核验的来源与提交关系，保留不确定的共享引用。参考 [OpenTelemetry 的关联定义](https://opentelemetry.io/docs/specs/otel/trace/api/#specifying-links)，区分有联系和有唯一归属。论文中的增益不外推至本插件。
- **后台复盘**　参考 [LangMem 后台处理示例](https://github.com/langchain-ai/langmem/blob/main/docs/docs/background_quickstart.md) 的分工。封卷后复核按版本留存，同场限制模型试验次数。复测没有显示引入额外检索服务的收益，继续使用原生 DSH。
- **事件查看**　对照 [Timesketch 20261014](https://github.com/google/timesketch/releases/tag/20261014) 和 [DuckDB v2.0.1](https://github.com/duckdb/duckdb/releases/tag/v2.0.1) 的[分行 JSON 读取能力](https://duckdb.org/docs/stable/data/json/loading_json)。大量离线跨场聚合可另测 DuckDB，独立时间线分析可另测 Timesketch。本轮测的是单场连续访问，现有运行时已能按需读取。未与上述工具实测排名，均未接入。
- **流量**　按 [TShark 参数](https://www.wireshark.org/docs/man-pages/tshark.html) 和 [frame 字段定义](https://www.wireshark.org/docs/dfref/f/frame.html) 区分分隔符、输出表头、原始帧长和实抓长度。下方 T01 选型继续有效，修订已在 learn.9 验证。未将新版本公告当作兼容证明。

### 每轮对照办法

- 从原始实现、发布说明、论文与勘误入手，也查同类新项目、跨平台实现和取证测试资料。记下查询日、版本或提交。比较现用版、同工具新版、其他工具和改用原生参数的成本。允许保留现状、只作补充或淘汰候选。
- 先核对来源、时间精度、对象归属、漏项和误报。按任务列出必须保留的字段，值缺失与真实空值分开。直接读取、从已有索引查询、依赖另一款工具二次包装的成本分开。参考 [NIST CFTT](https://www.nist.gov/itl/csd/secure-systems-and-applications/computer-forensics-tool-testing-program-cftt) 的按功能设计测试思路，本项目自行复核。
- 在同一获准样本及同等预算下，先独立核对回执与结果，再比较首个可靠答案、整段时间、读盘、峰值内存、部署大小、离线性、授权和维护。同步核对原生接入、版本识别及回退条件。只在有效范围内采用。调研不改日常版、安装依赖或经验状态。

## 本轮选型　流量读取 T01

基线取自 learn.8 第 51 项归档。上游在 [12 月 16 日公告](https://www.wireshark.org/news/20261216.html)列出 [Wireshark 4.6.11](https://www.wireshark.org/docs/relnotes/wireshark-4.6.11.html) 和 [5.0.1](https://www.wireshark.org/docs/relnotes/wireshark-5.0.1)。两者包含安全修订，应优先评估。只查了这两版的上游资料，未安装或实测。实际短测为登记的 4.6.9 与另一个已有的 4.6.10 程序。独立测试传入路径，不能由此认定插件已接纳其他摘要。

| 接口 | 公开小样本 | 8,192 帧合成样本 | 合成样本进程峰值 | 能否支持完整基础字段 |
|---|---:|---:|---:|---|
| TShark 4.6.9 | 185.83 ms | 238.26 ms | 119.28 MiB | 本组均核实 |
| TShark 4.6.10 | 171.11 ms | 205.13 ms | 99.12 MiB | 本组均核实，运行范围与上版重叠 |
| [FPCAP Python 0.2.0](https://pypi.org/project/fpcap/0.2.0/) | 67.09 ms | 71.06 ms | 14.79 MiB | 可保留原长和捕获长。[公开接口](https://github.com/fpcap/fpcap-python)按微秒返回，5 个带纳秒尾数的时刻均有差异 |
| [OctetRail 1.0.0](https://pypi.org/project/octetrail/1.0.0/) | 155.23 ms | 166.53 ms | 21.95 MiB | 使用精确时间选项时本组时间一致。所测 Python 迭代接口只给时间和捕获内容，不能直接核对原长和双接口归属 |

计时只比较输出帧序号和捕获长度，每格 4 次交替启动取中位，含进程启动、读取和标准输出。Python 用迭代序号。峰值为约每 2 毫秒采样的子进程工作集峰值中位。完整核验另用公开 DHCP 样本和四份同源合成抓包，含截短帧、纳秒及两种时钟分辨率的接口。基础字段含帧序号、原始精度时间、线上原长、捕获长度和适用时的接口编号。没有比较协议解析、真实长读或整场用时。

**取舍**　保留 TShark 核对原帧、时间与协议。仅为反复需要帧序号和长度的情形保留 FPCAP 备选。先看真实耗时占比，若还需再读全包取证，应将第二遍读取一起计时。OctetRail 目前仅作交叉参照。两款候选都未加入插件。下一次考虑工具更新时分别测试 4.6.11 与 5.x 的命令、字段及二进制身份，保留旧回执所用版本。

**同时发现的插件问题**　[capinfos 手册](https://www.wireshark.org/docs/man-pages/capinfos.html)中 `-t` 只给类型，包数、文件大小和封装分别用 `-c -s -E`。[TShark 手册](https://www.wireshark.org/docs/man-pages/tshark.html)和 [4.6.11 源码](https://github.com/wireshark/wireshark/blob/v4.6.11/epan/print.c#L1997-L2013)的制表符写法为 `/t`，默认即制表符。旧帮助的字面反斜线写法会使表头误作数据。公开模式还会裁去首行开头空列。两个实测版本均复现。旧版临时用默认分隔符，首列选择 `frame.number`，核对首帧和原始输出。先前 G04 回归测试首列即帧号，未覆盖空首列。修订仅在独立副本验证。

## 同步跟进的方向

### 2026-12-30　Review-11 取证知识、证据和等待

- [DFRWS 的 SOLVE-IT 论文](https://dfrws.org/presentation/solve-it-a-proposed-digital-forensic-knowledge-base-inspired-by-mitre-attck/)及[知识库](https://github.com/SOLVE-IT-DF/solve-it)把技术适用范围、错误与缓解措施关联起来。[ForensicArtifacts](https://github.com/ForensicArtifacts/artifacts) 更适合作为可读的采集定义。前者启发为每条定义补上不能推出的事实，后者启发维护可检索的固定字段。没有导入第三方脚本、采集器或整库。后续独立数据可对照 [NIST CFReDS](https://www.nist.gov/programs-projects/computer-forensic-reference-data-sets)，本轮未下载检材。
- [字段库第一版](KNOWLEDGE.json)按计算机、内存、手机、服务器、网络流量和通用定义分类。每条有稳定编号、字段、定义、判断边界和来源。源文本只按公开文档独立归纳。资料版 2026-12-30.1。变更时先核对上游版本和相反例子，再做同条件复测。原始表示仍随证据保留，查阅记录不授予引用资格。含策略的跨场经验另走审批。
- [Microsoft FILETIME](https://learn.microsoft.com/en-us/windows/win32/api/minwinbase/ns-minwinbase-filetime)、[Chromium base::Time](https://chromium.googlesource.com/chromium/src/%2B/HEAD/base/time/time.h)、[Foundation Date](https://github.com/swiftlang/swift-foundation/blob/main/Sources/FoundationEssentials/Date.swift)、[RFC 8259 第 6 节](https://www.rfc-editor.org/rfc/rfc8259.html#section-6)与 [SQLite 数值](https://www.sqlite.org/floatingpoint.html)用于复核单位及精度。原有 Python 已将过长的整数输出为十进制文本，问题在后续换算。保留只读适配器。H30 用整数换算到秒，H31 在报告内对带时区的创建和退出时间保留到纳秒的输入精度。
- GitHub 发布页所见 [Volatility 3 2.28.2](https://github.com/volatilityfoundation/volatility3/releases/tag/v2.28.2) 与 [MemProcFS 5.19](https://github.com/ufrisk/MemProcFS/releases/tag/v5.19) 继续按原授权范围独立核对。使用前者对应版本的源码文档，避免把 latest 文档的 2.29.0 当成本机结果。[Hayabusa 4.7.0](https://github.com/Yamato-Security/hayabusa/releases/tag/v4.7.0) 和 [Chainsaw 2.18.3](https://github.com/WithSecureOpenSource/chainsaw/releases/tag/v2.18.3) 适合后续对照事件记录号、提供者、通道与时间。现有合成表无法验证原生 EVTX 解析准确率，不据此换引擎。
- [ALEAPP](https://github.com/abrignoni/ALEAPP/releases/tag/v2026.5.1) 和 [iLEAPP](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.1) 发布页均为 2026.5.1，适用于按应用对照。时间单位先按 [Android MediaStore](https://developer.android.com/reference/android/provider/MediaStore.MediaColumns) 和对应平台原始定义核查。服务器侧 [Plaso 20261027](https://github.com/log2timeline/plaso/releases/tag/20261027)、[Dissect Target 3.25.1](https://github.com/fox-it/dissect.target/releases/tag/3.25.1) 分别保留为时间线和多源读取候选。这些版本均为选型调研，未安装或实测整套工具。
- [MERIT](https://arxiv.org/abs/2609.05441) 对过时事实的对照与 [Skill Following](https://arxiv.org/abs/2609.00549) 的成对评估，支持分开记录可检索、实际调用与答案改善。[LLM-Tool Compiler](https://arxiv.org/abs/2405.17438) 提供减少中间交互的思路。现有 G54 对照未支持一律要求同轮调用，优先试验确定性换算能否随原始取数完成。另参照 [DSH Windows 讨论](https://github.com/deepseek-ai/deepseek-harness/discussions/5217)与 [PowerShell 自动变量](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.6)，工具响应和子命令退出状态分开记。讨论本身不能确定本机版本行为。

| 问题 | 直接依据与下一步 |
|---|---|
| P1 按检材分工 | [多代理协作研究 v3](https://arxiv.org/abs/2512.08296v3)区分可拆分任务与串行依赖。[Dask 2026.11.0](https://github.com/dask/distributed/blob/2026.11.0/distributed/stealing.py#L283-L392)在迁移前估算通信负担并等原执行者确认。[DSH 团队接口](https://github.com/deepseek-ai/deepseek-harness/blob/a27af8b2726eccfcbdbffc1c79b5100248bb81bc/docs/subsystems/agent-team.md)区分队员状态与任务完成。保留同一来源负责人，只对尚未开工的独立来源比较排队、接续与重读成本。论文不能确定本机最佳人数。 |
| P0 双表 | [Zhong 等的论文](https://aclanthology.org/2020.emnlp-main.29/)和[评测实现](https://github.com/taoyds/test-suite-sql-eval/blob/master/exec_eval.py#L67-L104)支持在不同数据上复算。原实现允许尝试交换列，HQ 题意要求指定顺序时仍严格查列序、列数及引用。 |
| Learn | [EffectMem](https://aclanthology.org/2026.findings-emnlp.859/)将适用条件与实际执行效果分开检查。后续复核看工具版本与字段是否匹配，条件不满足时能否避免误引。缺失字段、精度丢失和范围不明都应列反例。论文场景不同，未赋予方法批准状态。 |
| 其他取证工具 | [Volatility 3 2.28.2](https://github.com/volatilityfoundation/volatility3/releases/tag/v2.28.2)与登记版本一致。[MemProcFS 5.19](https://github.com/ufrisk/MemProcFS/releases/tag/v5.19)按具体构建另核。Windows 事件核查可对照 [Hayabusa 4.6.1](https://github.com/Yamato-Security/hayabusa/releases/tag/v4.6.1) 和 [Chainsaw 2.18.1](https://github.com/WithSecureOpenSource/chainsaw/releases/tag/v2.18.1)，先比能否回查原事件和漏报。历史页与 WAL 另看 [SQLite Dissect](https://github.com/dod-cyber-crime-center/sqlite-dissect) 与 [SQLeuth](https://github.com/ForensicatorFiles/SQLeuth)，历史痕迹和当前记录分开验证。这些备选均未实测。 |
