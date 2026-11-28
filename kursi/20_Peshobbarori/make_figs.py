# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 22 (рефлекси пешоббарорӣ)."""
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
    vol = [0, 50, 100, 150, 200, 250, 300, 350, 450, 550]
    p1 = [0, 1, 2, 3, 5, 7, 9, 15, 20, 25]
    p2 = [0, 1, 2, 3, 3.5, 4, 4.5, 5, 6, 7]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax.plot(vol, p1, "o-", color="#b03a2e", lw=2.4,
            label="Масонаи меъёрӣ")
    ax.plot(vol, p2, "s--", color="#1f618d", lw=2.0,
            label="Масонаи серкашиш")
    ax.axvline(150, color="#7f8c8d", ls=":", lw=1.2)
    ax.axvline(350, color="#7f8c8d", ls=":", lw=1.2)
    ax.text(140, 27, "ҳисси аввалин", fontsize=9, color="#555", rotation=90, va="top")
    ax.text(340, 27, "ҳисси пурра", fontsize=9, color="#555", rotation=90, va="top")
    ax.set_xlabel("Ҳаҷми масона, мл")
    ax.set_ylabel("Фишори дохилӣ, см обӣ")
    ax.set_title("Каҷшавии фишор-ҳаҷм ҳангоми пуршавӣ", fontsize=12)
    ax.set_ylim(0, 28)
    ax.grid(alpha=0.3, ls=":")
    ax.legend(loc="upper left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def fig2():
    labels = ["Шабона\n(23–7)", "Субҳ\n(7–12)", "Нисфирӯзӣ\n(12–18)", "Бегоҳӣ\n(18–23)"]
    volumes = [350, 520, 610, 520]
    counts = [0.5, 2, 2.5, 1.5]

    fig, ax1 = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    bars = ax1.bar(labels, volumes, color="#5499c7", width=0.55,
                   label="Ҳаҷми пешоб, мл")
    for b, v in zip(bars, volumes):
        ax1.annotate(str(v), (b.get_x() + b.get_width() / 2, v),
                     textcoords="offset points", xytext=(0, 5), ha="center", fontsize=9.5)
    ax1.set_ylabel("Ҳаҷми пешоб, мл", color="#1f618d")
    ax1.tick_params(axis="y", labelcolor="#1f618d")
    ax1.set_ylim(0, 760)
    ax1.grid(axis="y", alpha=0.3, ls=":")

    ax2 = ax1.twinx()
    ax2.plot(labels, counts, "o--", color="#b03a2e", lw=2.0, ms=8,
             label="Шумораи борҳо")
    ax2.set_ylabel("Шумораи борҳо", color="#b03a2e", labelpad=10)
    ax2.tick_params(axis="y", labelcolor="#b03a2e")
    ax2.set_ylim(0, 4)

    ax1.set_title("Рӯзномаи пешоббарорӣ дар як шабонарӯз", fontsize=12)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.subplots_adjust(right=0.88)
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
