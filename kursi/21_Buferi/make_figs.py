# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 23 (системаҳои буферӣ)."""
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
    # кривая титрования: добавленная кислота -> дараҷаи кислотагӣ
    acid = [0, 1, 2, 4, 6, 8, 10, 12, 14]
    ph_buf = [7.40, 7.38, 7.36, 7.32, 7.28, 7.22, 7.16, 7.10, 7.02]
    ph_water = [7.40, 6.90, 6.60, 6.25, 6.05, 5.92, 5.83, 5.76, 5.71]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax.plot(acid, ph_buf, "o-", color="#1f618d", lw=2.4,
            label="Хун бо буферҳо")
    ax.plot(acid, ph_water, "s--", color="#b03a2e", lw=2.0,
            label="Маҳлули бе буфер")
    ax.axhspan(7.35, 7.45, color="#a9dfbf", alpha=0.45, label="Ҳудуди меъёр")
    ax.set_xlabel("Миқдори иловашудаи кислота, ммол/л")
    ax.set_ylabel("Дараҷаи кислотагӣ, воҳид")
    ax.set_title("Муқовимати буферӣ ҳангоми иловаи кислота", fontsize=12)
    ax.set_ylim(5.4, 7.6)
    ax.grid(alpha=0.3, ls=":")
    ax.legend(loc="lower left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def fig2():
    labels = ["Бикарбонатӣ", "Гемоглобинӣ", "Сафедавӣ", "Фосфатӣ"]
    shares = [53, 35, 7, 5]
    colors = ["#1f618d", "#c0392b", "#26864a", "#8e6c1f"]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    bars = ax.barh(labels[::-1], shares[::-1], color=colors[::-1], height=0.55)
    for b, v in zip(bars, shares[::-1]):
        ax.annotate(f"{v} %", (v, b.get_y() + b.get_height() / 2),
                    textcoords="offset points", xytext=(7, 0),
                    va="center", fontsize=10)
    ax.set_xlabel("Ҳиссаи саҳм, %")
    ax.set_xlim(0, 62)
    ax.set_title("Ҳиссаи буферҳо дар хуни шахси солим", fontsize=12)
    ax.grid(axis="x", alpha=0.3, ls=":")
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
