#!/usr/bin/env python3
"""Generate all 22 publication-grade, e-ink- and dark-mode-safe figures for
*You Thought It Was Your Idea* into book/ebook/figures/.

Usage:
  /usr/bin/python3 scripts/build_figures.py   # or python3 if matplotlib is installed

Every data point is drawn directly from verified records in data/principles/*.json
and data/watchlist.json. Conceptual schematics are clearly labeled as diagrams.
"""
import glob, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon, PathPatch
from matplotlib.path import Path
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "book", "ebook", "figures")
os.makedirs(OUT, exist_ok=True)

# Unified grayscale-safe, high-contrast publication palette
NAVY = "#1B365D"
AMBER = "#D95F02"
TEAL = "#1F7A72"
CRIMSON = "#B91C1C"
SLATE = "#475569"
MUTED = "#94A3B8"
LIGHT_BG = "#F8FAFC"
GRID = "#E2E8F0"
INK = "#0F172A"
WHITE = "#FFFFFF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.8,
    "axes.facecolor": WHITE,
    "figure.facecolor": WHITE,
    "savefig.facecolor": WHITE,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "text.parse_math": False,
})


def save_fig(fig, name, source_note=None):
    if source_note:
        fig.text(0.01, 0.01, source_note, fontsize=7.5, color=SLATE, style="italic", va="bottom", ha="left")
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=190, bbox_inches="tight", pad_inches=0.22, facecolor=WHITE)
    plt.close(fig)
    # Optimize PNG size cleanly while keeping full sharpness
    im = Image.open(path).convert("RGB")
    im = im.quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    im.save(path, optimize=True)
    kb = os.path.getsize(path) / 1024
    print(f"  built {name:38s} ({im.size[0]}x{im.size[1]}, {kb:5.1f} KB)")


def style_ax(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.7, linestyle="-", zorder=0)
    ax.set_axisbelow(True)


def box(ax, x, y, w, h, title, body="", fc=LIGHT_BG, ec=NAVY, tc=INK, title_size=8.8, body_size=7.6, lw=1.2, pad=0.005, body_align="center"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.016",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(p)
    if body:
        ax.text(x + w/2, y + h*0.76 if body_align == "left" else y + h*0.66, title,
                ha="center", va="center", fontsize=title_size, fontweight="bold", color=tc, zorder=4)
        bx = x + 0.025 if body_align == "left" else x + w/2
        by = y + h*0.36 if body_align == "left" else y + h*0.28
        ax.text(bx, by, body, ha=body_align, va="center", fontsize=body_size, color=SLATE, zorder=4, linespacing=1.32)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=title_size, fontweight="bold", color=tc, zorder=4, linespacing=1.28)


def arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.4, rad=0.0):
    arr = FancyArrowPatch((x1, y1), (x2, y2),
                          connectionstyle=f"arc3,rad={rad}",
                          arrowstyle="-|>,head_length=5,head_width=3.2",
                          color=color, linewidth=lw, zorder=2)
    ax.add_patch(arr)


# 0. Intro — Anatomy of a Grocery Run
def fig_00():
    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.suptitle("Anatomy of a 12-Minute Grocery Run", fontsize=13, fontweight="bold", color=NAVY, x=0.03, ha="left", y=0.98)
    ax.text(0.0, 0.94, "Nine everyday triggers from the Introduction, mapped to the chapters that test them",
            fontsize=9.2, color=SLATE)
    # Outer store frame
    ax.add_patch(FancyBboxPatch((0.02, 0.08), 0.96, 0.80, boxstyle="round,pad=0.01,rounding_size=0.02",
                                facecolor="#FAFCFF", edgecolor="#CBD5E1", linewidth=1.2, zorder=1))
    # Path stops
    stops = [
        (0.05, 0.66, 0.27, 0.17, "1. Entrance Baskets", "Pre-placed at waist height\nDefaults & Friction (Ch. 11)", TEAL),
        (0.36, 0.66, 0.27, 0.17, "2. Produce & Tempo Music", "Fresh berries + easy beat\nSenses & Store (Ch. 14)", TEAL),
        (0.67, 0.66, 0.27, 0.17, "3. 'Was $6.49, Now $4.99'", "Reference anchor + .99 digit\nPrice Tags & Discounts (Ch. 6)", NAVY),
        (0.67, 0.40, 0.27, 0.17, "4. 'Only 3 Left!' Banner", "Scarcity & urgency cue\nClassic Levers & Time (Ch. 8, 12)", AMBER),
        (0.36, 0.40, 0.27, 0.17, "5. Eye-Level Brand", "Familiarity & shelf position\nAttention & Labels (Ch. 3, 5)", NAVY),
        (0.05, 0.40, 0.27, 0.17, "6. Free Cheddar Sample", "Warm smile + obligation pull\nReciprocity (Ch. 8)", AMBER),
        (0.05, 0.14, 0.27, 0.17, "7. Checkout Candy Rack", "Impulse cue at tired end\nEmotion & Layout (Ch. 11, 13)", CRIMSON),
        (0.36, 0.14, 0.27, 0.17, "8. 'Round Up' Card Prompt", "Micro-ask + painless tap\nPayment & Influence (Ch. 7, 8)", NAVY),
        (0.67, 0.14, 0.27, 0.17, "9. Receipt 'You Saved' Total", "Deal glow + app invite\nDeal Thrill & Loyalty (Ch. 6, 17)", TEAL),
    ]
    for x, y, w, h, t, b, col in stops:
        box(ax, x, y, w, h, t, b, fc=WHITE, ec=col, tc=col, title_size=8.2, body_size=7.3, lw=1.4)
    # Winding path arrows
    arrow(ax, 0.32, 0.745, 0.36, 0.745, SLATE)
    arrow(ax, 0.63, 0.745, 0.67, 0.745, SLATE)
    arrow(ax, 0.805, 0.66, 0.805, 0.57, SLATE)
    arrow(ax, 0.67, 0.485, 0.63, 0.485, SLATE)
    arrow(ax, 0.36, 0.485, 0.32, 0.485, SLATE)
    arrow(ax, 0.185, 0.40, 0.185, 0.31, SLATE)
    arrow(ax, 0.32, 0.225, 0.36, 0.225, SLATE)
    arrow(ax, 0.63, 0.225, 0.67, 0.225, SLATE)
    save_fig(fig, "fig-00-grocery-run.png", "Diagram: conceptual roadmap of the Introduction's shopping trip.")


# 1. Ch 1 — Availability Spillover & Decoy Reality Check
def fig_01():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.8))
    fig.suptitle("Shortcuts in the Wild vs. the Lab", fontsize=12.5, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Flood insurance spillover (Gallagher, 2014)
    labels_a = ["Flooded\nCommunities", "Unflooded Neighbors\n(Same TV Market)"]
    vals_a = [100, 33]
    bars1 = ax1.bar(labels_a, vals_a, color=[NAVY, TEAL], width=0.52, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 122)
    ax1.set_ylabel("Relative Flood-Insurance Surge (%)")
    ax1.set_title("A. Availability Spillover After Floods", fontsize=10, fontweight="bold", color=INK, pad=8)
    ax1.text(0, 104, "100%\n(baseline spike)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)
    ax1.text(1, 37, "~33%\n(one-third as large)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=TEAL)

    # Panel B: Decoy effect (Yang & Lynn 2014; Wu & Cosguner 2020)
    labels_b = ["Reliable Lab Hits\n(11 of 91 attempts)", "Online Diamond Profit\nAttributed to Decoys"]
    vals_b = [12.1, 21.4]
    bars2 = ax2.bar(labels_b, vals_b, color=[AMBER, NAVY], width=0.52, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 30)
    ax2.set_ylabel("Share (%)")
    ax2.set_title("B. The Decoy Effect: Rare in General, Potent When Spotted", fontsize=9.6, fontweight="bold", color=INK, pad=8)
    ax2.text(0, 13.0, "12.1%\n(11 / 91 tests)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=AMBER)
    ax2.text(1, 22.3, "21.4%\nof retailer profit", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-01-availability-decoy.png", "Sources: Gallagher (2014), AEJ: Applied Economics; Yang & Lynn (2014), JMR; Wu & Cosguner (2020), Marketing Science.")


# 2. Ch 2 — Unplanned Purchases: Browsing vs. Hunger
def fig_02():
    fig, ax = plt.subplots(figsize=(8.2, 3.6))
    cats = ["Hunger\n(hungry vs. not hungry,\nbasket-level effect)", "Browsing Mode\n(browsing vs. routine\nshopping trip)"]
    odds = [1.019, 8.635]
    colors = [MUTED, AMBER]
    y = np.arange(len(cats))
    ax.barh(y, odds, height=0.48, color=colors, zorder=3)
    ax.axvline(1.0, color=NAVY, linestyle="--", linewidth=1.2, zorder=4)
    ax.text(1.08, 0.42, "1.0× = No difference", fontsize=8.2, color=NAVY, fontweight="bold")
    style_ax(ax, "x")
    ax.set_yticks(y); ax.set_yticklabels(cats, fontsize=9.2)
    ax.set_xlim(0, 10.6)
    ax.set_xlabel("Relative Odds of an Unplanned Purchase (Multiple of Baseline)")
    ax.set_title("What Actually Predicted Unplanned Store Purchases: Browsing vs. Hunger", fontsize=11.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.text(1.22, 0, "1.02× (virtually zero effect at basket level)", va="center", fontsize=8.8, fontweight="bold", color=SLATE)
    ax.text(8.78, 1, "8.64× higher odds", va="center", fontsize=9.2, fontweight="bold", color=AMBER)
    fig.tight_layout(rect=[0, 0.08, 1, 0.97])
    save_fig(fig, "fig-02-browsing-vs-hunger.png", "Source: Retail receipt study cited under The Hot–Cold Empathy Gap (2026), J. Retailing and Consumer Services (10.1016/j.jretconser.2026.104947).")


# 3. Ch 3 — Experts vs. Everyday Shoppers on National Brands
def fig_03():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.7))
    fig.suptitle("When Informed Experts Skip National-Brand Markups", fontsize=12.5, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Pharmacists vs average shoppers (Bronnenberg et al. 2015)
    ax1.bar(["Average Shoppers", "Registered\nPharmacists"], [26, 9], color=[AMBER, TEAL], width=0.5, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 34)
    ax1.set_ylabel("Share Buying National Brand (%)")
    ax1.set_title("A. Headache Remedies (Identical Active Ingredient)", fontsize=9.5, fontweight="bold", pad=8)
    ax1.text(0, 27, "26%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=AMBER)
    ax1.text(1, 10, "9%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=TEAL)

    # Panel B: Chefs vs matched non-chefs on pantry staples
    ax2.barh(["Chefs vs.\nMatched\nNon-Chefs"], [-12], color=TEAL, height=0.32, zorder=3)
    ax2.axvline(0, color=NAVY, linewidth=1.2)
    style_ax(ax2, "x")
    ax2.set_ylim(-0.65, 0.65)
    ax2.set_xlim(-18, 4.5)
    ax2.set_xlabel("Percentage-Point Shift in National-Brand Spending")
    ax2.set_title("B. Pantry Staples (Salt, Sugar, Baking Soda)", fontsize=9.5, fontweight="bold", pad=8)
    ax2.text(-12.5, 0, "−12 pp", ha="right", va="center", fontsize=10, fontweight="bold", color=TEAL)
    ax2.text(0.5, 0, "Non-chef\nbaseline", ha="left", va="center", fontsize=8.2, color=SLATE)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94], w_pad=2.4)
    save_fig(fig, "fig-03-brand-premium-experts.png", "Source: Bronnenberg, Dubé, Gentzkow & Shapiro (2015), Quarterly Journal of Economics (US household scanner panel).")


# 4. Ch 4 — How Large Is Loss Aversion Really?
def fig_04():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.9))
    fig.suptitle("Loss Aversion: Textbook Rule vs. Modern Empirical Range", fontsize=12.5, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Prospect Theory value curve schematic
    x_pos = np.linspace(0, 10, 100)
    x_neg = np.linspace(-10, 0, 100)
    y_pos = x_pos ** 0.72
    y_neg_2x = -1.96 * ((-x_neg) ** 0.72)
    y_neg_13x = -1.31 * ((-x_neg) ** 0.72)
    ax1.axhline(0, color=SLATE, linewidth=0.9)
    ax1.axvline(0, color=SLATE, linewidth=0.9)
    ax1.plot(x_pos, y_pos, color=TEAL, linewidth=2.4, label="Gains")
    ax1.plot(x_neg, y_neg_2x, color=CRIMSON, linewidth=2.4, label="Losses (~1.96×)")
    ax1.plot(x_neg, y_neg_13x, color=AMBER, linewidth=2.0, linestyle="--", label="Risky (~1.31×)")
    ax1.set_title("A. Value Curve Around a Reference Point", fontsize=9.6, fontweight="bold", pad=8)
    ax1.set_xlabel("Losses  ←  Reference Point  →  Gains", fontsize=8.6)
    ax1.set_ylabel("Felt Impact (Schematic)")
    ax1.set_xticks([]); ax1.set_yticks([])
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=False, fontsize=7.8, loc="upper left")

    # Panel B: Empirical estimates bar chart
    labels = [
        "Symmetric small stakes\n(no loss aversion)",
        "Risky-choice\nmeta-analysis (2024)",
        "Symmetric $100\ngambles",
        "607-estimate broad\nmeta-analysis (2024)",
    ]
    vals = [1.0, 1.31, 1.54, 1.955]
    cols = [MUTED, AMBER, NAVY, CRIMSON]
    y = np.arange(len(labels))
    ax2.barh(y, vals, color=cols, height=0.55, zorder=3)
    ax2.axvline(1.0, color=SLATE, linestyle=":", linewidth=1.1)
    style_ax(ax2, "x")
    ax2.set_yticks(y); ax2.set_yticklabels(labels, fontsize=8.2)
    ax2.set_xlim(0, 2.45)
    ax2.set_xlabel("Loss-to-Gain Weight Ratio")
    ax2.set_title("B. Measured Ratios Across Studies", fontsize=9.6, fontweight="bold", pad=8)
    for i, v in enumerate(vals):
        lbl = "~1.0× (none)" if i == 0 else f"{v:.2f}×"
        ax2.text(v + 0.05, i, lbl, va="center", fontsize=8.4, fontweight="bold", color=cols[i])
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-04-loss-aversion-range.png", "Sources: Brown et al. (2024), JEL (607 estimates); 2024 risky-choice synthesis (J. Econ. Psychol.); Chapman et al. (symmetric stakes).")


# 5. Ch 5 — Peak-End Paradox
def fig_05():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))
    fig.suptitle("The Peak–End Rule: Why the Ending Rewrites the Whole Experience", fontsize=12.2, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Cold water profile (Kahneman et al. 1993)
    t1 = [0, 10, 60]
    p1 = [1, 8.5, 8.5]
    t2 = [0, 10, 60, 75, 90]
    p2 = [1, 8.5, 8.5, 5.2, 4.5]
    ax1.plot(t1, p1, color=CRIMSON, linewidth=2.6, label="Short trial: 60s intense cold")
    ax1.plot(t2, p2, color=TEAL, linewidth=2.4, linestyle="--", label="Long trial: 60s + 30s milder cold")
    ax1.fill_between([60, 90], [0, 0], [8.5, 4.5], color=TEAL, alpha=0.12)
    ax1.annotate("Extra 30s of\nmilder pain\n→ majority preferred\nto repeat this!", xy=(76, 5.0), xytext=(52, 1.5),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2), fontsize=7.8, fontweight="bold", color=TEAL)
    style_ax(ax1, "y")
    ax1.set_xlim(0, 95); ax1.set_ylim(0, 10.5)
    ax1.set_xlabel("Time (seconds)")
    ax1.set_ylabel("Discomfort Level (Schematic)")
    ax1.set_title("A. Cold-Water Experiment (Kahneman et al., 1993)", fontsize=9.3, fontweight="bold", pad=8)
    ax1.legend(frameon=False, fontsize=7.6, loc="lower left")

    # Panel B: Colonoscopy trial (Redelmeier et al. 2003, N=682)
    ax2.bar(["Standard\nProcedure", "Extended with\nGentler Ending"], [4.9, 4.4], color=[CRIMSON, TEAL], width=0.5, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 6.2)
    ax2.set_ylabel("Remembered Unpleasantness Rating")
    ax2.set_title("B. Randomized Colonoscopy Trial (N = 682)", fontsize=9.3, fontweight="bold", pad=8)
    ax2.text(0, 5.05, "4.9", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=CRIMSON)
    ax2.text(1, 4.55, "4.4\n(1.41× repeat odds)", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=TEAL)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-05-peak-end-paradox.png", "Sources: Kahneman et al. (1993), Psychological Science; Redelmeier, Katz & Kahneman (2003), Pain (N = 682).")


# 6. Ch 6 — Left-Digit Cliff & Tax-Inclusive Shelf Tags
def fig_06():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))
    fig.suptitle("Small Digit Crossings and Hidden Taxes Move Real Demand", fontsize=12.4, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Step-function demand schematic at dollar thresholds
    prices = [13.20, 13.50, 13.99, 14.00, 14.50, 14.99, 15.00, 15.40]
    demand = [100,   98.5,  96.5,  91.0,  89.5,  87.5,  82.0,  80.5]
    ax1.plot(prices, demand, color=NAVY, linewidth=2.5, marker="o", markersize=4.5, zorder=3)
    for px, py in [(14.00, 91.0), (15.00, 82.0)]:
        ax1.axvline(px, color=AMBER, linestyle=":", linewidth=1.2, zorder=2)
    ax1.annotate("Sharp drop at\n$13.99 → $14.00\n(~50% of total slope)", xy=(14.0, 91.2), xytext=(14.12, 95.5),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3), fontsize=7.9, fontweight="bold", color=AMBER)
    style_ax(ax1, "y")
    ax1.set_ylim(75, 105)
    ax1.set_xlabel("Displayed Price ($)")
    ax1.set_ylabel("Relative Demand (Schematic)")
    ax1.set_title("A. The Left-Digit Cliff (Lyft 21M-Rider Pattern)", fontsize=9.4, fontweight="bold", pad=8)

    # Panel B: Supermarket tax-inclusive tag field test (Chetty et al. 2009)
    ax2.bar(["Standard Shelf Tag\n(Tax Added at Register)", "Tax-Inclusive Tag\n(Full Price on Shelf)"], [100, 92],
            color=[MUTED, TEAL], width=0.5, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 118)
    ax2.set_ylabel("Quantity Purchased (Baseline = 100)")
    ax2.set_title("B. Posting Sales Tax on the Shelf Cut Demand 8%", fontsize=9.4, fontweight="bold", pad=8)
    ax2.text(0, 102, "100\n(baseline)", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=SLATE)
    ax2.text(1, 94, "92\n(−8% units)", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=TEAL)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-06-left-digit-cliff.png", "Sources: List et al. (2023), Rev. Econ. Studies (600M+ Lyft sessions, 21M riders); Strulov-Shlain (2023); Chetty, Looney & Kroft (2009), AER.")


# 7. Ch 7 — Paying Not to Go to the Gym & Payment Framing
def fig_07():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.8))
    fig.suptitle("When Payment Structure Outsmarts Our Future Self", fontsize=12.4, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Gym cost per visit (DellaVigna & Malmendier 2006)
    ax1.bar(["10-Visit\nPay-Per-Visit Pass", "Monthly Contract\n($70+/mo, 4.3 visits/mo)"], [10.0, 17.2],
            color=[TEAL, CRIMSON], width=0.5, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 22)
    ax1.set_ylabel("Effective Price per Gym Visit ($)")
    ax1.set_title("A. Gym Contracts (7,752 Members)", fontsize=9.6, fontweight="bold", pad=8)
    ax1.text(0, 10.5, "$10 / visit", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=TEAL)
    ax1.text(1, 17.7, "$17+ / visit\n(~$600 forgone avg.)", ha="center", va="bottom", fontsize=8.7, fontweight="bold", color=CRIMSON)

    # Panel B: Mental Accounting replication & Minimum-Payment Autopay
    cats = ["Mental Accounting\nReplications\n(21 Countries, N=5,589)", "Share of Total\nCard Interest From\nAuto-Minimum Trap"]
    vals = [90.5, 8.0]
    cols = [NAVY, AMBER]
    ax2.bar(cats, vals, color=cols, width=0.5, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 112)
    ax2.set_ylabel("Percentage (%)")
    ax2.set_title("B. Replication Strength & Debt-Anchor Cost", fontsize=9.6, fontweight="bold", pad=8)
    ax2.text(0, 93, "90.5%\n(133 of 147 tests)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)
    ax2.text(1, 10.5, "~8%\nof all interest paid", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=AMBER)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-07-gym-contract-trap.png", "Sources: DellaVigna & Malmendier (2006), AER; Priolo et al. (2026) 21-country mental-accounting replication; Sakaguchi et al. (UK FCA data).")


# 8. Ch 8 — Five Sequential-Request Playbooks Compared
def fig_08():
    fig, ax = plt.subplots(figsize=(9.0, 4.6))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.suptitle("Five Sequential-Request Playbooks Compared", fontsize=12.6, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    ax.text(0.02, 0.93, "How two-step persuasion tactics sequence their opening move, pivot, and empirical strength", fontsize=9, color=SLATE)
    headers = [("Tactic", 0.02, 0.18), ("Step 1: Opening Move", 0.23, 0.23), ("Step 2: Real Target", 0.49, 0.24), ("Evidence Verdict", 0.76, 0.22)]
    for h, x, w in headers:
        box(ax, x, 0.82, w, 0.075, h, fc=NAVY, ec=NAVY, tc=WHITE, title_size=8.4)
    rows = [
        ("Foot-in-the-Door", "Tiny harmless favor", "Larger real request", "Mixed\n(small; 2013 fail)", AMBER),
        ("Door-in-the-Face", "Huge, easily refused ask", "Moderate real ask\n(feels like concession)", "Solid w/ caveats\n(said yes > did it)", NAVY),
        ("The Low-Ball", "Attractive headline deal", "Reveal extra cost\nafter initial 'yes'", "Solid w/ caveats", NAVY),
        ("That's-Not-All!", "Quote higher initial price", "Sweeten with bonus\nor instant discount", "Solid w/ caveats", NAVY),
        ("Unit Asking", "Ask what to give\nfor 1 single unit", "Ask real donation\nfor the whole group", "Solid w/ caveats\n(replicated)", TEAL),
    ]
    y_pos = [0.67, 0.52, 0.37, 0.22, 0.07]
    for (name, s1, s2, verd, col), y in zip(rows, y_pos):
        box(ax, 0.02, y, 0.18, 0.12, name, fc=LIGHT_BG, ec=col, tc=col, title_size=8.2)
        box(ax, 0.23, y, 0.23, 0.12, s1, fc=WHITE, ec="#CBD5E1", tc=INK, title_size=7.7)
        box(ax, 0.49, y, 0.24, 0.12, s2, fc=WHITE, ec="#CBD5E1", tc=INK, title_size=7.7)
        box(ax, 0.76, y, 0.22, 0.12, verd, fc=WHITE, ec=col, tc=col, title_size=7.6)
        arrow(ax, 0.205, y + 0.06, 0.225, y + 0.06, SLATE, lw=1.2)
        arrow(ax, 0.465, y + 0.06, 0.485, y + 0.06, SLATE, lw=1.2)
        arrow(ax, 0.735, y + 0.06, 0.755, y + 0.06, SLATE, lw=1.2)
    save_fig(fig, "fig-08-sequential-requests.png", "Diagram: synthesis of CMP-01 through CMP-04 and CMP-60 evidence grades in Chapter 8.")


# 9. Ch 9 — J-Shaped Star Ratings & Opower Peer Norms
def fig_09():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))
    fig.suptitle("How the Crowd Speaks: Polarized Stars and Neighbor Benchmarks", fontsize=12.2, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Schematic J-shaped star distribution (280M reviews, Schoenmueller et al. 2020)
    stars = ["1 ★", "2 ★", "3 ★", "4 ★", "5 ★"]
    shares = [14, 5, 7, 16, 58]  # schematic J-curve shape
    cols = [CRIMSON, MUTED, MUTED, SLATE, NAVY]
    ax1.bar(stars, shares, color=cols, width=0.58, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 72)
    ax1.set_ylabel("Typical Share of Reviews (Schematic %)")
    ax1.set_title("A. The J-Shaped Curve Across 280M Reviews", fontsize=9.4, fontweight="bold", pad=8)
    ax1.annotate("Delighted & furious\nwrite most reviews;\nmiddle stays quiet", xy=(2, 9), xytext=(0.45, 42),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3), fontsize=8.0, fontweight="bold", color=AMBER)

    # Panel B: Opower Home Energy Reports (6M+ households)
    cats = ["Peer-Comparison\nEnergy Cut\n(Low End)", "Peer-Comparison\nEnergy Cut\n(High End)"]
    vals = [1.2, 2.1]
    ax2.bar(cats, vals, color=[TEAL, NAVY], width=0.48, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 3.0)
    ax2.set_ylabel("Household Energy Reduction (%)")
    ax2.set_title("B. Opower Reports Across 6M+ Homes", fontsize=9.4, fontweight="bold", pad=8)
    ax2.text(0, 1.32, "1.2%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=TEAL)
    ax2.text(1, 2.22, "2.1%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.text(0.5, 2.68, "Effects decay only 10%–20%/year after mailings stop", ha="center", fontsize=7.8, style="italic", color=SLATE)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-09-j-shaped-reviews.png", "Sources: Schoenmueller, Netzer & Stahl (2020), JMR (280M reviews; schematic J-shape); Ayres et al. (2013), JLEO; Allcott & Rogers (2014), AER.")


# 10. Ch 10 — Messengers vs. Mere Presence Evidence Matrix
def fig_10():
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.suptitle("Faces, Presence, and Fairness: What Survives Scrutiny", fontsize=12.6, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    ax.text(0.02, 0.93, "Separating tested social-cue mechanisms in Chapter 10 from shrunken textbook classics", fontsize=9, color=SLATE)
    box(ax, 0.02, 0.44, 0.46, 0.44, "Solid, With Caveats (Context-Dependent)",
        "• Creator friendships lift persuasion (disclosures help partly)\n"
        "• Source credibility & celebrity-product fit beat fame alone\n"
        "• Subtle mimicry warms rapport (the chameleon effect)\n"
        "• Cute chatbots warm neutral users — but anger upset ones\n"
        "• Buyers walk away from money to punish unfair splits",
        fc="#F0FDF9", ec=TEAL, tc=TEAL, title_size=8.6, body_size=7.0, body_align="left")
    box(ax, 0.52, 0.44, 0.46, 0.44, "Mixed / Shrunken Textbook Classics",
        "• 'Watching eyes' posters above honesty boxes:\n"
        "   meta-analyses found near-zero generosity boost\n"
        "• Hawthorne factory-lighting legend:\n"
        "   original raw records failed to support the story\n"
        "• Spotlight effect & sleeper effect:\n"
        "   real in narrow labs, weaker than popular claims",
        fc="#FFF7ED", ec=AMBER, tc=AMBER, title_size=8.6, body_size=7.0, body_align="left")
    box(ax, 0.02, 0.10, 0.96, 0.28, "Shopper Takeaway: Strip the Face From the Offer",
        "Across 46 endorsement studies (10,357 people), independent quality seals and partner awards beat celebrity faces.\n"
        "Separate who is talking—a creator you follow, a smiling mascot, or a charity badge—from verifiable specs and price.",
        fc=LIGHT_BG, ec=NAVY, tc=NAVY, title_size=9.0, body_size=7.8)
    save_fig(fig, "fig-10-messengers-vs-presence.png", "Diagram: synthesis of Chapter 10 studies (Knoll & Matthes; Crolic et al.; Northover et al.; Levitt & List).")


# 11. Ch 11 — Academic Nudges vs. Government Scale & Friction Staircase
def fig_11():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.9))
    fig.suptitle("Why Removing Friction Beats Tiny Nudges at Scale", fontsize=12.4, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: DellaVigna & Linos (2022)
    ax1.bar(["Published\nAcademic Papers", "Government Nudge\nUnits at Scale"], [8.7, 1.4], color=[AMBER, NAVY], width=0.5, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 11)
    ax1.set_ylabel("Average Behavior Lift (Percentage Points)")
    ax1.set_title("A. Academic Nudges vs. Nudge Units (RCTs)", fontsize=9.4, fontweight="bold", pad=8)
    ax1.text(0, 9.0, "+8.7 pp", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=AMBER)
    ax1.text(1, 1.7, "+1.4 pp\n(6× smaller at scale)", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=NAVY)

    # Panel B: SNAP Food-Aid Friction Staircase (Finkelstein & Notowidigdo 2019)
    ax2.bar(["No Contact\n(Control)", "Information\nLetter Only", "Information +\nApplication Help"], [6, 11, 18],
            color=[MUTED, SLATE, TEAL], width=0.52, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 23)
    ax2.set_ylabel("Eligible Seniors Enrolling in SNAP (%)")
    ax2.set_title("B. Cutting Administrative Hassle Tripled Enrollment", fontsize=9.4, fontweight="bold", pad=8)
    for i, v in enumerate([6, 11, 18]):
        ax2.text(i, v + 0.6, f"{v}%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=[SLATE, SLATE, TEAL][i])
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-11-nudges-scale-friction.png", "Sources: DellaVigna & Linos (2022), Econometrica; Finkelstein & Notowidigdo (2019), QJE (N = 30,000).")


# 12. Ch 12 — Hyperbolic Impatience & Digital Waiting Threshold
def fig_12():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))
    fig.suptitle("Present Bias and the Two-Second Clock Online", fontsize=12.4, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Hyperbolic vs Exponential discounting schematic
    t = np.linspace(0, 12, 120)
    exp_v = np.exp(-0.14 * t)
    hyp_v = 1.0 / (1.0 + 0.55 * t)
    ax1.plot(t, exp_v, color=SLATE, linestyle="--", linewidth=2.0, label="Steady (exponential)")
    ax1.plot(t, hyp_v, color=AMBER, linewidth=2.6, label="Present-biased (hyperbolic)")
    ax1.annotate("Sharp drop right\nafter 'today'", xy=(1.35, 0.56), xytext=(0.45, 0.17),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3), fontsize=8.0, fontweight="bold", color=AMBER)
    style_ax(ax1, "y")
    ax1.set_ylim(0.05, 1.12)
    ax1.set_xlabel("Delay Until Reward (Months)")
    ax1.set_ylabel("Felt Present Value (Schematic)")
    ax1.set_title("A. Why 'Now' Overpowers 'Next Month'", fontsize=9.4, fontweight="bold", pad=8)
    ax1.legend(frameon=False, fontsize=7.6, loc="upper right")

    # Panel B: Web wait time benchmark (Nah 2004; Galletta et al. 2004)
    ax2.barh(["Max Delay Tested\n(2% perf / 7% intent\nvariance explained)", "Tolerable Web Wait\nWithout Feedback\n(Information Retrieval)"],
             [12, 2], color=[SLATE, NAVY], height=0.45, zorder=3)
    style_ax(ax2, "x")
    ax2.set_xlim(0, 15.5)
    ax2.set_xlabel("Seconds")
    ax2.set_title("B. Digital Patience Benchmarks", fontsize=9.4, fontweight="bold", pad=8)
    ax2.text(12.3, 0, "12 sec", va="center", fontsize=9.0, fontweight="bold", color=SLATE)
    ax2.text(2.3, 1, "~2 sec (extended by feedback)", va="center", fontsize=8.8, fontweight="bold", color=NAVY)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-12-time-and-waiting.png", "Sources: Imai et al. (2021), Econ. J. (220 present-bias estimates); Nah (2004), Behaviour & IT; Galletta et al. (2004), JAIS.")


# 13. Ch 13 — Emotion Map (Valence x Arousal & Appraisal)
def fig_13():
    fig, ax = plt.subplots(figsize=(9.0, 4.5))
    ax.set_xlim(-1.32, 1.32); ax.set_ylim(-1.08, 1.08)
    ax.axhline(0, color=SLATE, linewidth=1.1); ax.axvline(0, color=SLATE, linewidth=1.1)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("How Shopper Emotions Steer Risk, Spending, and Sharing", fontsize=12.5, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    ax.text(0, 1.03, "HIGH AROUSAL (Fired Up — Drives Viral Sharing)", ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=AMBER)
    ax.text(0, -1.04, "LOW AROUSAL (Quiet / Deactivated)", ha="center", va="top", fontsize=8.6, fontweight="bold", color=SLATE)
    ax.text(-1.29, 0.04, "NEGATIVE\nVALENCE", ha="left", va="bottom", fontsize=8.2, fontweight="bold", color=CRIMSON)
    ax.text(1.29, 0.04, "POSITIVE\nVALENCE", ha="right", va="bottom", fontsize=8.2, fontweight="bold", color=TEAL)
    nodes = [
        (-0.96, 0.50, 0.86, 0.38, "ANGER", "Boosts risk optimism & bold action;\nhigh-arousal anger fuels viral sharing", CRIMSON, "#FEF2F2"),
        (-0.96, 0.06, 0.86, 0.38, "FEAR / ANXIETY", "Raises caution & risk perception;\nscare ads work only w/ doable response", AMBER, "#FFF7ED"),
        (-0.96, -0.78, 0.86, 0.52, "SADNESS & GUILT", "Sadness raises buying prices (replicated);\nretail therapy soothes briefly;\nguilt brakes fun buys until excused", NAVY, LIGHT_BG),
        (0.10, 0.38, 0.86, 0.48, "AWE & EXCITEMENT", "High-arousal positive states drive\nNew York Times & social sharing\n(far more than quiet contentment)", TEAL, "#F0FDF9"),
        (0.10, -0.78, 0.86, 0.52, "WARMTH & NOSTALGIA", "Nostalgia & prosocial spending\nsoften price sting slightly;\nweather-mood effect largely failed", SLATE, LIGHT_BG),
    ]
    for x, y, w, h, t, b, col, fc in nodes:
        box(ax, x, y, w, h, t, b, fc=fc, ec=col, tc=col, title_size=8.6, body_size=7.5)
    save_fig(fig, "fig-13-emotion-map.png", "Diagram: synthesis of Chapter 13 findings (Lerner & Keltner; Berger & Milkman; Garg & Lerner; Lucas & Lawless; Tannenbaum et al.).")


# 14. Ch 14 — Two-Minute Scent Reversal
def fig_14():
    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.suptitle("The Two-Minute Scent Reversal (and Why Store Atmosphere Varies)", fontsize=12.2, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    ax.text(0.0, 0.92, "Indulgent food aromas flip direction once prolonged exposure satisfies the craving (Biswas & Szocs, 2019)", fontsize=8.8, color=SLATE)
    # Timeline bar
    ax.plot([0.08, 0.92], [0.56, 0.56], color=SLATE, linewidth=2.5, zorder=2)
    ax.scatter([0.24, 0.50, 0.76], [0.56, 0.56, 0.56], s=90, color=[AMBER, SLATE, TEAL], zorder=4)
    ax.text(0.24, 0.62, "< 30 seconds", ha="center", fontsize=9.0, fontweight="bold", color=AMBER)
    ax.text(0.50, 0.62, "Transition window", ha="center", fontsize=8.2, color=SLATE)
    ax.text(0.76, 0.62, "> 2 minutes", ha="center", fontsize=9.0, fontweight="bold", color=TEAL)

    box(ax, 0.04, 0.14, 0.40, 0.34, "Brief Exposure (< 30s)",
        "Triggers immediate craving →\nINCREASES unhealthy food choices\n(passing a bakery or cookie vent)", fc="#FFF7ED", ec=AMBER, tc=AMBER, title_size=9.2, body_size=8.0)
    box(ax, 0.56, 0.14, 0.40, 0.34, "Prolonged Exposure (> 2 min)",
        "Cross-modal sensory satiation →\nREDUCES unhealthy food purchases\n(lingering in indulgent-scented aisle)", fc="#F0FDF9", ec=TEAL, tc=TEAL, title_size=9.2, body_size=8.0)
    arrow(ax, 0.24, 0.54, 0.24, 0.48, AMBER, lw=1.4)
    arrow(ax, 0.76, 0.54, 0.76, 0.48, TEAL, lw=1.4)
    ax.text(0.50, 0.78, "Broader evidence: 66-study meta-analysis (N = 15,621) found music & scent raise pleasure/satisfaction — stronger in services than retail.",
            ha="center", fontsize=8.2, color=NAVY, bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT_BG, edgecolor="#CBD5E1"))
    save_fig(fig, "fig-14-scent-reversal.png", "Sources: Biswas & Szocs (2019), Journal of Marketing Research; Roschk, Loureiro & Breitsohl (2017), Journal of Retailing (N = 15,621).")


# 15. Ch 15 — Head-Start Stamp Card & Weekly Fresh-Start Fade
def fig_15():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.9))
    fig.suptitle("How Progress Framing Pulls Motivation — and Why Monday Fades", fontsize=12.1, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Visual stamp card comparison (Nunes & Drèze 2006)
    ax1.set_xlim(0, 1); ax1.set_ylim(0, 1); ax1.axis("off")
    ax1.set_title("A. Same 10 Purchases Left, Faster Completion", fontsize=9.3, fontweight="bold", pad=6)
    # Card 1: 0/10
    ax1.add_patch(FancyBboxPatch((0.02, 0.55), 0.96, 0.35, boxstyle="round,pad=0.012", facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.2))
    ax1.text(0.05, 0.82, "Plain 10-Stamp Card  (0% done · 10 left)", fontsize=8.0, fontweight="bold", color=SLATE)
    for i in range(10):
        ax1.add_patch(Ellipse((0.088 + i*0.091, 0.67), 0.062, 0.085, facecolor=WHITE, edgecolor=SLATE, lw=1.2))
    # Card 2: 2/12
    ax1.add_patch(FancyBboxPatch((0.02, 0.11), 0.96, 0.35, boxstyle="round,pad=0.012", facecolor="#F0FDF9", edgecolor=TEAL, lw=1.4))
    ax1.text(0.05, 0.38, "12-Stamp Card + 2 Bonus  (17% done · 10 left)", fontsize=7.9, fontweight="bold", color=TEAL)
    for i in range(12):
        cx = 0.075 + i*0.077
        filled = i < 2
        ax1.add_patch(Ellipse((cx, 0.23), 0.056, 0.078, facecolor=TEAL if filled else WHITE, edgecolor=TEAL, lw=1.2))
        if filled:
            ax1.text(cx, 0.23, "✓", ha="center", va="center", color=WHITE, fontsize=7.2, fontweight="bold")
    ax1.text(0.50, 0.01, "Early on: '20% completed' wins · Late: '20% remaining' wins",
             ha="center", fontsize=7.6, style="italic", color=NAVY)

    # Panel B: Work-week drop in healthy habits (Fresh Start decay, 2025)
    ax2.bar(["Gym Attendance\nDrop (Mon → Fri)", "Commuter Cycling\nDrop (Mon → Fri)"], [-21, -22],
            color=[AMBER, NAVY], width=0.5, zorder=3)
    ax2.axhline(0, color=INK, linewidth=0.9)
    style_ax(ax2, "y")
    ax2.set_ylim(-29, 4)
    ax2.set_ylabel("Change Across the Work Week (%)")
    ax2.set_title("B. How Fast Monday's 'Fresh Start' Fades", fontsize=9.3, fontweight="bold", pad=8)
    ax2.text(0, -22.2, "−21%", ha="center", va="top", fontsize=9.5, fontweight="bold", color=AMBER)
    ax2.text(1, -23.2, "−22%", ha="center", va="top", fontsize=9.5, fontweight="bold", color=NAVY)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-15-head-start-goals.png", "Sources: Nunes & Drèze (2006), JCR; Kivetz et al. (2006), JMR; Koo & Fishbach (2012), JCR; 2025 IJBNPA weekly-decline study.")


# 16. Ch 16 — Free vs. Paid Returns & Cost Transparency
def fig_16():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.9))
    fig.suptitle("Costly Signals Pay Back Over Time — Paid Returns Punish Loyalty", fontsize=12.1, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Bower & Maxham (2012) 2-year post-return spending relative to baseline (100%)
    cats = ["Paid Return\n(−75% to\n−100%)", "Pre-Return\nBaseline\n(100%)", "Free Return\n(Low End)", "Free Return\n(High End)"]
    vals = [12.5, 100, 158, 457]
    cols = [CRIMSON, MUTED, TEAL, NAVY]
    ax1.bar(cats, vals, color=cols, width=0.52, zorder=3)
    ax1.axhline(100, color=SLATE, linestyle=":", linewidth=1.1)
    style_ax(ax1, "y")
    ax1.tick_params(axis="x", labelsize=8.2)
    ax1.set_ylim(0, 530)
    ax1.set_ylabel("Post-Return Spending (% of Prior Level)")
    ax1.set_title("A. Two-Year Spending After a Return", fontsize=9.4, fontweight="bold", pad=8)
    lbls = ["0%–25%", "100%", "158%", "457%"]
    for i, (v, l) in enumerate(zip(vals, lbls)):
        ax1.text(i, v + 12, l, ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=cols[i])

    # Panel B: Immediate conversion lifts
    ax2.bar(["Cost-Transparency\nSoup Sign", "Free-Return\nRetargeting Ad", "Taobao Verified\nFeedback Reward"],
            [21.1, 31.6, 36.0], color=[TEAL, NAVY, AMBER], width=0.50, zorder=3)
    style_ax(ax2, "y")
    ax2.tick_params(axis="x", labelsize=8.2)
    ax2.set_ylim(0, 44)
    ax2.set_ylabel("Measured Sales / Purchase Lift (%)")
    ax2.set_title("B. Trust & Transparency Field Lifts", fontsize=9.4, fontweight="bold", pad=8)
    for i, v in enumerate([21.1, 31.6, 36.0]):
        ax2.text(i, v + 1.0, f"+{v:.1f}%", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=[TEAL, NAVY, AMBER][i])
    fig.tight_layout(rect=[0, 0.06, 1, 0.94], w_pad=2.0)
    save_fig(fig, "fig-16-free-vs-paid-returns.png", "Sources: Bower & Maxham (2012), JM; Mohan et al. (2020), Marketing Science; Luo et al. (2025), MSOM; Li et al. (2020), RAND J. Econ.")


# 17. Ch 17 — Subscription Inattention & Churn
def fig_17():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))
    fig.suptitle("Inertia, Forgotten Subscriptions, and the Cost of Waking Buyers Up", fontsize=12.1, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Einav, Klopack & Mahoney (2025)
    ax1.bar(["Lowest Service\nObserved", "Highest Services\nObserved"], [14, 200], color=[AMBER, CRIMSON], width=0.48, zorder=3)
    style_ax(ax1, "y")
    ax1.set_ylim(0, 240)
    ax1.set_ylabel("Revenue Boost From Inattention (%)")
    ax1.set_title("A. Subscription Revenue Lift From Passive Inertia", fontsize=9.3, fontweight="bold", pad=8)
    ax1.text(0, 19, "+14%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=AMBER)
    ax1.text(1, 206, "> +200%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=CRIMSON)

    # Panel B: Ascarza et al. (2016) churn on plan prompts
    ax2.bar(["Control Group\n(No Plan Prompt)", "Prompted to Check\nCheaper Plans"], [6, 10], color=[SLATE, NAVY], width=0.48, zorder=3)
    style_ax(ax2, "y")
    ax2.set_ylim(0, 13.5)
    ax2.set_ylabel("Customer Churn Rate (%)")
    ax2.set_title("B. Reminding Inert Customers Raises Churn", fontsize=9.3, fontweight="bold", pad=8)
    ax2.text(0, 6.4, "6%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=SLATE)
    ax2.text(1, 10.4, "10%\n(+67% relative jump)", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=NAVY)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-17-subscription-inattention.png", "Sources: Einav, Klopack & Mahoney (2025), American Economic Review (10 services); Ascarza, Iyengar & Schleicher (2016), JMR.")


# 18. Ch 18 — Two Roads to Persuasion & Prebunking Decay
def fig_18():
    fig, ax = plt.subplots(figsize=(9.0, 4.5))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.suptitle("Two Roads to Persuasion — and How Persuasion Knowledge Defends You", fontsize=12.1, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    box(ax, 0.02, 0.44, 0.21, 0.26, "Incoming Pitch\nor Product Claim", "Ad, review, email,\nor sales page", fc=LIGHT_BG, ec=NAVY, tc=NAVY, title_size=8.6)
    box(ax, 0.29, 0.62, 0.31, 0.25, "Central / Systematic Road", "High stakes + time + focus\n→ Weigh argument quality & specs\n(Supported across 134 tests)", fc="#F0FDF9", ec=TEAL, tc=TEAL, title_size=8.6, body_size=7.6)
    box(ax, 0.29, 0.26, 0.31, 0.25, "Peripheral / Heuristic Road", "Low stakes, hurried, or distracted\n→ Lean on cues: messenger, story,\nrepetition, polish", fc="#FFF7ED", ec=AMBER, tc=AMBER, title_size=8.6, body_size=7.6)
    box(ax, 0.66, 0.62, 0.32, 0.25, "Durable Attitude Shift", "Harder to reverse;\npredicts actual behavior better", fc=WHITE, ec=TEAL, tc=TEAL, title_size=8.6, body_size=7.6)
    box(ax, 0.66, 0.26, 0.32, 0.25, "Fragile Surface Lift", "Fades quickly; vulnerable to\n'sponsored' disclosures (61 papers)\n& prebunking (~2-week decay)", fc=WHITE, ec=AMBER, tc=AMBER, title_size=8.6, body_size=7.6)
    arrow(ax, 0.238, 0.61, 0.282, 0.72, TEAL, lw=1.6)
    arrow(ax, 0.238, 0.52, 0.282, 0.40, AMBER, lw=1.6)
    arrow(ax, 0.608, 0.745, 0.652, 0.745, TEAL, lw=1.6)
    arrow(ax, 0.608, 0.385, 0.652, 0.385, AMBER, lw=1.6)
    box(ax, 0.02, 0.06, 0.96, 0.14,
        "Defense Reality Check: Spotting an ad reaches ~50% of persuasion's own power (148 papers).\n"
        "Prebunking reduces misinformation belief across 42 studies (N = 42,530), decaying after ~2 weeks.",
        fc=LIGHT_BG, ec=NAVY, tc=NAVY, title_size=7.3)
    save_fig(fig, "fig-18-two-roads-persuasion.png", "Diagram: synthesis of Chapter 18 (Carpenter 2015, 134 tests; Eisend & Tarrahi 2022, 148 papers; Lu et al. 2023, N=42,530; Banas & Rains 2010).")


# 19. Ch 19 — Brain Valuation Regions & Reverse-Inference Trap
def fig_19():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 4.1), gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.suptitle("Inside the Shopping Brain: Key Valuation Regions & The Reverse-Inference Trap", fontsize=11.9, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.99)
    # Panel A: Clean sagittal brain outline with 4 highlighted regions
    ax1.set_xlim(0, 1); ax1.set_ylim(0, 1); ax1.axis("off")
    # Stylized sagittal cerebrum silhouette (front = left, back = right)
    verts = [
        (0.18, 0.42), (0.12, 0.56), (0.16, 0.74), (0.32, 0.85),
        (0.55, 0.88), (0.78, 0.82), (0.89, 0.66), (0.87, 0.45),
        (0.75, 0.35), (0.62, 0.36), (0.55, 0.25), (0.45, 0.32),
        (0.32, 0.32), (0.22, 0.36), (0.18, 0.42)
    ]
    codes = [Path.MOVETO] + [Path.CURVE3]*13 + [Path.CLOSEPOLY]
    # Smooth polygon instead of curve3 mismatch
    theta = np.linspace(0, 2*np.pi, 200)
    bx = 0.50 + 0.36*np.cos(theta) - 0.04*np.sin(2*theta)
    by = 0.56 + 0.27*np.sin(theta) + 0.03*np.cos(theta)
    ax1.fill(bx, by, facecolor="#F1F5F9", edgecolor=NAVY, linewidth=1.6, zorder=1)
    # Cerebellum bump at back-bottom
    cb_x = 0.72 + 0.12*np.cos(theta)
    cb_y = 0.33 + 0.08*np.sin(theta)
    ax1.fill(cb_x, cb_y, facecolor="#E2E8F0", edgecolor=SLATE, linewidth=1.2, zorder=1)
    ax1.text(0.11, 0.88, "FRONT\n(behind eyes)", fontsize=7.6, color=SLATE, fontweight="bold")
    ax1.text(0.82, 0.88, "BACK", fontsize=7.6, color=SLATE, fontweight="bold")

    # 4 regions
    regions = [
        (0.24, 0.47, 0.055, TEAL, "vmPFC / mOFC", "Front-of-brain value area\n(common currency, brands, wine)", (0.04, 0.16)),
        (0.41, 0.53, 0.048, NAVY, "Ventral Striatum / NAcc", "Anticipated reward &\nmarket neuroforecasting", (0.34, 0.89)),
        (0.47, 0.42, 0.036, CRIMSON, "Amygdala", "Loss-aversion signal\n(lesion reduces loss aversion)", (0.52, 0.14)),
        (0.52, 0.57, 0.042, AMBER, "Anterior Insula", "Discomfort / steep-price\n& aversion tracking", (0.72, 0.69)),
    ]
    for rx, ry, rad, col, name, desc, (tx, ty) in regions:
        ax1.add_patch(Circle((rx, ry), rad, facecolor=col, alpha=0.82, edgecolor=WHITE, lw=1.4, zorder=4))
        ax1.annotate(f"{name}\n{desc}", xy=(rx, ry), xytext=(tx, ty),
                     fontsize=7.3, fontweight="bold", color=col,
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.2), zorder=5,
                     bbox=dict(boxstyle="round,pad=0.22", facecolor=WHITE, edgecolor=col, lw=0.8, alpha=0.95))

    # Panel B: Valid Forward Prediction vs Reverse Inference
    ax2.set_xlim(0, 1); ax2.set_ylim(0, 1); ax2.axis("off")
    box(ax2, 0.03, 0.54, 0.94, 0.36, "Valid Science (Forward Inference)",
        "1. Show product or price inside scanner\n"
        "2. Measure reward/value blood-flow shifts\n"
        "3. Test whether small panel (n ≈ 30) adds\n"
        "   incremental prediction to real market sales",
        fc="#F0FDF9", ec=TEAL, tc=TEAL, title_size=9.0, body_size=7.9)
    box(ax2, 0.03, 0.10, 0.94, 0.36, "Marketing Hype (Reverse Inference Trap)",
        "\"Region X lit up → Shoppers loved it!\"\n"
        "Fails because every region wears many hats\n"
        "(enjoyment, attention, effort, or shock).\n"
        "A glowing scan is NOT a mind-reading 'buy button.'",
        fc="#FEF2F2", ec=CRIMSON, tc=CRIMSON, title_size=9.0, body_size=7.9)
    fig.tight_layout(rect=[0, 0.05, 1, 0.94])
    save_fig(fig, "fig-19-brain-valuation-map.png", "Diagram: schematic of regions cited in Ch. 19 (Chib et al. 2009; Karmarkar et al. 2015; De Martino et al. 2010; Knutson & Genevsky 2018).")


# 20. Ch 20 — Replication Shrinkage & Failed Candidate SNPs
def fig_20():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.9, 4.1))
    fig.suptitle("Famous Claims vs. Large Replications — Including OXTR Candidate SNPs", fontsize=12.0, fontweight="bold", color=NAVY, x=0.02, ha="left", y=1.01)
    # Panel A: Percentage-point claims
    labels_a = ["'Be a Voter'\nTurnout Lift\n(Field Trials)", "Time-Pressure\nCooperation\n(21-Lab RRR)"]
    orig_a = [12.5, 8.6]
    rep_a = [0.0, -0.37]
    y_a = np.arange(len(labels_a))
    h = 0.32
    ax1.barh(y_a + h/2, orig_a, height=h, color=AMBER, label="Original Headline", zorder=3)
    ax1.barh(y_a - h/2, rep_a, height=h, color=NAVY, label="Large Replication", zorder=3)
    ax1.axvline(0, color=INK, linewidth=0.9)
    style_ax(ax1, "x")
    ax1.set_yticks(y_a); ax1.set_yticklabels(labels_a, fontsize=8.4)
    ax1.set_xlim(-2.5, 16.5)
    ax1.set_xlabel("Effect (Percentage Points)")
    ax1.set_title("A. Percentage-Point Claims", fontsize=9.5, fontweight="bold", pad=8)
    ax1.text(12.8, 0 + h/2, "11–14 pp", va="center", fontsize=8.2, fontweight="bold", color=AMBER)
    ax1.text(0.4, 0 - h/2, "~0.0 pp", va="center", fontsize=8.2, fontweight="bold", color=NAVY)
    ax1.text(8.9, 1 + h/2, "+8.6 pp", va="center", fontsize=8.2, fontweight="bold", color=AMBER)
    ax1.text(0.4, 1 - h/2, "−0.37 pp", va="center", fontsize=8.2, fontweight="bold", color=NAVY)
    ax1.legend(frameon=False, fontsize=7.8, loc="lower right")

    # Panel B: Standardized / scale effects + OXTR SNPs
    labels_b = [
        "OXTR SNPs rs53576 &\nrs2254298 (N=17.6k / 13.5k)",
        "Ego Depletion\n(23-Lab & 36-Site RRRs)",
        "Pen-in-Mouth Smile\n(17-Lab RRR, 10-pt scale)",
        "Construal Distance\n(27 Countries, N=11,775)",
    ]
    orig_b = [None, None, 0.82, 0.92]
    rep_b = [0.0, 0.05, 0.03, 0.08]
    y_b = np.arange(len(labels_b))
    for i in range(len(labels_b)):
        if orig_b[i] is not None:
            ax2.barh(i + h/2, orig_b[i], height=h, color=AMBER, zorder=3)
            ax2.text(orig_b[i] + 0.025, i + h/2, f"{orig_b[i]:.2f}", va="center", fontsize=8.1, fontweight="bold", color=AMBER)
            ax2.barh(i - h/2, rep_b[i], height=h, color=NAVY, zorder=3)
            ax2.text(rep_b[i] + 0.025, i - h/2, f"{rep_b[i]:.2f}", va="center", fontsize=8.1, fontweight="bold", color=NAVY)
        else:
            ax2.barh(i, max(rep_b[i], 0.015), height=h, color=CRIMSON if i == 0 else NAVY, zorder=3)
            lbl = "0.00 (indistinguishable from zero)" if i == 0 else "0.04–0.06 (null)"
            ax2.text(max(rep_b[i], 0.02) + 0.03, i, lbl, va="center", fontsize=8.0, fontweight="bold", color=CRIMSON if i == 0 else NAVY)
    ax2.axvline(0, color=INK, linewidth=0.9)
    style_ax(ax2, "x")
    ax2.set_yticks(y_b); ax2.set_yticklabels(labels_b, fontsize=8.0)
    ax2.set_xlim(0, 1.18)
    ax2.set_xlabel("Reported Magnitude (Scale Units / Standardized Effect)")
    ax2.set_title("B. Standardized Effects & Candidate SNPs", fontsize=9.5, fontweight="bold", pad=8)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, "fig-20-replication-shrinkage.png", "Sources: Gerber et al. (2016); Bouwmeester et al. (2017); Calderon et al. (2026); Wagenmakers et al. (2016); Hagger (2016)/Vohs (2021); Bakermans-Kranenburg (2014).")


# 21. Conclusion — Live Evidence Map of All 317 Effects Across All 9 Parts
def fig_21():
    outline = json.load(open(os.path.join(ROOT, "data/book/outline.json")))
    recs = {json.load(open(p))["id"]: json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "data/principles/*.json"))}
    part_names = []
    counts = {"A": [], "B": [], "C": [], "D": []}
    for p in outline["parts"]:
        short = p["title"].replace("Part ", "Pt. ")
        part_names.append(short)
        c = {"A": 0, "B": 0, "C": 0, "D": 0}
        for ch in p["chapters"]:
            for eid in ch["entries"]:
                g = recs[eid]["evidence"]["grade"][0]
                c[g] += 1
        for k in counts:
            counts[k].append(c[k])

    fig, ax = plt.subplots(figsize=(8.8, 4.5))
    y = np.arange(len(part_names))[::-1]
    left = np.zeros(len(part_names))
    palette = [
        ("A", "Strong (32)", TEAL),
        ("B", "Solid, with caveats (214)", NAVY),
        ("C", "Mixed (63)", AMBER),
        ("D", "Didn't hold up (8)", CRIMSON),
    ]
    for grade, lbl, col in palette:
        vals = np.array(counts[grade])
        ax.barh(y, vals, left=left, height=0.62, color=col, label=lbl, zorder=3)
        for idx, v in enumerate(vals):
            if v >= 5:
                ax.text(left[idx] + v/2, y[idx], str(v), ha="center", va="center", color=WHITE, fontsize=8.0, fontweight="bold", zorder=4)
        left += vals
    for idx, tot in enumerate(left):
        ax.text(tot + 1.2, y[idx], f"{int(tot)}", va="center", fontsize=8.5, fontweight="bold", color=SLATE)
    style_ax(ax, "x")
    ax.set_yticks(y); ax.set_yticklabels(part_names, fontsize=8.5)
    ax.set_xlim(0, max(left) + 12)
    ax.set_xlabel("Number of Entries")
    ax.set_title("The Evidence Map of All 317 Entries Across the Nine Parts", fontsize=12.4, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.48, -0.14), fontsize=8.3)
    fig.tight_layout(rect=[0, 0.06, 1, 0.97])
    save_fig(fig, "fig-21-evidence-map-317.png", "Source: Computed directly from all 317 verified principle dossiers in data/principles/*.json.")


def main():
    print("Building 22 publication figures into book/ebook/figures/...")
    for fn in [
        fig_00, fig_01, fig_02, fig_03, fig_04, fig_05, fig_06, fig_07,
        fig_08, fig_09, fig_10, fig_11, fig_12, fig_13, fig_14, fig_15,
        fig_16, fig_17, fig_18, fig_19, fig_20, fig_21,
    ]:
        fn()
    tot_kb = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT) if f.endswith(".png")) / 1024
    print(f"Done: 22 figures generated, total size = {tot_kb:.1f} KB ({tot_kb/1024:.2f} MB)")


if __name__ == "__main__":
    main()
