#!/usr/bin/env python3
"""02 号报告配图（数据全部来自 02-tam-sam-som.md 正文口径）：
1) TAM/SAM/SOM 区间条形图（对数轴）
2) SOM 三年爬坡柱状图（份额假设 0.5%/1.5%/3%）
3) 价格带区间图（元/kg，含我方目标带 110-140）
运行：python3 make_charts_02.py
"""
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter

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


def header(fig, title, subtitle, foot):
    fig.text(0.015, 0.965, title, fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.015, 0.905, subtitle, fontsize=10.5, color="#5b6472", va="top")
    fig.text(0.015, 0.015, foot, fontsize=9, color=GREY, va="bottom")


# ---------- 图 1：TAM/SAM/SOM 区间（亿元，对数轴） ----------
def fig_tam_sam_som():
    rows = [  # (名称, 低, 中值, 高, 说明)
        ("SOM 第 3 年可获取", 0.10, 0.24, 0.48, "中值 0.24 亿（2,400 万）"),
        ("SAM 幼猫 1-12 月龄", 3.3, 7.9, 15.8, "中值约 8 亿"),
        ("TAM 猫主食罐全年龄", 30, 50, 80, "中值 50 亿"),
    ]
    colors = ["#c05621", "#0f766e", "#2b5aa6"]
    fig, ax = plt.subplots(figsize=(9, 4.3))
    fig.subplots_adjust(left=0.20, right=0.985, top=0.78, bottom=0.17)
    header(fig, "幼猫市场约占全龄猫主食罐的六分之一",
           "单位：亿元/年（对数轴）；深色点为中值，横条为取值区间；置信度低（见正文）",
           "数据口径见 02 正文：TAM 约 30-80 亿、SAM 约 3-16 亿、SOM 第 3 年约 1,000-4,800 万")
    for i, ((label, lo, mid, hi, note), c) in enumerate(zip(rows, colors)):
        ax.barh(i, hi - lo, left=lo, height=0.52, color=c, alpha=0.28)
        ax.scatter([mid], [i], s=90, color=c, zorder=5)
        txt = f"区间 {lo:g}-{hi:g} · {note}"
        if label.startswith("SOM"):
            ax.text(hi * 1.18, i, txt, va="center", fontsize=10.5, color=INK)
        else:  # 条下方右对齐，避免长标签在对数轴上出界
            ax.text(hi, i - 0.40, txt, va="center", ha="right",
                    fontsize=10.5, color=INK)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=11.5)
    ax.set_xscale("log")
    ax.set_xlim(0.08, 260)
    ax.set_xticks([0.1, 0.5, 1, 5, 10, 50, 100])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}"))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.grid(axis="x", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_xlabel("亿元（对数轴）", fontsize=10.5, color="#5b6472")
    fig.savefig(ASSETS / "fig-tam-sam-som.png", dpi=200, facecolor="white")
    plt.close(fig)


# ---------- 图 2：SOM 三年爬坡 ----------
def fig_som_ramp():
    years = ["第 1 年\n份额 0.5%", "第 2 年\n份额 1.5%", "第 3 年\n份额 3%"]
    vals = [400, 1200, 2400]  # 万元：SAM 中值 8 亿元 × 份额【假设】
    fig, ax = plt.subplots(figsize=(8.2, 4.0))
    fig.subplots_adjust(left=0.09, right=0.985, top=0.76, bottom=0.20)
    header(fig, "第 3 年 SOM 约 2,400 万元/年",
           "按 SAM 中值约 8 亿元 × 份额假设测算（仅为情景，非预测）",
           "份额 0.5% / 1.5% / 3% 为【假设】；只做 1-4 月龄离乳窗口则第 3 年约 1,000 万元量级")
    bars = ax.bar(years, vals, width=0.52, color=["#b9c4d4", "#7d9bbd", "#2b5aa6"])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 55, f"{v:,} 万",
                ha="center", fontsize=12, fontweight="bold")
    ax.set_ylim(0, 2850)
    ax.grid(axis="y", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_ylabel("万元/年", fontsize=10.5, color="#5b6472")
    fig.savefig(ASSETS / "fig-som-ramp.png", dpi=200, facecolor="white")
    plt.close(fig)


# ---------- 图 3：价格带（元/kg） ----------
def fig_price_bands():
    rows = [  # 自下而上
        ("进口专业（皇家等）", 160, 220),
        ("主流国产（弗列加特等）", 110, 160),
        ("大众箱装（领先等）", 50, 90),
    ]
    colors = ["#2b5aa6", "#0f766e", "#9aa5b5"]
    fig, ax = plt.subplots(figsize=(9, 4.1))
    fig.subplots_adjust(left=0.25, right=0.985, top=0.76, bottom=0.18)
    header(fig, "价格带三层分明，国产主流带 110-160 元/kg",
           "电商挂牌折算价（元/kg，2026 年 11-12 月页面汇总，置信度低）",
           "我方目标带 110-140 元/kg（浅色区，见 04 报告路线 A）；冠能异常标价 550+/kg 已剔除")
    ax.axvspan(110, 140, color="#0f766e", alpha=0.12, zorder=0)
    ax.text(125, 2.62, "我方目标带", ha="center", fontsize=10.5,
            color="#0f766e", fontweight="bold")
    for i, ((label, lo, hi), c) in enumerate(zip(rows, colors)):
        ax.barh(i, hi - lo, left=lo, height=0.5, color=c, alpha=0.85)
        ax.text(hi + 6, i, f"{lo}-{hi}", va="center", fontsize=11, fontweight="bold")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=11.5)
    ax.set_xlim(0, 255)
    ax.set_xticks([0, 50, 100, 150, 200, 250])
    ax.grid(axis="x", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_xlabel("元/kg", fontsize=10.5, color="#5b6472")
    fig.savefig(ASSETS / "fig-price-bands.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_tam_sam_som()
    fig_som_ramp()
    fig_price_bands()
    print("已生成: fig-tam-sam-som.png / fig-som-ramp.png / fig-price-bands.png")
