"""Dark-blue dashboard layout shared by dashboard.py."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle

BG, CARD, EDGE = "#0b2239", "#12385c", "#2f7fc1"
TEXT, MUTED, BLUE, TEAL = "#ffffff", "#b8d4ee", "#29a9f5", "#3fe0c5"
COLORS = ["#29a9f5", "#3fe0c5", "#7f9cff", "#c58cf5", "#ffc857"]

plt.rcParams.update({"text.color": TEXT, "axes.labelcolor": MUTED, "xtick.color": MUTED,
                     "ytick.color": MUTED, "font.size": 11})


def card(fig, x, y, w, h, title=None):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.008",
                                      facecolor=CARD, edgecolor=EDGE, linewidth=1.5,
                                      transform=fig.transFigure, zorder=-1))
    if title:
        fig.text(x + 0.012, y + h - 0.035, title, fontsize=15, fontweight="bold")


def axes(fig, x, y, w, h):
    ax = fig.add_axes([x, y, w, h], facecolor="none")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(MUTED)
    return ax


def icon(fig, x, y, kind):
    """Small drawn icon, so no icon fonts are needed."""
    ax = fig.add_axes([x, y, 0.042, 0.064])
    ax.set(xlim=(0, 10), ylim=(0, 10))
    ax.axis("off")
    ax.add_patch(Circle((5, 5), 5, color="#1c5688"))
    if kind == "bars":
        for i, h in enumerate([2.5, 4, 5.5]):
            ax.add_patch(Rectangle((2.3 + i * 2, 2.3), 1.4, h, color=BLUE))
    elif kind == "stack":
        for level in (3, 4.6, 6.2):
            ax.add_patch(Ellipse((5, level), 5, 2, facecolor="#1c5688", edgecolor=BLUE, linewidth=2))
    elif kind == "check":
        ax.plot([2.6, 4.4, 7.6], [5, 3.2, 6.8], color=TEAL, linewidth=4)
    elif kind == "star":
        ax.plot(5, 5, marker="*", markersize=22, color=BLUE)
    elif kind == "person":
        ax.add_patch(Circle((5, 6.6), 1.5, color=BLUE))
        ax.add_patch(FancyBboxPatch((3, 2.2), 4, 2.4, boxstyle="round,pad=0,rounding_size=1.2", color=BLUE))
    else:
        ax.text(5, 4.8, kind, ha="center", va="center", fontsize=22, fontweight="bold", color=BLUE)


def page(title, subtitle, kpis):
    """Create the figure with header and four KPI cards: (label, value, note, icon)."""
    fig = plt.figure(figsize=(16, 10.5), facecolor=BG)
    fig.text(0.025, 0.945, title, fontsize=28, fontweight="bold")
    fig.text(0.025, 0.915, subtitle, fontsize=13, color=MUTED)
    for i, (label, value, note, kind) in enumerate(kpis):
        x = 0.025 + i * 0.24
        card(fig, x, 0.775, 0.23, 0.12)
        icon(fig, x + 0.012, 0.815, kind)
        fig.text(x + 0.066, 0.864, label, fontsize=13, color=MUTED)
        fig.text(x + 0.066, 0.818, value, fontsize=27, fontweight="bold")
        fig.text(x + 0.066, 0.792, note, fontsize=10.5, color=TEAL)
    return fig


def donut(fig, values, labels, centre):
    ax = fig.add_axes([0.595, 0.42, 0.2, 0.28])
    ax.pie(values, colors=COLORS, startangle=90, counterclock=False,
           wedgeprops={"width": 0.38, "edgecolor": CARD})
    ax.text(0, 0, centre, ha="center", va="center", fontweight="bold", fontsize=13)
    for i, label in enumerate(labels):
        y = 0.66 - i * 0.045
        fig.text(0.802, y, "\u25a0", color=COLORS[i], fontsize=16)
        fig.text(0.818, y + 0.002, label)


def combo(fig, names, bars, rates, bar_label, rate_label):
    """Bars with a percentage line on a second axis."""
    ax = axes(fig, 0.39, 0.105, 0.25, 0.21)
    drawn = ax.bar(names, bars, color=BLUE, label=bar_label)
    ax.bar_label(drawn, label_type="center", fontweight="bold")
    ax.set_ylim(0, max(bars) * 1.5)
    right = ax.twinx()
    right.plot(names, rates, color=TEAL, marker="o", linewidth=2, label=rate_label)
    right.set_ylim(0, max(rates) * 1.3)
    right.spines[["top", "left", "bottom"]].set_visible(False)
    right.spines["right"].set_color(MUTED)
    right.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    for i, rate in enumerate(rates):
        right.annotate(f"{rate:.1f}%", (i, rate), xytext=(0, 9), textcoords="offset points", ha="center")
    fig.legend(handles=[drawn, right.lines[0]], loc="center", bbox_to_anchor=(0.515, 0.05),
               ncol=2, frameon=False)


def insights(fig, items):
    card(fig, 0.685, 0.025, 0.29, 0.36, "Key Insights")
    for i, text in enumerate(items):
        y = 0.3 - i * 0.07
        fig.text(0.697, y, "\u2022", color=TEAL, fontsize=18, va="center")
        fig.text(0.712, y, text, va="center", linespacing=1.4)
