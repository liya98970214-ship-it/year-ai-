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
