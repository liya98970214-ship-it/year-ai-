#!/usr/bin/env python3
"""03 号报告配图：竞品能力雷达图。
五维 1-5 评分均为【推断】，依据 03 快照矩阵与文字描述；
「拟进入品牌（目标）」为设定目标【假设】（周龄三阶 / 目标价带 110-140 元/kg）。
运行：python3 make_chart_03.py
"""
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np

INK, GREY = "#1f2430", "#8a93a3"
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
    "font.family": CJK, "font.size": 11, "text.color": INK,
    "axes.unicode_minus": False,
})

DIMS = ["分龄专业度", "价格亲和", "规格便利", "渠道可得", "品牌信任"]
SERIES = [
    # (名称, 评分[分龄, 价格亲和, 规格便利, 渠道, 信任], 颜色, 样式)
    ("皇家", [5, 1, 2, 4, 5], "#2b5aa6", "-"),
    ("麦富迪", [2, 4, 4, 5, 3], "#c05621", "-"),
    ("冠能", [3, 3, 4, 4, 4], "#0f766e", "-"),
    ("拟进入品牌（目标）", [5, 4, 5, 2, 1], "#4a5261", "--"),
]


def fig_radar():
    angles = np.linspace(0, 2 * np.pi, len(DIMS), endpoint=False).tolist()
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(8.4, 6.8), subplot_kw={"polar": True})
    fig.subplots_adjust(left=0.04, right=0.96, top=0.82, bottom=0.24)
    fig.text(0.015, 0.975, "专业高地在皇家，便利与价格在麦富迪",
             fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.015, 0.925, "竞品五维能力雷达（1-5 分，推断评分；虚线为拟进入品牌的目标设定）",
             fontsize=10.5, color="#5b6472", va="top")
    fig.text(0.015, 0.125,
             "评分依据 03 快照矩阵与文字描述（推断，非实测）：如皇家分龄 5 / 价格亲和 1（160-220 元/kg）、"
             "麦富迪渠道 5（规模门店宣称）、目标品牌渠道 2 / 信任 1 为冷启动设定【假设】",
             fontsize=9, color=GREY, va="top", wrap=True)
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(DIMS, fontsize=12)
    ax.set_ylim(0, 5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8.5, color=GREY)
    ax.grid(color="#c9d1dc", linewidth=0.8)
    ax.spines["polar"].set_color("#c9d1dc")
    ax.tick_params(pad=14)
    for name, scores, color, ls in SERIES:
        vals = scores + scores[:1]
        kw = {} if ls == "-" else {"linestyle": "--"}
        ax.plot(angles, vals, color=color, linewidth=2.2, label=name, **kw)
        ax.fill(angles, vals, color=color, alpha=0.10 if ls == "-" else 0.05)
        ax.scatter(angles[:-1], scores, s=26, color=color, zorder=5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=4,
              frameon=False, fontsize=11)
    fig.savefig(ASSETS / "fig-competitor-radar.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_radar()
    print("已生成: fig-competitor-radar.png")
