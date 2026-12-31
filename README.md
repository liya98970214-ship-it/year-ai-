# year-ai-

## 已安装技能：find-skills

在 GitHub 上搜索 “find-skill” 后，安装的是 Vercel 官方的 **find-skills** 技能
（技能名带复数 `s`，这也是 skills.sh 上装机量第一的同类技能）。

| 项 | 值 |
| --- | --- |
| 来源仓库 | [vercel-labs/skills](https://github.com/vercel-labs/skills)（45,850 ★） |
| 技能路径 | `skills/find-skills/SKILL.md` |
| 安装位置 | `.agents/skills/find-skills/SKILL.md`（通用目录），并为 Claude Code 复制了一份到 `.claude/skills/find-skills/SKILL.md` |
| 锁定文件 | `skills-lock.json`（记录上游提交与内容哈希，可复现安装） |
| 安装命令 | `npx skills add vercel-labs/skills@find-skills -p -y --copy` |

### 它是做什么的

当你问 AI Agent “有没有现成的技能能做 X”“帮我找/装一个技能”时，这个技能会：

1. 先看 [skills.sh](https://skills.sh/) 排行榜上已有热门技能；
2. 再用 `npx skills find [关键词]` 在开放技能生态里搜索；
3. 按 **装机量、来源信誉、GitHub 星数、安全审计** 筛选，不只看搜索结果就推荐；
4. 经你确认后，用 `npx skills add <owner/repo@skill>` 安装到项目或全局。

### 常用命令

```bash
npx skills find react         # 搜索技能（可选 --owner <owner> 限定作者）
npx skills list               # 查看本项目已安装的技能
npx skills check              # 检查是否有新版本（不会自动更新）
npx skills update find-skills # 更新指定技能（更新前请确认，会覆盖本地修改）
npx skills remove find-skills # 卸载
npx skills install            # 按 skills-lock.json 恢复安装（克隆仓库后用）
```

### 搜索中发现的另一个候选（未安装）

GitHub 上还有一个名字完全同为 `find-skill` 的仓库
[fockus/claude-skill-find-skill](https://github.com/fockus/claude-skill-find-skill)（37 ★），
提供 `/find-skill` 与 `/install-skill` 命令。但其 `SKILL.md` 的 YAML frontmatter
有解析错误，官方 Skills CLI 会直接跳过它（`No valid skills found`），且星数与信誉
不满足 find-skills 技能自身定的筛选标准，故未安装。如确实需要它，可按其 README
手动运行 `install.sh` / `quick-install.sh` 安装：

```bash
git clone https://github.com/fockus/claude-skill-find-skill.git
```

## 技能安装约定：先确定需求，确认后执行

以后安装任何技能，先按这个流程走，不先斩后奏：

1. **确定需求**：说清使用场景、要解决的问题、输入/输出与验收标准；需求不明确时先问，不猜。
2. **调研候选**：给出候选技能的来源、许可、星数、内容概要与运行依赖，并说明推荐
   与取舍理由（包括"不装"的选项）。
3. **确认后执行**：用户明确选定（或改口为不装）之后才运行安装命令。
4. **装后验证与登记**：`skills check` 通过、`.agents` 与 `.claude` 双目录一致，
   更新本 README 的技能清单与计数，报告落盘归档。

## 已安装技能：grill-me、grill-with-docs、agent-browser

### 来源与安装命令

| 技能 | 来源仓库 | 上游路径 | 说明 |
| --- | --- | --- | --- |
| `grill-me` | [mattpocock/skills](https://github.com/mattpocock/skills)（362,679 ★，MIT） | `skills/productivity/grill-me/` | 无状态盘问：逐轮提问直到达成共识，不写文件 |
| `grill-with-docs` | 同上 | `skills/engineering/grill-with-docs/` | 带文档盘问：边问边把术语写入 `GLOSSARY.md`、把关键决策写入 `docs/adr/` |
| `grilling` | 同上 | `skills/productivity/grilling/` | 依赖：真正的盘问逻辑，`grill-me` / `grill-with-docs` 都转调它 |
| `domain-modeling` | 同上 | `skills/engineering/domain-modeling/` | 依赖：术语表与 ADR 的写法规范，含 `ADR-FORMAT.md`、`GLOSSARY-FORMAT.md` |
| `agent-browser` | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)（57,115 ★，Apache-2.0） | `skills/agent-browser/` | 浏览器自动化 CLI 的配套技能存根 |

安装位置与 `find-skills` 相同：`.agents/skills/<name>/` 为通用目录，并为 Claude Code
在 `.claude/skills/<name>/` 放了一份副本；版本与哈希锁定在 `skills-lock.json`。

```bash
# mattpocock 的 grill 系列（4 个，含 2 个必要依赖）
npx skills add mattpocock/skills --skill grill-me grill-with-docs grilling domain-modeling -p -y --copy

# Vercel 的 agent-browser 技能
npx skills add vercel-labs/agent-browser@agent-browser -p -y --copy
```

> 为什么多装了 `grilling` 和 `domain-modeling`：`grill-me/SKILL.md` 只有一句
> “Call the Skill tool with grilling”，`grill-with-docs` 则要先后调用 `grilling` 与
> `domain-modeling`。只装入口技能会导致盘问没有逻辑支撑（问法散乱、术语/ADR 不落盘）。

### 怎么用

- `/grill-me`：手动触发（`disable-model-invocation: true`，Agent 不会自己启动）。
  适合不在具体仓库里、只想把计划/设计想清楚时使用。
- `/grill-with-docs`：手动触发。适合在仓库里做改动前使用，过程中会按需创建
  `GLOSSARY.md` 和 `docs/adr/NNNN-*.md`。选哪个的经验法则：没有工作目录用 `grill-me`，
  在仓库里且一次会话能定下来的改动用 `grill-with-docs`。
- `agent-browser`：说“打开某网站 / 填表单 / 点按钮 / 截图 / 测试这个网页”等
  浏览器操作类需求时触发。它本体只是存根，运行时会执行
  `agent-browser skills get core` 拉取与当前 CLI 版本匹配的完整指南（另有
  `electron`、`dogfood`、`slack` 等专项指南可按需加载）。

### agent-browser CLI 本体

技能文件进仓库不等于 CLI 进仓库，CLI 是机器级工具，首次使用前需自行安装：

```bash
npm install -g agent-browser   # 或 npm i -g agent-browser
agent-browser install          # 下载 Chrome for Testing（首次）
agent-browser skills list      # 查看可用专项技能
```

本仓库环境已验证：CLI `agent-browser 0.45.1` 可安装运行、
`agent-browser skills get core` 正常输出；但沙箱网络无法下载 Chrome
（`agent-browser install` 在该环境下失败），在自己电脑上执行上述命令即可。

## 已安装技能：产品经理业务类（市场/竞品/开发/项目管理/宠物营养/卖点与介绍）

检索说明：`npx skills find` 的搜索接口在沙箱网络不可达，故改用 GitHub 搜索 +
本地克隆逐个审阅 `SKILL.md` 内容后筛选（看来源信誉、星数、许可证、是否依赖
专有工具、数字是否标注来源）。最终新增 19 个技能（本仓库共 25 个），分四组：

### 1. Dean Peters 产品经理技能包（13 个）

来源 [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills)
（8,510 ★）。许可证为 CC BY-NC-SA 4.0，但作者 `LICENSING.md` 明确允许：
在营利公司日常工作中使用、装进自己的 AI Agent、分享给同事、改编自用；
用技能产出的 PRD/分析/路线图归你（或雇主）所有；不可把技能本身打包售卖。

| 方向 | 技能 | 用途 |
| --- | --- | --- |
| 市场分析 | `market-landscape-scan` | 市场细分、玩家图谱（直接/相邻/替代品）、空白机会，带证据标注 |
| 市场分析 | `tam-sam-som-calculator` | TAM/SAM/SOM 市场规模测算，假设与口径显式化 |
| 竞品分析 | `competitive-analysis-process` | 竞品分析全流程编排（六步），入口技能 |
| 竞品分析 | `competitive-research-snapshot` | 逐个竞品快照与对比矩阵（`competitive-analysis-process` 第 2 步转调） |
| 竞品分析 | `competitive-matrix` | 收益 vs 差异化 2×2 定位矩阵 |
| 竞品分析 | `battle-card-builder` | 竞品对战卡（`competitive-analysis-process` 第 7 步产出） |
| 产品开发 | `prd-development` | 结构化 PRD：问题 → 用户 → 方案 → 成功指标 |
| 项目管理 | `roadmap-planning` | 路线图规划与发布编排 |
| 项目管理 | `sprint-planning` | 迭代计划：目标、真实产能、风险与依赖 |
| 卖点提炼 | `positioning-statement` | Geoffrey Moore 式定位陈述（为谁/解决什么/品类/为何不同） |
| 卖点提炼/介绍 | `message-house` | 价值信息屋：一句屋顶信息 + 三根价值支柱 + 证据 |
| 卖点提炼/介绍 | `sales-value-narrative` | 销售价值叙事：为何改变/为何现在/为何选我们 + 异议应对 |
| 产品介绍 | `press-release` | 亚马逊逆向工作法新闻稿：开发前先把产品讲清楚 |

```bash
npx skills add deanpeters/Product-Manager-Skills --skill market-landscape-scan tam-sam-som-calculator competitive-analysis-process competitive-research-snapshot competitive-matrix battle-card-builder prd-development roadmap-planning sprint-planning positioning-statement message-house sales-value-narrative press-release -p -y --copy
```

> `competitive-analysis-process` 内部转调 `competitive-research-snapshot`（第 2 步）
> 和 `battle-card-builder`（第 7 步），已一并安装；其余 Dean 技能均为独立工作流，
> 自带模板与示例，不依赖外部工具。

### 2. Matt Pocock 产品开发链（3 个，MIT）

来源 [mattpocock/skills](https://github.com/mattpocock/skills)（362,679 ★），
接续已装的 `grill-with-docs` 形成完整链路：`grill-with-docs → to-spec → to-tickets`。

| 技能 | 用途 |
| --- | --- |
| `setup-matt-pocock-skills` | 每个仓库首次使用前跑一次：配置工单系统、标签词表、文档目录（`GLOSSARY.md`/`docs/adr/`） |
| `to-spec` | 把已讨论的对话合成 spec 并发布到工单系统（不做访谈，只综合） |
| `to-tickets` | 把 spec 拆成带阻塞关系的工单（tracer-bullet 切片） |

```bash
npx skills add mattpocock/skills --skill to-spec to-tickets setup-matt-pocock-skills -p -y --copy
```

### 3. 中文市场研报（2 个，MIT）

来源 [genli-ai/market-research-skills](https://github.com/genli-ai/market-research-skills)
（73 ★，星数偏低为本组唯一例外理由：内容已逐行审阅、双语、坚持一手来源核查、
查不到就明说“无法核实”而不编数）。适合中文市场分析与行业研报。

| 技能 | 用途 |
| --- | --- |
| `analyst-research` | 端到端研报工作流：轻量决策备忘 / 中量专题简报 / 重量旗舰研报三档，触发时先选档位 |
| `verifying` | 信息核查：用一手权威来源核对数字、引用与说法，冲突时并列呈现 |

```bash
npx skills add genli-ai/market-research-skills --skill analyst-research verifying -p -y --copy
```

### 4. 宠物猫狗营养（1 个，MIT）

来源 [jeffreytse/grimoire-core](https://github.com/jeffreytse/grimoire-core)（11 ★；
该方向无高星现成技能，故以“人工通读全文 + 权威来源”为准入：技能注明依据
AAFCO Official Publication 2024、WSAVA 全球营养指南、NRC《犬猫营养需求》，
且明确写了不适用边界——疾病治疗营养须转兽医、不可替代体检）。

| 技能 | 用途 |
| --- | --- |
| `design-pet-nutrition-plan` | 猫狗喂养计划：按生命阶段选粮、核对 AAFCO 充足性声明、热量计算（RER 公式）、分餐与零食预算、7–10 天换粮过渡、按体况评分月度复评 |

```bash
npx skills add jeffreytse/grimoire-core@design-pet-nutrition-plan -p -y --copy
```

### 宠物/人食品行业工艺设备：未找到可信现成技能（附候选说明）

把 GitHub 上“pet food manufacturing / HACCP / feed mill / 食品工艺”等方向
扫了一遍：可信来源里没有“食品（宠物粮）工艺与设备选型”类技能。两个最接近的
候选已实测/审阅，均未装入本仓库：

- [yinliang420/food-flow-cad](https://github.com/yinliang420/food-flow-cad)：
  真技能，内容是“食品工厂卫生分区 + 物料/人员/废弃物动线规划 + 出 DWG/A1 PDF”
  （偏厂房布局与动线，不是设备选型与工艺参数）。0 ★、无许可证文件、
  运行需 Python（ezdxf/PyMuPDF/Pillow）读图部分还需 .NET 10 SDK，
  且会在本机下载并编译 ACadSharp。如需使用，请 clone 其仓库后把
  `skills/food-flow-cad/` 目录放进你本机 Agent 的 skills 目录（本仓库不收录无许可证代码）。
- [fmodecn/fmode-product-lab](https://github.com/fmodecn/fmode-product-lab)：
  健康快消/食品新品研发全案生成 CLI（VOC/KANO/价格带/五视图，`npx fmode-product-lab` 可跑）。
  本机实测能生成 HTML 方案，但其中的市场规模、增长率、份额等数字为模板硬编码、
  无来源标注——可当概念草图工具，不可直接用于产品决策，故未装其技能。

后续若有自有的设备清单、工艺路线、行业规范等资料，可以在此基础上定制一个
仓内专属的“食品工艺设备”技能（建议入口：先 `/grill-with-docs` 把工艺边界和
术语问清并落盘，再写成 `SKILL.md`）。

### 已评估但未安装的其他候选

- [amplitude/builder-skills](https://github.com/amplitude/builder-skills)（170 ★，Amplitude 官方）：
  `market-research-digest`、`competitor-monitoring` 等依赖 Google Drive / Granola /
  Chrome MCP 专有工作流，无许可证文件，通用性不如上面四组，故未装。
- 专用竞品分析小仓库（如 LunaGeller/competitor-analysis-skill 等，≤17 ★）：
  星数与内容完整度均不及 Dean 技能包的竞品组，故未装。

## 分析报告：幼猫主食罐市场与竞品分析（2026-12-31）

用本仓库的 `market-landscape-scan`、`tam-sam-som-calculator`、
`competitive-analysis-process`/`competitive-research-snapshot`/`battle-card-builder`
技能完成的实战分析，位于 `reports/kitten-main-food-cans/`：

- `01-market-landscape-scan.md`：市场全景（细分、玩家地图、空白与死区）
- `02-tam-sam-som.md`：规模测算（工作假设：幼猫主食罐 SAM 约 8 亿元，区间 3–16 亿元）
- `03-competitive-snapshot.md`：皇家/麦富迪/冠能三家快照与对比矩阵
- `04-battle-cards-and-moves.md`：对战卡、感知地图与三条定位路线（推荐"分周龄离乳过渡罐"）

## 已安装技能：文件管理整理（3 个）

在 GitHub 上按「整理文件 / organize files / 知识库」检索并逐个审阅后安装：

| 技能 | 来源 | 干什么 | 注意事项 |
| --- | --- | --- | --- |
| `file-organizer` | [smithjoshua/claude-code-cowork-skills-file-organizer](https://github.com/smithjoshua/claude-code-cowork-skills-file-organizer)（62 ★，MIT） | PARA 法建第二大脑：0-Inbox → 1-Projects / 2-Areas / 3-Resources / 4-Archive，智能归类、建议改名、重复文件处理，全程留痕可回滚 | 含少量针对垃圾文件（`.DS_Store`、`~$*`、空文件）的删除命令，执行删除类操作前请先人工确认范围；用户文件只移动不删除 |
| `pickupskill` | [julilaoshi/pickupskill](https://github.com/julilaoshi/pickupskill)（8 ★，MIT） | 谨慎原地整理：只碰你指定的文件夹，保留项目包与依赖不动，零散文件收进浅层分组，不套模板、不删不盖，过程记在目标文件夹的 `.pickupskill/` 本地日志（不上传） | 星数低，但技能自带验证工作流、安全规则最严（保护含 `AI不要移动` 的文件夹、不跟随符号链接）；适合先拿杂乱下载夹试水 |
| `local-vault` | [genli-ai/market-research-skills](https://github.com/genli-ai/market-research-skills)（73 ★，MIT） | 知识库整理：把 PDF/Word/PPT/Excel/图片/网页等原始文件转成带检索元数据的 Markdown 库（本地优先），再基于库回答问题并标注缺失/有损处 | 需本机依赖（pandoc、python-pptx、openpyxl、pymupdf4llm 等，见技能内说明）；MinerU 云 OCR 为可选兜底，需自备 token，不填则跳过对应文件并提示 |

```bash
npx skills add smithjoshua/claude-code-cowork-skills-file-organizer@file-organizer -p -y --copy
npx skills add julilaoshi/pickupskill@pickupskill -p -y --copy
npx skills add genli-ai/market-research-skills@local-vault -p -y --copy
```

未安装的候选（已评估）：[claude-office-skills/skills](https://github.com/claude-office-skills/skills)
的 `file-organizer`（636 ★）frontmatter 非标准（名称带空格大写）且声称依赖 office-mcp，
与已装的 PARA 版同名冲突；[wudengmao-spec/file-organizer](https://github.com/wudengmao-spec/file-organizer)
（0 ★）是中文触发、用脚本强制层级/禁删/回滚的实现，思路很好，但与已装技能同名，
如需中文脚本版可替换安装。

## 已安装技能：图表展示（1 个，本仓库共 29 个）

| 技能 | 来源 | 干什么 |
| --- | --- | --- |
| `matplotlib` | [tvhahn/matplotlib-skill](https://github.com/tvhahn/matplotlib-skill)（41 ★，MIT） | 静态图表制作：先从数据里找「主张」→选图型（条形/趋势/堆叠/热力/散点/斜率哑铃等，含 `patterns/` 模板）→排版（主张式标题、数据直接标注、来源脚注）→ `scripts/proof.py` 校对数字与碰撞→输出 PNG/PDF（另有 `atlas/` 范例图库与 `style-reference.md` 风格规范）。报告核心数据自动用它配图：对比用条形/区间图、趋势用折线/柱状、竞品多维比较用雷达图、定位关系用散点感知图 |

```bash
npx skills add tvhahn/matplotlib-skill@matplotlib -p -y --copy
# 运行依赖：Python + matplotlib（pip install matplotlib）；中文标签需本机 CJK 字体
#（Windows 微软雅黑 / macOS 苹方 / Linux Noto Sans CJK 或思源黑体），图表脚本会自动注册，缺失时告警
```

未安装的候选（已评估）：[holtzy/dataviz-skills](https://github.com/holtzy/dataviz-skills)
的 `matplotlib`（298 ★，MIT，含 D3/ggplot2 等多技能）与已装技能同名冲突，二选一保留本技能；
[larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts)
（7297 ★，PolyForm Noncommercial 许可）只输出交互 HTML，嵌不进 Markdown 报告与 Google 文档，未安装，
如需交互式网页图可另行安装。

## 已安装技能：表格数据、PPT、VoC 与价格监测（5 个，本仓库共 34 个）

2026-12-31 按「先定需求 → 调研候选 → 确认后安装」流程补齐 G1–G4 缺口
（调研与取舍见 [reports/skills-candidates-2026-12-31.md](reports/skills-candidates-2026-12-31.md)）：

| 技能 | 来源 | 干什么 | 注意事项 |
| --- | --- | --- | --- |
| `xlsx` | [anthropics/skills](https://github.com/anthropics/skills)（官方，213,888 ★，Apache-2.0） | 表格创建/编辑/分析：公式驱动建模（禁硬编码结果）、假设须标来源、强制重算校验、清洗杂乱表格（G1） | 需 openpyxl/pandas/markitdown（pip 可装）；公式重算校验 `recalc.py` 需本机 LibreOffice |
| `pptx` | [anthropics/skills](https://github.com/anthropics/skills)（官方，Apache-2.0） | PPT 创建/编辑/校验：pptxgenjs 建 deck、解包改 XML 编辑、自带 schema 校验脚本（G2） | 新建 deck 需 Node（pptxgenjs）；输出标准 .pptx，可进 Google Slides 继续编辑 |
| `voice-of-customer-miner` | [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills)（CC BY-NC-SA 4.0） | 挖公开评论/论坛里的未满足需求、竞品弱点与切换触发，输出「主题-证据-原声」喂对战卡（G3） | 无特殊依赖；公开声音偏极端，结论是待验证假设须标推断 |
| `pricing-packaging-tracker` | 同上 | 竞品价格/包装结构化记录并按月/季 diff，支撑对战卡盯防指标（G4） | 无特殊依赖 |
| `finance-metrics-quickref` | 同上 | 财务指标公式速查（以 SaaS 口径为主，迁移消费品需改口径）（G4） | 仅作公式参考册；单位经济模型本身用 `xlsx` 按需定制 |

```bash
npx skills add anthropics/skills --skill xlsx pptx -p -y --copy
npx skills add deanpeters/Product-Manager-Skills --skill voice-of-customer-miner pricing-packaging-tracker finance-metrics-quickref -p -y --copy
```

烟测（2026-12-31 沙箱）：`xlsx` 生成单罐模型公式表（价格/成本/毛利，公式回读一致）；
`pptx` 用 pptxgenjs 生成含图表页的 3 页 deck 并验包通过。被否候选
（GRID-is 无许可、金融建模类 0 ★ 无许可/投行口径、`finance-based-pricing-advisor` SaaS 口径过重）理由见调研报告。

## 文档中文显示约定

本仓库生成的文档统一中文显示，方便查找：正文中文 + 标题下加中文标题行，
并登记到 [reports/中文文档索引.md](reports/中文文档索引.md)（按中文标题/关键词检索）。规则见索引文件末尾。

后续所有整理定稿的报告同步整理到 Google 文档：Drive 文件夹
[year-ai 报告](https://drive.google.com/drive/folders/12tigEHdylFoJywAisz5jzUJl0NXJ1GIa)，
每份报告一篇同名 Google 文档，链接回填到中文索引的「Google 文档」列；
仓库 Markdown 为定稿源，Google 文档为阅读副本，报告修改后重新上传更新。

报告自动配图：定稿报告的核心数据自动用 `matplotlib` 技能配图（对比→条形/区间图，
趋势→折线/柱状图，竞品多维→雷达图，定位→散点图），图片存报告 `assets/`、
脚本存 `assets/scripts/`，图注标口径与事实/推断/假设；图片随报告同步到
Drive「year-ai 报告」文件夹。规则见索引文件末尾第 6 条。
