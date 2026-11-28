# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 21 (худтанзимкунии гардиши хуни гурда)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "img")
os.makedirs(IMG, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 11


def fig1():
    p = [60, 80, 100, 120, 140, 160, 180, 200]
    rbf = [700, 1000, 1100, 1200, 1230, 1250, 1300, 1900]
    gfr = [70, 110, 120, 125, 126, 127, 128, 165]

    fig, ax1 = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax1.plot(p, rbf, "o-", color="#1f618d", lw=2.4, label="Ҷараёни хуни гурда")
    ax1.set_xlabel("Фишори миёнаи шарёнӣ, мм сим.сутун")
    ax1.set_ylabel("Ҷараёни хун, мл/дақ", color="#1f618d")
    ax1.tick_params(axis="y", labelcolor="#1f618d")
    ax1.set_ylim(0, 2100)
    ax1.grid(alpha=0.3, ls=":")
    ax1.axvspan(80, 180, color="#d5f5e3", alpha=0.55)
    ax1.text(84, 300, "доираи худтанзимӣ", fontsize=9.5, color="#1e8449")
    ax1.axvline(80, color="#1e8449", ls=":", lw=1.2)
    ax1.axvline(180, color="#1e8449", ls=":", lw=1.2)

    ax2 = ax1.twinx()
    ax2.plot(p, gfr, "s--", color="#b03a2e", lw=2.2, label="Суръати филтратсия")
    ax2.set_ylabel("Суръати филтратсия, мл/дақ", color="#b03a2e")
    ax2.tick_params(axis="y", labelcolor="#b03a2e")
    ax2.set_ylim(0, 220)
    for x, y in zip(p, gfr):
        if x in (60, 120, 200):
            ax2.annotate(str(y), (x, y), textcoords="offset points",
                         xytext=(0, 8), ha="center", fontsize=9, color="#b03a2e")

    ax1.set_title("Каҷшавии худтанзими гардиши хуни гурда", fontsize=12)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def fig2():
    names = ["Ҳолати муқаррарӣ", "Бе механизми\nмиогенӣ", "Бе фишори\nбаръакс", "Бе ҳарду\nмеханизм"]
    vals = [125, 96, 101, 58]
    colors = ["#1e8449", "#5499c7", "#5499c7", "#b03a2e"]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    bars = ax.bar(names, vals, color=colors, width=0.58)
    for b, v in zip(bars, vals):
        ax.annotate(str(v), (b.get_x() + b.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 5), ha="center", fontsize=10)
    ax.axhline(125, color="#1e8449", ls="--", lw=1.1)
    ax.set_ylabel("Суръати филтратсия, мл/дақ")
    ax.set_title("Саҳми механизмҳо дар нигоҳдории филтратсия", fontsize=12)
    ax.set_ylim(0, 155)
    ax.grid(axis="y", alpha=0.3, ls=":")
    ax.annotate("−23 %", xy=(1, 96), xytext=(0.62, 118), fontsize=9.5, color="#b03a2e")
    ax.annotate("−19 %", xy=(2, 101), xytext=(1.62, 112), fontsize=9.5, color="#b03a2e")
    ax.annotate("−54 %", xy=(3, 58), xytext=(2.62, 78), fontsize=9.5, color="#b03a2e")
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
