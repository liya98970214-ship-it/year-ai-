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
