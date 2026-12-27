import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

root_dir = r"C:\Users\stanley\.gemini\antigravity\scratch\token-is-all-you-need"
assets_dir = os.path.join(root_dir, "assets")
os.makedirs(assets_dir, exist_ok=True)

for fp in [r"C:\Windows\Fonts\times.ttf", r"C:\Windows\Fonts\timesbd.ttf"]:
    if os.path.exists(fp):
        fm.fontManager.addfont(fp)

plt.rcParams.update({
    "font.family": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
    "xtick.color": "#222222",
    "ytick.color": "#222222",
    "text.color": "#111111",
    "axes.labelcolor": "#111111",
    "font.size": 8.5,
    "axes.titlesize": 9.3,
    "axes.labelsize": 8.4,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.2,
    "svg.fonttype": "path",
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.8), dpi=300)
fig.patch.set_facecolor("white")

# ==========================================
# Panel (a): Sawtooth Token Quota + Cumulative API Spend
# ==========================================
t1 = np.linspace(0, 14, 140)
q1 = np.clip(100 - 0.55 * (t1 ** 2.02), 0, 100)

t2 = np.linspace(14.01, 28, 140)
q2 = np.clip(100 - 0.62 * ((t2 - 14) ** 1.98), 0, 100)

t3 = np.linspace(28.01, 44, 160)
q3 = np.clip(100 - 0.42 * ((t3 - 28) ** 1.95), 0, 100)

t4 = np.linspace(44.01, 60, 160)
q4 = np.clip(100 - 0.35 * ((t4 - 44) ** 1.92), 18, 100)

t_all = np.concatenate([t1, t2, t3, t4])
q_all = np.concatenate([q1, q2, q3, q4])

cost_all = np.zeros_like(t_all)
for i, t in enumerate(t_all):
    if t <= 14:
        cost_all[i] = 2800 * (t / 14.0) ** 1.45
    elif t <= 28:
        cost_all[i] = 2800 + 5900 * ((t - 14.0) / 14.0) ** 1.35
    elif t <= 44:
        cost_all[i] = 8700 + 11800 * ((t - 28.0) / 16.0) ** 1.25
    else:
        cost_all[i] = 20500 + 17500 * ((t - 44.0) / 16.0) ** 1.20

ax1_r = ax1.twinx()

l1, = ax1.plot(t_all, q_all, color="#1f4e79", linewidth=1.6, label="Token Quota (%)")
ax1.fill_between(t_all, 0, q_all, color="#1f4e79", alpha=0.08)

l2, = ax1_r.plot(t_all, cost_all / 1000.0, color="#b22222", linestyle="--", linewidth=1.5, label="Cumulative API Burn ($k)")

ax1.axvline(14.0, color="#666666", linestyle=":", linewidth=0.8)
ax1.axvline(28.0, color="#8b0000", linestyle=":", linewidth=0.9)
ax1.axvline(44.0, color="#2e7d32", linestyle=":", linewidth=0.9)

ax1.annotate("Zerg it!\n(h=64)", xy=(14.0, 5), xytext=(1.2, 26),
             fontsize=6.8, color="#222222", zorder=10,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#cccccc", alpha=0.95, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#444444", lw=0.8))

ax1.annotate("Claude Fired\n($8.7k spend)", xy=(28.0, 6), xytext=(15.0, 44),
             fontsize=6.8, color="#8b0000", fontweight="bold", zorder=10,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#fff8f8", edgecolor="#d9a0a0", alpha=0.95, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#8b0000", lw=0.8))

ax1.annotate("Tibo Refill\n(h=128 Max)", xy=(44.0, 100), xytext=(30.2, 86),
             fontsize=6.6, color="#1b5e20", fontweight="bold", zorder=10,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#f4fbf4", edgecolor="#a3cfa5", alpha=0.96, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#1b5e20", lw=0.8))

ax1.set_xlim(0, 62)
ax1.set_ylim(0, 130)
ax1_r.set_ylim(0, 48)
ax1.set_xlabel("Continuous Livestream Hours (Illustrative)")
ax1.set_ylabel("Remaining Token Quota (%)", color="#1f4e79")
ax1_r.set_ylabel("Cumulative Burn ($k USD)", color="#b22222")
ax1.set_title("(a) Swarm Quota Collapse & Tibo Injection Dynamics", pad=6, fontweight="bold")
ax1.grid(True, linestyle="--", linewidth=0.4, alpha=0.45)
ax1.spines["top"].set_visible(False)
ax1_r.spines["top"].set_visible(False)

lines = [l1, l2]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc="upper center", ncol=2, frameon=True,
           facecolor="white", edgecolor="#cccccc", framealpha=0.96,
           fontsize=6.6, handlelength=1.5, columnspacing=0.8, borderpad=0.35)

# ==========================================
# Panel (b): Log-scale Development Time Comparison
# ==========================================
categories = [
    "Solo Indie Dev\n(Baseline)",
    "Single-Agent\nVibe Coding",
    "Juicer Swarm\n(h=128, Ours)"
]
minutes = [365 * 24 * 60, 240, 20]
colors = ["#6c757d", "#4a86b8", "#c0392b"]

bars = ax2.bar(categories, minutes, width=0.50, color=colors, edgecolor="#222222", linewidth=0.7, zorder=3)
ax2.set_yscale("log")
ax2.set_ylim(5, 6.5e6)
ax2.set_ylabel("Prototype Dev Time (Minutes, Log Scale)")
ax2.set_title("(b) Indie Game Prototype Speed Comparison", pad=6, fontweight="bold")
ax2.grid(True, axis="y", which="major", linestyle="--", linewidth=0.4, alpha=0.5, zorder=0)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

val_labels = ["~1 Year\n(525,600 m)", "~4 Hours\n(240 m)", "15–20 Min\n(20 m)"]
for bar, lbl in zip(bars, val_labels):
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2, h * 1.42, lbl,
             ha="center", va="bottom", fontsize=7.2, fontweight="bold" if "20 m" in lbl else "normal")

ax2.annotate("26,280× Speedup\n(+ Instant Reddit Drama)",
             xy=(2, 130), xytext=(1.0, 2.2e4),
             fontsize=6.9, fontweight="bold", color="#b22222", ha="center",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#fff5f5", edgecolor="#c0392b", lw=0.7),
             arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0, connectionstyle="arc3,rad=-0.2"))

plt.tight_layout(w_pad=1.9)
svg_path = os.path.join(assets_dir, "fig2_benchmarks.svg")
png_path = os.path.join(assets_dir, "fig2_benchmarks.png")
fig.savefig(svg_path, format="svg", bbox_inches="tight")
fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("Saved:", svg_path, "and", png_path)
