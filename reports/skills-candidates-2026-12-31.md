# 技能候选调研（G1–G4）— 确认后安装

> **中文标题：技能候选调研（G1–G4）** ｜ 关键词：候选技能、数据分析、PPT、VoC、单位经济、待确认安装 ｜ 登记于《中文文档索引》

**状态：已于 2026-12-31 经用户逐项确认后安装完成（29 → 34 个技能）。**
`skills check` 通过、双目录一致；xlsx 公式模型与 pptx 三页样例 deck 烟测通过
（登记见 README；xlsx 的 recalc 公式重算需用户机 LibreOffice）。

## 一、需求复述（已确认）

| 缺口 | 场景 | 输入 | 输出 | 验收 |
| --- | --- | --- | --- | --- |
| G1 数据分析与表格处理 | 研报取数后做清洗、透视、公式测算 | CSV/Excel 文件 | 可复现脚本 + 清洗后表格/结论，公式可重算 | 行数与口径可核对，假设标注来源 |
| G2 PPT / 汇报生成 | 把报告结论转成可编辑汇报 deck | 报告结论 + 图表 | .pptx（含图表页、表格页、结论页） | 能在 PowerPoint/Google Slides 打开编辑，无公式/引用错误 |
| G3 VoC 与社媒舆情挖掘 | 挖竞品评论/论坛里的需求、痛点、切换触发 | 竞品/品类 + 要支撑的决策 | 主题-证据-原声（verbatim）结构化报告 | 每条洞察附原文引用与来源，推断显式标注 |
| G4 单位经济与财务测算 | 单罐成本拆解、毛利、盈亏平衡、定价情景；竞品价格持续监测 | 成本假设、价格带数据 | 单位经济模型（表格公式驱动）+ 价格监测时间序列 | 改假设即重算，依据 110–140 元/kg 目标带做情景对比 |

## 二、G1 数据分析与表格处理 — 推荐 anthropics 的 `xlsx`

| 候选 | 来源 | 许可 | 评价 |
| --- | --- | --- | --- |
| **`xlsx`（推荐）** | [anthropics/skills](https://github.com/anthropics/skills)（213,888 ★，官方 Document Skills） | Apache-2.0（技能内 LICENSE.txt） | 公式驱动建模（禁止硬编码结果）、强制重算校验、假设须标注来源、清洗杂乱表格；依赖 openpyxl/pandas/markitdown（pip 可装） |
| GRID-is/spreadsheet-skills（备选） | GitHub（9 ★） | **无许可** | 定位相近但无开源许可，按一贯标准不推荐安装 |
| data-analysis-skill-claude 等（0 ★） | GitHub | 未核实 | 信息不足，不考虑 |

边界说明：`xlsx` 以表格文件为交付物（读取/编辑/建模/清洗）；纯对话式 EDA 与统计检验仍靠模型 + 已有 `matplotlib` 技能，暂无现成技能完美覆盖统计分析流程，如需要可后续单独立项。

## 三、G2 PPT / 汇报生成 — 推荐 anthropics 的 `pptx`

| 候选 | 来源 | 许可 | 评价 |
| --- | --- | --- | --- |
| **`pptx`（推荐）** | [anthropics/skills](https://github.com/anthropics/skills)（官方） | Apache-2.0 | 新建走 pptxgenjs 脚本、编辑走解包改 XML、自带 validate/schema 校验与缩略图预览脚本；依赖 Node（pptxgenjs）+ Python |
| 其他（搜索无可信结果） | — | — | `pptx skill claude` 等检索仅返回官方生态结果；Google Slides 连接器已开通，可替代手工调版，但无流程规范 |

备注：`pptx` 输出标准 .pptx，可直接进 Google Slides 继续编辑；与已装 `matplotlib` 配合（图表 PNG 插入页面）。

## 四、G3 VoC 与社媒舆情挖掘 — 推荐 Dean 的 `voice-of-customer-miner`

| 候选 | 来源 | 许可 | 评价 |
| --- | --- | --- | --- |
| **`voice-of-customer-miner`（推荐）** | [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills)（与已装 13 个同源，CC BY-NC-SA 4.0 内部使用许可同前） | CC BY-NC-SA 4.0（内部 AI 使用 OK） | 170 行工作流：搜索计划→来源扫查→原声引用→需求主题→So What，专为喂对战卡/访谈假设设计；无特殊依赖，吃公开评论/论坛/应用商店文本（也有导出文本可喂） |
| alice 的 voice-of-customer-skill（备选） | GitHub（2 ★） | 未核实 | 合成 VoC 画像方法论 + 提示模板，深度不如上项 |

这正是 04 号报告 Step 3 当时跳过的那一步：装好后可直接对皇家/麦富迪/冠能评论做一轮挖掘，补齐"新手怕拉肚子/拒食"的原声证据。

## 五、G4 单位经济与财务测算 — 现成技能无完美契合，推荐组合

老实说：市面财务建模技能多是投行向 DCF/LBO（0–1 ★、无许可），或 SaaS 向，与消费品单罐单位经济不对口。
可行的组合是「监测技能 + 公式速查 + xlsx 定制模型」：

| 候选 | 评价 |
| --- | --- |
| **`pricing-packaging-tracker`（推荐装）** | Dean 170 行：把竞品公开价格页抓成稳定结构、按月/季 diff 出价格与包装变化——正好补 04 报告的"盯防指标/维护节奏"，让对战卡的价格带常新 |
| **`finance-metrics-quickref`（推荐装）** | Dean 323 行指标公式速查（SaaS 口径为主，毛利/回收期等公式可迁移改口径），作公式参考册 |
| `finance-based-pricing-advisor`（不推荐） | 779 行全 SaaS（ARPU/NRR/流失），口径偏重，消费品定价迁移成本高 |
| 单位经济模型本身 | 无现成技能，用 G1 的 `xlsx` 按需求定制：单罐成本拆解（代工/包材/物流/平台扣点）→ 毛利 → 盈亏平衡量 → 110–140 元/kg 情景表，公式驱动 |

## 六、汇总：推荐安装清单（待确认）

| 技能 | 来源 | 许可 | 对应缺口 |
| --- | --- | --- | --- |
| `xlsx` | anthropics/skills | Apache-2.0 | G1 |
| `pptx` | anthropics/skills | Apache-2.0 | G2 |
| `voice-of-customer-miner` | deanpeters/Product-Manager-Skills | CC BY-NC-SA 4.0 | G3 |
| `pricing-packaging-tracker` | deanpeters/Product-Manager-Skills | CC BY-NC-SA 4.0 | G4 |
| `finance-metrics-quickref` | deanpeters/Product-Manager-Skills | CC BY-NC-SA 4.0 | G4 |

名称冲突检查：五者均不与现有 29 个技能同名。
安装命令（**确认后才执行**）：

```bash
npx skills add anthropics/skills@xlsx anthropics/skills@pptx -p -y --copy
npx skills add deanpeters/Product-Manager-Skills@voice-of-customer-miner@pricing-packaging-tracker@finance-metrics-quickref -p -y --copy
```

装后验证：`skills check`、`.agents` 与 `.claude` 双目录一致、计数 29 → 34、README 登记，
并对 xlsx/pptx 各跑一个最小样例烟测（生成测试表格与 3 页 deck 验证依赖可用）。

> 依据：2026-12-31 GitHub 检索（6 组关键词）+ Dean 全量清单（97 技能）+ 官方库清单（20 技能）逐项核实许可与内容；被否候选（无许可/0 ★/口径不对）理由如上。
