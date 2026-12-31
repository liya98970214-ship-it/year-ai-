#!/usr/bin/env python3
"""04 号报告配图：感知地图（散点图）。
点位按 04 报告「感知地图（文字版）」示意（推断，非问卷实测）：
横轴价格（左低-右高），纵轴幼猫分龄专业度（下低-上高）；
虚线椭圆为目标空位（中价 x 高分龄 + 过渡服务）。
运行：python3 make_chart_04.py
"""
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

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

# (名称, 价格x, 专业y, 颜色, 标签横向偏移, 标签纵向偏移)
POINTS = [
    ("皇家", 0.86, 0.88, "#2b5aa6", 10, 8),
    ("冠能", 0.69, 0.55, "#0f766e", 10, 4),
    ("弗列加特", 0.48, 0.43, "#b7791f", -12, -16),
    ("诚实一口", 0.58, 0.33, "#7a8698", 10, -14),
    ("麦富迪", 0.50, 0.27, "#c05621", -12, 8),
    ("领先（箱装）", 0.15, 0.15, "#9aa5b5", 10, 6),
]


def fig_perception():
    fig, ax = plt.subplots(figsize=(8.8, 6.2))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.80, bottom=0.16)
    fig.text(0.015, 0.975, "右上皇家独占，空位在「中价 × 高分龄」",
             fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.015, 0.925, "感知地图（点位按正文文字版示意，推断）：横轴价格，纵轴幼猫分龄专业度",
             fontsize=10.5, color="#5b6472", va="top")
    fig.text(0.015, 0.015,
             "目标空位＝国产可负担价格 × 皇家级分龄体验 + 7 日过渡服务（路线 A）；价格带参照 02 文件",
             fontsize=9, color=GREY, va="bottom")

    ax.axhline(0.5, color=GRID, linewidth=1.1)
    ax.axvline(0.5, color=GRID, linewidth=1.1)

    # 目标空位椭圆
    ell = Ellipse((0.47, 0.83), width=0.36, height=0.24, fill=True,
                  facecolor="#0f766e", alpha=0.10, edgecolor="#0f766e",
                  linestyle=(0, (5, 3)), linewidth=1.8, zorder=2)
    ax.add_patch(ell)
    ax.scatter([0.47], [0.83], marker="*", s=420, color="#0f766e", zorder=6,
               edgecolors="white", linewidths=0.8)
    ax.text(0.47, 0.735, "目标空位（我方）", ha="center", fontsize=12,
            fontweight="bold", color="#0f766e")

    for name, x, y, color, dx, dy in POINTS:
        ax.scatter([x], [y], s=130, color=color, zorder=5,
                   edgecolors="white", linewidths=1.0)
        ha = "left" if dx >= 0 else "right"
        ax.annotate(name, (x, y), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va="center", fontsize=12.5, fontweight="bold",
                    color=color)

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["低", "", "中", "", "高"])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(["低", "", "中", "", "高"])
    ax.set_xlabel("价格 →", fontsize=12)
    ax.set_ylabel("幼猫分龄专业度 →", fontsize=12)
    ax.grid(color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=6)
    fig.savefig(ASSETS / "fig-perception-map.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_perception()
    print("已生成: fig-perception-map.png")
