# 技能覆盖与缺口梳理（29 个技能）

> **中文标题：技能覆盖与缺口梳理（29 个）** ｜ 关键词：技能清单、覆盖缺口、需求确认、安装流程 ｜ 登记于《中文文档索引》

**目的：** 按「技能安装约定」第一步，先盘清现有技能覆盖与空白，再定需求。
本报告只做梳理，**不安装任何技能**；选定缺口后按流程走：调研候选 → 用户确认 → 安装 → 验证登记。
**As-of：** 2026-12-31。**依据：** `skills-lock.json`、`.agents/skills` 目录、README 技能章节。

## 一、现有覆盖：10 组 29 个

| 组 | 个数 | 技能 |
| --- | --- | --- |
| 市场与竞品分析 | 6 | `market-landscape-scan`、`tam-sam-som-calculator`、`competitive-analysis-process`、`competitive-research-snapshot`、`competitive-matrix`、`battle-card-builder` |
| 产品开发与排期 | 6 | `prd-development`、`roadmap-planning`、`sprint-planning`、`setup-matt-pocock-skills`、`to-spec`、`to-tickets` |
| 需求澄清 | 4 | `grill-me`、`grill-with-docs`、`grilling`、`domain-modeling` |
| 定位与卖点传播 | 4 | `positioning-statement`、`message-house`、`sales-value-narrative`、`press-release` |
| 文件整理 | 3 | `file-organizer`、`pickupskill`、`local-vault` |
| 中文研报与验证 | 2 | `analyst-research`、`verifying` |
| 技能发现 | 1 | `find-skills` |
| 浏览器取数 | 1 | `agent-browser` |
| 宠物营养 | 1 | `design-pet-nutrition-plan` |
| 图表展示 | 1 | `matplotlib` |

![图：技能覆盖分组计数](assets/fig-skills-coverage.png)
*图：现有 29 个技能按用途分组（绿色为分析链：市场竞品 + 中文研报 + 定位卖点，共 12 个）。图片同步存于 Drive「year-ai 报告」文件夹。*

## 二、按工作流看：判断与写作厚，数据处理与交付呈现薄

完整链条「找技能 → 定需求 → 做调研 → 竞品对战 → 定位卖点 → 产品定义 → 排期 → 图表呈现 → 文件归档」基本齐全，
其中调研/竞品/定位链（12 个）+ 中文研报验证（2 个）最厚，需求澄清（4 个）次之。

明显的薄弱点【推断】：

- **有测算、无数据分析**：有 TAM/SAM/SOM 计算器和图表技能，但没有通用数据处理技能
  （CSV/Excel 清洗、透视、统计检验）；`local-vault` 只把表格转成 Markdown，不做分析。
- **有报告、无汇报交付**：结论层层有技能，到了"做成 PPT 向人汇报"却没有对应技能，
  每次都要手工重做（Google Slides 连接器在，但无流程规范）。
- **取数靠手搜**：`agent-browser` 在沙箱装不上 Chrome（已知限制，需用户机），
  竞品价格监测、对战卡盯防指标目前靠人工搜索，`voice-of-customer-miner` 当时未装，VoC 挖掘跳过了。
- **宠物纵深窄**：宠物只有一个营养设计技能；医疗、繁育、渠道经销、标签法规合规均为空白；
  食品工艺设备已调研确认无可信现成技能（见 README）。

## 三、缺口清单（按建议优先级排序，供选定需求）

| # | 缺口 | 现状 | 影响 | 优先级 |
| --- | --- | --- | --- | --- |
| G1 | 数据分析与表格处理（清洗/透视/统计） | 无；仅画图与转 Markdown | 研报取数后无法规范二次分析，02 测算靠手算拼数 | 高 |
| G2 | PPT / 汇报材料生成 | 无技能（连接器有、无规范） | 报告转汇报 deck 每次手工重做，风格不可复现 | 高 |
| G3 | VoC 与社媒舆情挖掘（评论/笔记挖痛点） | 无；04 报告 Step 3 为轻量版跳过 | 需求证据停留在公开声量二手数据，缺一手口碑 | 高 |
| G4 | 单位经济与财务测算（毛利/盈亏/定价模型） | 仅有规模测算 TAM/SAM/SOM | 路线 A 定价 110–140 元/kg 缺成本侧验证 | 中 |
| G5 | 交互图表与仪表盘 | 仅静态 PNG（matplotlib） | 网页端不可交互探索；lieflat-charts 因非商业许可+仅 HTML 未装 | 中 |
| G6 | 网页抓取与结构化采集 | `agent-browser` 可浏览、无采集流程，沙箱无 Chrome | 价格带监测靠手搜，对战卡盯防无自动化底座 | 中 |
| G7 | 宠物行业纵深（医疗/繁育/经销/标签合规） | 仅营养设计 1 个；工艺设备无可信技能 | 纵深问题只能靠通用推理，合规风险无检查表 | 中 |
| G8 | 定时监测与自动化 | 无 schedule 类技能，沙箱环境受限 | 04 报告的月度/季度盯防节奏无法自动执行 | 中低 |
| G9 | 代码开发规范（review/测试/重构） | 无，靠模型直觉 | 本仓以业务分析为主，暂非痛点 | 低 |
| G10 | 邮件与沟通处理 | Gmail 连接器在、无流程技能 | 无明显业务影响 | 低 |

## 四、下一步（按约定流程执行）

1. 从 G1–G10 里选定要补的缺口（可多选，先定需求：场景、输入/输出、验收标准）。
2. 我调研候选：来源、许可、星数、技能内容与运行依赖，给推荐和取舍（含"不装"）。
3. 你确认选定后我才安装；装完 `skills check` + 双目录一致验证，并更新 README 计数与本索引。

> 本报告为盘点结论（计数为事实，优先级为推断建议）；未安装、未改动任何技能。
