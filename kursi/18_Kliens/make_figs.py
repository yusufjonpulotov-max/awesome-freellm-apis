# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 20 (клиренси гурда)."""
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
    names = ["Глюкоза", "Натрий", "Мочевина", "Инулин", "Креатинин", "ПАГ"]
    vals = [0, 1, 75, 125, 140, 600]
    colors = ["#7f8c8d", "#7f8c8d", "#5499c7", "#1f618d", "#1f618d", "#b03a2e"]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    bars = ax.bar(names, vals, color=colors, width=0.62)
    for b, v in zip(bars, vals):
        ax.annotate(str(v).replace(",", ","), (b.get_x() + b.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 5),
                    ha="center", fontsize=10)
    ax.set_ylabel("Клиренс, мл/дақ")
    ax.set_title("Клиренси моддаҳои гуногун дар шахси солим", fontsize=12)
    ax.set_ylim(0, 680)
    ax.grid(axis="y", alpha=0.3, ls=":")
    ax.annotate("филтратсияи гурда\n125 мл/дақ", xy=(3.3, 200), xytext=(3.35, 380),
                fontsize=9, color="#1f618d",
                arrowprops=dict(arrowstyle="->", color="#1f618d"))
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def egfr(age, scr, female=False):
    k = 0.7 if female else 0.9
    a = -0.241 if female else -0.302
    r = scr / k
    val = 142 * (min(r, 1.0) ** a) * (max(r, 1.0) ** -1.200) * (0.9938 ** age)
    if female:
        val *= 1.012
    return val


def fig2():
    ages = list(range(20, 86, 5))
    series = [(0.8, "Креатинин 0,8 мг/дл"),
              (1.2, "Креатинин 1,2 мг/дл"),
              (2.0, "Креатинин 2,0 мг/дл")]
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    for scr, label in series:
        ys = [egfr(a, scr) for a in ages]
        ax.plot(ages, ys, "o-", lw=2.0, ms=4, label=label)
    ax.axhline(90, color="#1e8449", ls="--", lw=1.2)
    ax.axhline(60, color="#b03a2e", ls="--", lw=1.2)
    ax.text(21, 93, "ҳудуди меъёр (90)", fontsize=9, color="#1e8449")
    ax.text(21, 63, "ҳудуди марҳилаи 2 (60)", fontsize=9, color="#b03a2e")
    ax.set_xlabel("Синну сол")
    ax.set_ylabel("Клиренси тахминӣ, мл/дақ/1,73 м²")
    ax.set_title("Клиренси тахминӣ вобаста ба синну сол", fontsize=12)
    ax.set_ylim(0, 150)
    ax.grid(alpha=0.3, ls=":")
    ax.legend(fontsize=9, loc="upper right", framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
