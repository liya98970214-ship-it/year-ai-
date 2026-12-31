#!/usr/bin/env python3
"""05 号报告配图：VoC 原声主题提及计数（样本内计数，一条原声可计入多个主题）。
皇家：独立用户原声样本 n=13 条（豆瓣讨论串/实测/测评）。
麦富迪：独立投诉原声 n=7 条（黑猫投诉/315报道转引）+ 测评体样本 n=3 篇（单独标注，置信度低）。
315 报道的品牌投诉统计（224 条）不计入条数，仅作背景引用。
运行：python3 make_chart_05.py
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

RC = [  # 自下而上
    ("配料表存疑", 3),
    ("长期连吃会腻/拒食", 3),
    ("价格贵、条件回购", 4),
    ("软便改善（救急）", 4),
    ("品控稳定、安心", 3),
    ("慕斯质地好舔食", 5),
]
MF = [  # (主题, 条数, 是否测评体)
    ("肠胃改善（测评体）", 3, True),
    ("适口性好（测评体）", 3, True),
    ("日期/临期诚信", 2, False),
    ("异物与品控", 2, False),
    ("售后不担责", 3, False),
    ("食后拉稀呕吐个案", 3, False),
]


def panel(ax, data, title, colors):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=10)
    for i, item in enumerate(data):
        label, n = item[0], item[1]
        c = colors(item)
        ax.barh(i, n, height=0.58, color=c)
        ax.text(n + 0.12, i, str(n), va="center", fontsize=11.5,
                fontweight="bold", color=INK)
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels([d[0] for d in data], fontsize=11)
    ax.set_xlim(0, 6.2)
    ax.set_xticks(range(0, 7))
    ax.grid(axis="x", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=6)


def fig_voc():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7.6))
    fig.subplots_adjust(left=0.205, right=0.975, top=0.86, bottom=0.10, hspace=0.55)
    fig.text(0.015, 0.98, "皇家靠安心与质地赢口碑，麦富迪的风险集中在投诉与售后",
             fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.015, 0.935,
             "样本内主题提及条数（一条原声可计入多个主题）· 定性样本，非总体占比",
             fontsize=10.5, color="#5b6472", va="top")
    fig.text(0.015, 0.015,
             "皇家 n=13 独立原声；麦富迪投诉原声 n=7 + 测评体 n=3（浅色，置信度低）；投诉为个案口径，因果未经认定",
             fontsize=9, color=GREY, va="bottom")
    panel(ax1, RC, "皇家（独立用户原声）", lambda _: "#2b5aa6")
    panel(ax2, MF, "麦富迪（深色=投诉原声 / 浅色=测评体样本）",
          lambda it: "#d7b48a" if it[2] else "#c05621")
    ax1.set_xlabel("提及条数（样本内）", fontsize=10.5, color="#5b6472")
    ax2.set_xlabel("提及条数（样本内）", fontsize=10.5, color="#5b6472")
    fig.savefig(ASSETS / "fig-voc-themes.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_voc()
    print("已生成: fig-voc-themes.png")
