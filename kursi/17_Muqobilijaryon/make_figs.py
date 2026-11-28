# -*- coding: utf-8 -*-
"""Расмҳо барои мавзӯи 19 (механизми муқобилиҷараён дар гурда)."""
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
    levels = ["Қишр", "Сатҳи 2", "Сатҳи 3", "Сатҳи 4", "Папилла"]
    inter = [300, 400, 600, 900, 1200]
    desc = [300, 400, 600, 900, 1200]
    asc = [300, 300, 320, 340, 350]

    x = list(range(len(levels)))
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax.plot(x, inter, "o-", color="#b03a2e", lw=2.4,
            label="Моеъи байниҳуҷайравӣ")
    ax.plot(x, desc, "s--", color="#1f618d", lw=2.0,
            label="Қисми фуромада")
    ax.plot(x, asc, "^-.", color="#1e8449", lw=2.0,
            label="Қисми болоравӣ")
    ax.fill_between(x, asc, inter, color="#f5b7b1", alpha=0.35)
    ax.annotate("фарқи 200 мОсм/л\nдар ҳар сатҳ", xy=(3, 620), xytext=(1.15, 820),
                fontsize=10, arrowprops=dict(arrowstyle="->", color="#555"))
    ax.set_xticks(x)
    ax.set_xticklabels(levels)
    ax.set_ylabel("Осмолярӣ, мОсм/л")
    ax.set_xlabel("Умқи гурда (аз қишр ба папилла)")
    ax.set_ylim(250, 1320)
    ax.set_title("Градиенти осмолӣ дар ҳалқаи Ҳенле", fontsize=12)
    ax.grid(alpha=0.3, ls=":")
    ax.legend(loc="upper left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_1_1.png"))
    plt.close(fig)


def fig2():
    adh = [0, 1, 2, 3, 4]
    uosm = [50, 180, 450, 800, 1200]
    ch2o = [10.0, 4.5, 0.5, -1.0, -1.2]

    fig, ax1 = plt.subplots(figsize=(7.2, 4.4), dpi=200)
    ax1.plot(adh, uosm, "o-", color="#1f618d", lw=2.4,
             label="Осмолярии пешоб")
    ax1.set_xlabel("Сатҳи гормони антидиуретикӣ (воҳиди шартӣ)")
    ax1.set_ylabel("Осмолярии пешоб, мОсм/л", color="#1f618d")
    ax1.tick_params(axis="y", labelcolor="#1f618d")
    ax1.set_ylim(0, 1350)
    ax1.set_xticks(adh)
    ax1.grid(alpha=0.3, ls=":")
    for i, v in enumerate(uosm):
        ax1.annotate(str(v), (adh[i], v), textcoords="offset points",
                     xytext=(-4, 10), fontsize=9, color="#1f618d",
                     bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

    ax2 = ax1.twinx()
    ax2.plot(adh, ch2o, "s--", color="#b03a2e", lw=2.2,
             label="Клиренси оби озод")
    ax2.axhline(0, color="#777", lw=1.0)
    ax2.set_ylabel("Клиренси оби озод, мл/дақ", color="#b03a2e")
    ax2.tick_params(axis="y", labelcolor="#b03a2e")
    ax2.set_ylim(-4, 14)
    for i, v in enumerate(ch2o):
        ax2.annotate(("%+.1f" % v).replace(".", ","), (adh[i], v),
                     textcoords="offset points", xytext=(10, -18),
                     fontsize=9, color="#b03a2e",
                     bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

    ax1.set_title("Консентратсияи пешоб ва оби озод", fontsize=12)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=9, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "shakl_2_1.png"))
    plt.close(fig)


fig1()
fig2()
print("OK: 2 расм сохта шуд")
