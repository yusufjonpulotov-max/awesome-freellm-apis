# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 24 (ташнагӣ ва осмолярӣ)."""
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
    osm = [271, 284, 290, 296, 303, 310, 317, 324, 329]
    adg = [0.6, 0.9, 1.2, 1.8, 2.6, 3.6, 4.8, 5.6, 6.2]
    thirst = [0, 0, 0, 1, 2, 3, 3.6, 4, 4.4]

    fig, ax1 = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax1.plot(osm, adg, "o-", color="#1f618d", lw=2.4, ms=7,
             label="Сатҳи гормони зиддидиурезӣ")
    ax1.set_xlabel("Осмолярии плазма, мосм/л")
    ax1.set_ylabel("Сатҳи гормон, пг/мл", color="#1f618d")
    ax1.tick_params(axis="y", labelcolor="#1f618d")
    ax1.set_ylim(0, 8)
    ax1.grid(alpha=0.3, ls=":")

    ax2 = ax1.twinx()
    ax2.plot(osm, thirst, "s--", color="#b03a2e", lw=2.0, ms=7,
             label="Шадидии ташнагӣ")
    ax2.set_ylabel("Шадидии ташнагӣ, дараҷа", color="#b03a2e", labelpad=10)
    ax2.tick_params(axis="y", labelcolor="#b03a2e")
    ax2.set_ylim(0, 6)

    ax1.axvspan(284, 296, color="#a9dfbf", alpha=0.4)
    ax1.set_title("Вобастагии гормон ва ташнагӣ аз осмолярӣ", fontsize=12)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.subplots_adjust(right=0.83)
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def fig2():
    labels = ["Нӯшокӣ", "Хӯрок", "Пешоб", "Арақ", "Нафас", "Наҷосат"]
    values = [1.5, 1.0, -1.5, -0.5, -0.4, -0.1]
    colors = ["#1f618d" if v > 0 else "#b03a2e" for v in values]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    bars = ax.bar(labels, values, color=colors, width=0.55)
    for b, v in zip(bars, values):
        off = 0.06 if v > 0 else -0.12
        ax.annotate(f"{v:+.1f}".replace("-", "−"), (b.get_x() + b.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 6 if v > 0 else -14),
                    ha="center", fontsize=10)
    ax.axhline(0, color="#333", lw=1.0)
    ax.set_ylabel("Ҳаҷм, литр")
    ax.set_ylim(-1.9, 1.9)
    ax.set_title("Тавозуни об дар шабонарӯзи шахси солим", fontsize=12)
    ax.grid(axis="y", alpha=0.3, ls=":")
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
