#!/usr/bin/env python3
"""技能覆盖报告配图：现有 29 个技能按用途分组计数（横向条形图）。
计数依据 2026-12-31 盘点：skills-lock.json 与 .agents/skills 目录。
运行：python3 make_chart_skills.py
"""
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

INK, GREY, GRID = "#1f2430", "#8a93a3", "#d9dee6"
ASSETS = Path(__file__).resolve().parent.parent


def register_cjk():
    for p in [
        "/tmp/cjkfont/package/400Regular/NotoSansSC_400Regular.ttf",
        "/tmp/cjkfont/package/500Medium/NotoSansSC_500Medium.ttf",
        "/tmp/cjkfont/package/700Bold/NotoSansSC_700Bold.ttf",
    ]:
        if os.path.exists(p):
            fm.fontManager.addfont(p)
    fams = {f.name for f in fm.fontManager.ttflist}
    for name in ["Noto Sans SC", "Noto Sans CJK SC", "Microsoft YaHei",
                 "PingFang SC", "Source Han Sans SC", "WenQuanYi Micro Hei"]:
        if name in fams:
            return name
    print("警告：未找到 CJK 字体，中文可能显示为方框")
    return "DejaVu Sans"


CJK = register_cjk()
plt.rcParams.update({
    "font.family": CJK, "font.size": 11, "axes.edgecolor": "#c3cad4",
    "axes.labelcolor": INK, "xtick.color": "#4a5261", "ytick.color": INK,
    "text.color": INK, "axes.unicode_minus": False,
})

# (组名, 个数) —— 自下而上绘制，顶部为最大组
GROUPS = [
    ("图表展示", 1),
    ("宠物营养", 1),
    ("浏览器取数", 1),
    ("技能发现", 1),
    ("中文研报与验证", 2),
    ("文件整理", 3),
    ("定位与卖点传播", 4),
    ("需求澄清", 4),
    ("产品开发与排期", 6),
    ("市场与竞品分析", 6),
]
assert sum(c for _, c in GROUPS) == 29


def fig_coverage():
    # 分析链（市场竞品+中文研报+定位卖点）用主色，其余用灰蓝
    core = {"市场与竞品分析", "中文研报与验证", "定位与卖点传播"}
    fig, ax = plt.subplots(figsize=(9, 5.2))
    fig.subplots_adjust(left=0.185, right=0.975, top=0.80, bottom=0.15)
    fig.text(0.015, 0.97, "分析链最厚，数据处理与汇报呈现为空白",
             fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.015, 0.915, "现有 29 个技能按用途分组（个）· 2026-12-31 盘点",
             fontsize=10.5, color="#5b6472", va="top")
    fig.text(0.015, 0.015, "计数依据 skills-lock.json 与 .agents/skills；缺口清单见报告正文",
             fontsize=9, color=GREY, va="bottom")
    for i, (label, n) in enumerate(GROUPS):
        color = "#0f766e" if label in core else "#7d9bbd"
        ax.barh(i, n, height=0.58, color=color)
        ax.text(n + 0.12, i, str(n), va="center", fontsize=12,
                fontweight="bold", color=INK)
    ax.set_yticks(range(len(GROUPS)))
    ax.set_yticklabels([g for g, _ in GROUPS], fontsize=11.5)
    ax.set_xlim(0, 6.8)
    ax.set_xticks(range(0, 7))
    ax.grid(axis="x", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_xlabel("技能个数", fontsize=10.5, color="#5b6472")
    fig.savefig(ASSETS / "fig-skills-coverage.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_coverage()
    print("已生成: fig-skills-coverage.png")
