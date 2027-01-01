# HQ Trace 本机路径索引

2026-12-25 在 HQ 的 Windows 主机上核对。先读 [状态](STATE.md) 和 [协作规矩](PROTOCOL.md)，功能分工见 [插件交接](PLUGIN.md)。有本机权限的 Agent 可从下表定位。云端 Agent 可用模块名和版本沟通，不能由此断定自己能读到本机文件。

## 常用位置

**2027-01-01 单独选型资料**

- `outputs\HQ-Trace-FLOW04\HQ-Trace-本地模型对照.html` 为本机离线参考，包含硬件与历史聚合。不作通用分发。36,787 字节，SHA-256 `623d003869c8be0ac8e2b4b9d786aa6aa7f157d9ecae45eeef91d3343b0e8898`。
- `work\FLOW04-local-01` 留存 H47、H48、G80 至 G82 的复核。只有对照页中的复制题面可供无关模型试测，避免转发整页、日志或本机记录。原包和版本清单无变动。

2026-12-26 起由 GPT 开发并调用 DSH，直接使用下列位置。工作区根为 `%USERPROFILE%\Documents\Codex\2026-12-19\new-chat-2`。

**2026-12-30 Review-12 交付 learn.16，第 59 项，未代装**

- 交付后补充 `outputs\HQ-Trace-FLOW04\误拒复核与追测.html`，22,601 字节，SHA-256 `d625cd1ef7bcbb7e8f81e8f067fe3e0ca2c022a04de5a771ddd27e8f935c707a`。含 G62、G64 的差异与 G78、G79 补测。离线打开即可，不在第 59 项压缩包内。

- 本轮工作副本 `work\FLOW04-review-12\package`。原包在 `outputs\HQ-Trace-FLOW04\Review-12`，文件 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.16.tgz`，1,165,357 字节，124 个文件，SHA-256 `0f7d6c3a268c13b8a39f6d299d7e00e0378da068a1fff6bc3ec271b708cf3ac1`。
- 完整包 `outputs\HQ-Trace-FLOW04\HQ-Trace-Review-12-learn.16.zip`，44 个文件，1,326,903 字节，SHA-256 `1d1b42b1add92fae776d4811483024382c4c16395e5564f0b2ec7467882f98d6`。解压后运行 `python 离线复算.py`，可加 `--node`。只读本机交付件，不向模型重发。
- `取证速查与时间差.html` 可按字段或来源查定义、正反例和同名字段差异。资料版 2026-12-30.3 与共享 JSON 一致。复算文件含完整预注册和封存摘要。G70 原始试验资料及封存副本在 `work\FLOW04-review-12\model\G70\original`，保留网址修正前的版本便于复算。

**2026-12-30 Review-11 交付 learn.15，第 58 项，未代装**

- 工作副本 `work\FLOW04-review-11\package`，归档 `outputs\HQ-Trace-FLOW04\Review-11`。原包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.15.tgz`，1,155,684 字节，124 文件。摘要见[状态](STATE.md)。
- `取证速查与时间差.html` 可断网使用，`取证字段库.json` 与当时的 41 条共享定义相同。原 `取证速查.html` 继续保留。
- 完整归档 `outputs\HQ-Trace-FLOW04\HQ-Trace-Review-11-learn.15.zip` 共 29 文件、1,246,203 字节，SHA-256 `e7766b5093f4cda39c4084e7d57d63a3042e6f5d2ca7f312df8c6404d2f7a59a`。`离线复算.py` 重新统计 G55 至 G63，加 `--node` 可重跑 242 组换算与字段库比对。私有复核仅存本机另目录。

**2026-12-30 本机派工与分段复算**

工作区 `outputs\HQ-Trace-FLOW04\Review-10-派工`。按需使用 `本机复核.py` 1.1。先按 `--home` 指定本机 DSH 数据根，`--list` 查看可复核的封卷，`--latest` 或 `--index` 选择一份，必要时以 `--expect-build` 限定实际封卷构建。输出只含相对时长和汇总。`派工重放.py` 按两份原包摘要重放匿名登记，无需安装。工具、场次统计和时间线不入仓。不同场次不能只按题数或队员总数做速度比较。

**2026-12-30 Review-10 交付后本机复核**

归档 `outputs\HQ-Trace-FLOW04\Review-10-复核`。`等待复核.html` 为离线交互时间线，`README.md` 说明口径。按相对区间合并，并用另一种算法复验。`全部复算.py` 仅用 Python 3.12 标准库。归档和历史数据只在本机留存。新场先核实构建与封存，不要沿用旧场时间零点。另附合成 G53、G54 和 H27 对照。第 57 项原包及其原核对包不变。

**2026-12-30 Review-10 交付 learn.14，第 57 项，未代装**

- 工作副本 `work\FLOW04-review-10\package`，归档 `outputs\HQ-Trace-FLOW04\Review-10`。原包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.14.tgz`，SHA-256 为 `ddf4663b95c2d530516b4cd35c7ff80a5cd227b24504e28ceeb2c86d32955256`，1,135,894 字节。可由 learn.11 直接升级。旧包 learn.13 跳过。
- 本次对话输出 `HQ-Trace-Review-10-learn.14.zip` 共 30 个文件，SHA-256 为 `21bf9103e502e2c936027aae66c56476e6a0a7cf5697fbac6f0938490c14fbf1`。包含 G48 至 G52 分组数据、H25 同入参重放、临界长度与分页检查、两份原生页截图及 H10 等历史分段。解压后按 README 使用 Python 3.12 执行三个复算脚本。两次生成的压缩包一致，原始会话及映射不入仓。

**2026-12-29 Review-09 第 56 项 learn.13，暂缓安装**

工作副本 `work\FLOW04-review-09\package`，归档 `outputs\HQ-Trace-FLOW04\Review-09`。原包 SHA-256 `0ea5254fe9d2b53f79eaf52bfd74ecc0415d0162d310d70be0a4c3ff98fb8865`。核对包 `HQ-Trace-Review-09-learn.13.zip` 摘要 `9039d1dcdb6d9eec39c046f6fbb08ae036ccd0b794c7f463739182b651de3119`。含 2,018 项定向验收、两份隔离原生界面、G41 至 G47 汇总及 H16 转发反例。第 56 项暂缓安装。原始本机记录不入仓。

**2026-12-29 Review-08 交付 learn.12，第 55 项，未代装**

- 源码 `work\FLOW04-review-08\package`，归档 `outputs\HQ-Trace-FLOW04\Review-08`。安装包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.12.tgz`，SHA-256 为 `42e3539df97c8530c63f2372d440252ead8267fdff5b292392b9bfee80211f59`。
- `README.md` 说明 19 批对照、H09、H10 与三项离线复算。配对脚本读取 `复核材料.zip`，另解压内层包可独立核对安装包、复用判断和预算。两张原生页截图只用合成输入。
- 本次对话输出 `HQ-Trace-Review-08-learn.12.zip` 共 16 个文件，SHA-256 为 `de1f6c36fed260231f7fba2ce5574d50133d7b3e5d805c393fb04d11474b4c78`。两次重建一致。

**2026-12-29 Review-07 日常 learn.11，第 54 项，13:43 已见激活记录**

- 接续源码 `work\FLOW04-review-07\package`。归档 `outputs\HQ-Trace-FLOW04\Review-07`，候选包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.11.tgz`。原包 SHA-256 为 `08af1a22b4ca8c4e7e154b09476f90f466298f346f42cfd5d41f9040aad4aa2b`。
- 同目录有实测说明、原生页、两份逐次表和 `复核材料.zip`。在解压目录运行 `py -3.12 -I -B 离线复核.py` 可重算 G18 至 G21 及 H07 两批统计，无模型调用。只含合成材料。
- H08 双表分段复算另放 `outputs\HQ-Trace-FLOW04\H08`。`复核.py` 用本地合成时间汇总重算，不触发服务。

**2026-12-28 Review-06 历史 learn.10，第 53 项，21:46 已见激活日志**

- 日常基线源码 `work\FLOW04-review-06\package`。归档 `outputs\HQ-Trace-FLOW04\Review-06`，安装候选 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.10.tgz`。已包含 learn.9。原包、README、验证记录、截图、G17 及上轮复算材料按 SHA256SUMS 核对。
- 解压 `G17-双回执.zip` 后运行 `py -3.12 复核.py`，只读重算，未调用模型。试验清单先于模型执行登记在 `9a803b9`。

**2026-12-28 Review-05 候选 learn.9，第 52 项**

- 本工作区 `work\FLOW04-review-05\package` 为当时源码，`work\FLOW04-review-05\verify05.py` 为本机发行复核入口。原始工作目录仅本机留存。
- 归档 `outputs\HQ-Trace-FLOW04\Review-05`，内含 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.9.tgz`、`README.md`、`verification.json`、`逐次汇总.csv`、`isolated-page.png`、`复测材料.zip` 和 `SHA256SUMS.txt`。
- 复测包 SHA-256 为 `643cdf3acc7aebc755bfbfbc563f58ec139e500281d8eda3a4ae4044fc275032`。解压后 `py -3.12 复核.py` 离线核对合成库、冻结判断与原模型返回。可按包内说明另验 TShark。复测不调用模型或批准方法。

**2026-12-28 Review-04 历史 learn.8，13:12 已见激活日志**

- 第 51 项在 `outputs\HQ-Trace-FLOW04\Review-04`。安装原包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.8.tgz`，1,111,621 字节，SHA-256 为 `d3d245ac906dc242c0f91b4a607370696d59ebbe3652ea9fd7995f01e12146a9`。另附说明、逐次汇总、合成复测材料、截图和核对记录。
- 从 `work\FLOW04-review-04\package\r16` 接续。`staging\final` 为最终包，`tests`、`results` 和 `model` 用于本机核对。其他试包仅作对照。复测材料中答案与任务目录分开，已用过的材料仅用于回归。

**2026-12-28 Review-03 候选已安装为日常版 learn.7**

- 2026-12-28 12:16（北京时间）启动核对：HQ 指示更新并重启，日常两处安装目录各 116 个 `r16/` 载荷文件对归档原包逐文件 SHA-256 一致；`D:\dsh\hq-forensics-match\trace.log` 记录 `已激活 build=0.4.0-flow04-r01.learn.7`、取证工具 17/17、工作台工具 9/9、组件注册表 10/10，生效 `autoDispatch=true,maxWorkers=6`。宿主 `package.json`、`pnpm-lock.yaml`、`node_modules\.modules.yaml` 已对齐 learn.7；tarball 副本在 `D:\dsh\hq-releases\0.4.0-flow04-r01.learn.7\`。learn.5 安装及更新前宿主记录备份在 `D:\Desktop\ds日常工作目录\plugin-updates\learn.7-20261228\rollback\`，原 `r12/` 保留。
- 第 50 项原包在 `outputs\HQ-Trace-FLOW04\Review-03`，版本 `0.4.0-flow04-r01.learn.7`，SHA-256 为 `63e51e896adba28cf1999f13f272d8a12eb9bfc074714e07c4bacaa8b126cd93`。同目录有说明、逐次汇总、核验记录和分离核分表的合成样本包。
- 日常基线源码在 `work\FLOW04-review-03\package\r16`。最终包在 `staging\final`，测试与结果见 `tests`、`results`。同工作目录 `staging\release` 与 `research` 仅为开发对照，不可当作最终包。真实对照与提交复核只留本机。

**2026-12-27 Review-02 研发候选，未安装**

- 第 49 项原包在 `outputs\HQ-Trace-FLOW04\Review-02`，版本 `0.4.0-flow04-r01.learn.6`，SHA-256 为 `4c3f73106f88308e6edc59d19170ed2a079b09b250f6cb23a8a4a6bf6cb31c4f`。查 `README.md`、`verification.json`、`SHA256SUMS.txt` 及合成小样本。不可混用同版本的早期试包。
- 研发接续从 `work\FLOW04-review-02\package\r16` 开始。同级工作目录的 `tests`、`results`、`staging\release` 分别为试验、结果和冻结原包。实场留存和对照只供本机复核，禁止随包发布或入共享库。

**2026-12-27 Review-01 历史候选，近期封卷可见 learn.5**

- 第 48 项归档在 `outputs\HQ-Trace-FLOW04\Review-01`。先看 `README.md`、`verification.json` 和 `SHA256SUMS.txt`。同目录有两份空表和合成界面截图。原包 `dsh-hq-forensics-match-0.4.0-flow04-r01.learn.5.tgz` 为 1,089,688 字节，SHA-256 为 `5fc83654aca2c516ccb5b7a9a802222ee1e33f72f2b53ee9f78d8aef8ac58a97`。只用该摘要识别最终包。
- 研发副本在 `work\FLOW04-review-01\package\r16`，外层 `design.md` 记录试验分组与追加条件，`tests` 为复测脚本，`results` 为本机结果。最终包在 `staging\release`，`staging\test` 同版本字符串的早期测试包仅供回归追溯。隔离宿主已经退出。测试原始材料、配置和回执一律留本机。
- 按需在解包根目录用 `node r16/review-cli.mjs --workbench "<工作台目录>" --recent 3` 只读汇总。旧档以当时留下的字段为准，未核分、无完整时点和无法归属的情况分列。

**2026-12-27 10:56 日常安装核对（北京时间）**　HQ 已让 DSH 装新版。将下方日常目录与两份冻结 TGZ 比较，116 个包文件全部匹配 learn.4，与 learn.3 相差 13 项。Review-01 交付时复核，116 项仍与 learn.4 一致。检查只读，未动额外的工具和本地数据。下列两处仅记当时状况。HQ 后续自行更新，按要求不复查。

1. `D:\dsh\profiles\desktop\package.json` 中 HQ 插件的依赖和同目录 `pnpm-lock.yaml` 当时仍固定到 learn.3。若未更新，重装依赖可能恢复旧版。目录内插件自己的 `package.json` 已为 learn.4。
2. `D:\dsh\hq-forensics-match\trace.log` 显示 12 月 27 日 10:55:27 加载 learn.4，10:55:29 取证工具注册 17/17、工作台工具注册 9/9。按场次实际构建复核。工具数量相同不能区分这两版。原始日志留本机。

- 2026-12-27 开发从 `work\FLOW04-learn-05\package` 接续。独立 DSH 位于同级 `isolated`，仅含本轮合成测试，进程已停。`all-checks.mjs` 做定向检查，`bench-memory.mjs` 对比答题提示检查，`tool-overhead.mjs` 和 `tool-phases.mjs` 实调 SQLite。按需批查用 `node work\FLOW04-learn-05\audit.mjs 工作台目录 10`，只读本机元数据。
- 候选目录 `outputs\HQ-Trace-FLOW04\Learn-05`。先读 `README.md`，再看 `host.json`、`checks.json` 和计时文件。`dsh-hq-forensics-match-0.4.0-flow04-r01.learn.4.tgz` 为 1,069,512 字节，SHA-256 为 `4b61ee7d170279ea9ebcf8065c792794ecf8b2c57999ff0ca19dfe2b61df691c`。9 项清单 SHA-256 为 `fc86b8fc9c39d1faf3ec5ff4780cf991179b5397140935334f655d2fe3907f60`。随包报告记录安装前的状态。

- `work\FLOW04-night\sealed-integrated` 是未发布的第二份开发存档，含相对 learn.3 的完整差分，29 项清单 SHA-256 为 `add69a5e354bf1c59f210464bb588a5b66fc497ef7a00d49b66c3dc892e44e5a`。离线批查入口是 `work\FLOW04-night\audit.mjs`，只看复盘元数据。
- 夜间开发副本在 `work\FLOW04-night\package`，与 learn.3 版本字符串相同，尚未发布。先读 `work\FLOW04-night\PROGRESS.md`。`sealed-first` 留存第一份差分、改动的四个模块、合成脚本与统计。26 项清单的 SHA-256 为 `88a888cc4472e1c9a028f72db6fe5270707b25995c6b3426157b48653e1ea5fd`。
- 对照构建 `0.4.0-flow04-r01.learn.3` 的源码在 `work\FLOW04-learn-04\package`。安装记录、短测摘要和 TGZ 在 `outputs\HQ-Trace-FLOW04\Learn-04`。
- 日常依赖固定指向 `D:\dsh\hq-releases\0.4.0-flow04-r01.learn.3` 下的 TGZ。保留此文件。该目录的 `rollback` 有替换前的 learn.1 程序与依赖记录，`receipt.json` 有前后摘要。回退前先核对是否有后续改动。不得用备份覆盖其他插件的新变更。
- 旧候选 learn.2 在 `work\FLOW04-learn-03\package\r16`，改动集中在 `flow04-learn.js` 和 `match-control.js`。外层 `test-learn.mjs` 用于离线短测。安装包与记录在 `outputs\HQ-Trace-FLOW04\Learn-03`。
- learn.1 在 `work\FLOW04-learn-02\package\r16`，入口为 `flow04-learn.js`。复测用外层 `test-learn.mjs`。候选包和试验记录在 `outputs\HQ-Trace-FLOW04\Learn-02`，先读 `README.md`。独立 DSH 试验环境只用于合成材料。
- 上版源码在 `work\FLOW04-native\package\r16`，验证脚本在其外层 `work\FLOW04-native`。
- [上版摘要](PLUGIN.md)对应本机 `outputs\HQ-Trace-FLOW04\Native-1`。内含 `dsh-hq-forensics-match-0.4.0-flow04-r01.native.1.tgz`、`README.md`、`native-results.png` 与 `SHA256SUMS.txt`。
- Learn-01 的合成试验与候选在 `work\FLOW04-learn-01`。实验记录位于 `outputs\HQ-Trace-FLOW04\Learn-01\README.md`。日常插件未加载这些方法。
- DSH 网关调用入口为 `work\FLOW04-DSH-bridge\run.cjs`。备用模型线路只用合成材料。

| 要做什么 | 直接打开 | 识别方法 |
| --- | --- | --- |
| 看师兄的原版插件 | `D:\dsh\profiles\desktop\node_modules\@local\dsh-forensic-mode` | `@local/dsh-forensic-mode@0.2.8`。入口为根目录的 `index.js`、`client.js` |
| 看 HQ 日常安装版 | `D:\dsh\profiles\desktop\node_modules\dsh-hq-forensics-match` | 入口 `r16/index.js`。安装文件为 `0.4.0-flow04-r01.learn.7`，启动与依赖核对见上文 |
| 找 FLOW04 工作副本 | `D:\Desktop\HQ-FLOW04-R01\work\candidate` | 可变的工程副本。接续开发先确认 DSH 当前工作版本，避免同时改写 |
| 对照 FLOW04 已交付源码 | `D:\Desktop\HQ-FLOW04-R01\delivery\0.4.0-flow04-r01\build\package` | `0.4.0-flow04-r01`。实际入口在 `r16\` 下。此处保留作对照 |

**两个路径指向同一份安装。** `%USERPROFILE%\.dsh` 是指向 `D:\dsh` 的 Windows 目录联接。两条路径下的原版插件和 HQ 插件分别核过目录与 `package.json` 的文件标识。不要把其中一个当作对方的备份。实际入口以各包 `package.json` 的 `exports` 为准。

## 师兄版与 HQ 版怎么对照

以下为每列根目录下的相对路径。以师兄原版和 FLOW04 已交付源码为例。

| 想弄清的问题 | 师兄版 | HQ 的 FLOW04-R01 |
| --- | --- | --- |
| 预设如何启用团队和工具 | `cordis.patch.yml`、`index.js` | `r16\cordis.patch.yml`、`r16\index.js` |
| 怎么在 DSH 会话里看结果和队员 | `client.js` | `r16\client.js` |
| 共享线索如何发布 | `shared-clues.js` | `r16\shared-clues.js` |
| 技能从哪里发现 | `skill-roots.cjs`、`skills\` | `r16\skill-roots.cjs`、`r16\skills\` |
| HQ 新增的派工、封卷与经验检索 | 先对照上面的宿主入口 | `r16\match-control.js`、`r16\flow04-plan.mjs`、`r16\engine\wb.py`、`r16\flow02-experience.js` |

本机已有两份原版分析，适合先看再定位源码。

- `D:\Desktop\ds日常工作目录\师兄自动化内核-静态分析.md`
- `D:\Desktop\ds日常工作目录\师兄-forensic-mode-工具面反馈.md`

## 工具与技能

原版随附工具根目录为 `D:\dsh\profiles\desktop\node_modules\@local\dsh-forensic-mode\vendor`。以下为相对位置。

| 组件 | 相对位置 |
| --- | --- |
| LovelyCarve CLI | `lovelycarve\win32-x64\lovelycarve-cli.exe` |
| LovelyCarve 官方技能 | `lovelycarve\win32-x64\skills\lovelycarve-cli\SKILL.md` |
| Linux 信息插件 | `lovelycarve\win32-x64\plugins\linuxinfo\plugin.toml` |
| Volatility | `volatility\win32-x64\vol.exe` |
| 流量分析 | `wireshark\win32-x64\capinfos.exe`、`wireshark\win32-x64\tshark.exe` |

本机自定义技能目录为 `D:\dsh\forensic-mode\local-skills`。历史组件目录 `D:\Desktop\ds日常工作目录\FLOW02-work\vendor` 下可找到 `lovelymem\v2.5.0`、`lovelyspark\v0.5.2`、`starmem\v0.2.2` 和 `memprocfs\v5.19.7`。目录存在只说明文件可定位。运行时使用哪个版本、是否授权、是否完成真实调用，另看对应场次的组件状态和调用回执。

## 验收、安装包和旧版本

交付根目录为 `D:\Desktop\HQ-FLOW04-R01\delivery\0.4.0-flow04-r01`。以下均相对该目录，包摘要见 [交接说明](PLUGIN.md)。

| 用途 | 相对位置 |
| --- | --- |
| 本次交付范围与原版能力对照 | `docs\交付简报-FLOW04-R01.md`、`docs\功能对照-FLOW04-R01.csv` |
| 冻结 R01 旧版独立页面截图，仅作历史对照 | `host-integration\result-overview.png` |
| 源码增量与派工参照 | `docs\source-r16-to-flow04.patch`、`tools\flow04-contract\reference.mjs` |
| 调度测试记录 | `tests\flow04_contract.log`、`tests\flow04_dispatch.log` |
| 候选安装包 | `candidate\dsh-hq-forensics-match-0.4.0-flow04-r01.tgz` |
| 回退材料 | `docs\回退说明.md`、`rollback\dsh-hq-forensics-match-0.3.1-flow03-r12.tgz`、`rollback\dsh-hq-forensics-match-0.3.1-flow03-r16.tgz` |

旧构建按版本保存在 `D:\Desktop\ds日常工作目录\FLOW03-R03-work\outputs`。要比较 FLOW04 与开发基线，选 `0.3.1-flow03-r16\build\package`。要比较与当时旧日常版本的区别，选 `0.3.1-flow03-r12\build\package`。

## 协作文件

- 桌面工作副本为 `D:\Desktop\hq-trace-shared-state`。先读 `STATE.md`、`PROTOCOL.md` 和 `PLAN.md`。师兄版对照见 `FEATURE_MATRIX.md`，不用重新制表。
- Codex 工作副本为 `%USERPROFILE%\Documents\Codex\2026-12-19\new-chat-2\hq-trace-shared-state`。两份仓库各有自己的 Git 历史与未提交内容。与上方 DSH 目录联接的情形不同，改动需经提交、推送和拉取才会在另一份显示。
- 旧的原生界面要求已在 native.1 中实施。代码续接以本页上方源码目录为准。
- learn.3 打包前的开发目录为工作区 `work\FLOW04-stream\package`。相对 FLOW04-scope 的三文件差分在 `outputs\HQ-Trace-FLOW04\Transfer-01\scope-to-stream.patch`，SHA-256 为 `890a51a41ea5346c1c00a2acbae0f8dbd68a4b14e91fc4bca7c5129d7dd8184f`。同目录有报告和核分摘要。保留 learn.2 标签，未重新打包。`work\FLOW04-transfer` 保存合成配对与离线复算脚本，`work\FLOW04-empty` 和 `work\FLOW04-budget-check` 仅供定位空返回。上述测试目录均不上送。
- 本机日常配置指向 `%USERPROFILE%\.dsh\hq-forensics-match\workbench-r06`。该机 `.dsh` 指向 `D:\dsh`。工作台的 `_match` 放根状态，`_match\methods` 按构建留复盘。工作台上一级 `_toolruns\calls.jsonl`、`_evidence\index.jsonl`、`trace.log` 已发现。安装前尚无日常复盘目录。learn.3 的实际启动版本可查 `trace.log` 中的 `已激活 build=` 行。实际场次须分开核对，路径存在不能证明已加载特定构建。
- DSH 范围短测在工作区 `work\FLOW04-scope-live`，`audit.py` 只离线复核，`isolated` 是一次性合成环境，不上传。`outputs\HQ-Trace-FLOW04\Scope-DSH` 有测试说明和脱敏核对记录。当时的副本为 FLOW04-scope。
- 经验研究开发副本为 `%USERPROFILE%\Documents\Codex\2026-12-19\new-chat-2\work\FLOW04-scope`，由 learn.2 衍生，未独立发版。源码在 `package\r16` 下，配套 `test-scope.mjs`。相同工作区 `outputs\HQ-Trace-FLOW04\Scope-probe` 留有复测说明、独立示例、检查结果和 `learn2-scope.patch`，差分 SHA-256 为 `41ac5c723935b87c03db5461f5ab95812535081283d61c2189a8e16d4c19efa9`。用 Learn-03 作冻结基线。
- 经验学习研究稿位于 `%USERPROFILE%\Documents\Codex\2026-12-19\new-chat-2\outputs\HQ-Trace-FLOW04\HQ-Trace-取证Agent的经验学习与验证.md`。经验审批状态以共享仓库为准。

路径中的 `%USERPROFILE%` 由当前 Windows 用户展开。PowerShell 可用 `[Environment]::ExpandEnvironmentVariables($path)` 展开后再以 `Test-Path -LiteralPath` 检查。换机器或更新版本后先核路径和清单，不要根据旧记录推断仍在使用。仓库公开，仅登记工程、工具和说明文档位置，检材、封卷、个人目录名、账号和密钥不入仓。
