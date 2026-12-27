import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch

out_dir = r"C:\Users\stanley\.gemini\antigravity\scratch\token-is-all-you-need"
os.makedirs(out_dir, exist_ok=True)

# Register Source Han Serif TC + Times New Roman for crisp academic CJK/Latin typography
font_paths = [
    r"C:\Windows\Fonts\SourceHanSerifTC-Regular.otf",
    r"C:\Windows\Fonts\SourceHanSerifTC-Bold.otf",
    r"C:\Windows\Fonts\times.ttf",
    r"C:\Windows\Fonts\timesbd.ttf",
]
for fp in font_paths:
    if os.path.exists(fp):
        fm.fontManager.addfont(fp)

plt.rcParams.update({
    "font.family": ["Times New Roman", "Source Han Serif TC", "Noto Serif TC", "MingLiU"],
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
    "xtick.color": "#222222",
    "ytick.color": "#222222",
    "text.color": "#111111",
    "axes.labelcolor": "#111111",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "legend.fontsize": 7.5,
    "svg.fonttype": "path",  # Embed glyphs as crisp paths so Chrome renders identically everywhere
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.75), dpi=300)
fig.patch.set_facecolor("white")

# ==========================================
# Panel (a): Sawtooth Token Quota + Cumulative API Spend
# ==========================================
t1 = np.linspace(0, 14, 140)
q1 = np.clip(100 - 0.55 * (t1 ** 2.02), 0, 100)  # Fast collapse to 0 at t=14

t2 = np.linspace(14.01, 28, 140)
q2 = np.clip(100 - 0.62 * ((t2 - 14) ** 1.98), 0, 100)  # Collapse after first Zerg wave

t3 = np.linspace(28.01, 44, 160)
q3 = np.clip(100 - 0.42 * ((t3 - 28) ** 1.95), 0, 100)  # Collapse during UE5 migration

t4 = np.linspace(44.01, 60, 160)
q4 = np.clip(100 - 0.35 * ((t4 - 44) ** 1.92), 18, 100) # Tibo Maxed Out

t_all = np.concatenate([t1, t2, t3, t4])
q_all = np.concatenate([q1, q2, q3, q4])

# Cumulative API spend (USD) - hits ~$8,700 around t=30 before provider handover & Tibo credits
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

l1, = ax1.plot(t_all, q_all, color="#1f4e79", linewidth=1.6, label="剩餘 Token 額度 (%)")
ax1.fill_between(t_all, 0, q_all, color="#1f4e79", alpha=0.08)

l2, = ax1_r.plot(t_all, cost_all / 1000.0, color="#b22222", linestyle="--", linewidth=1.5, label="累計消耗等值 API ($k USD)")

# Mark key events
ax1.axvline(14.0, color="#666666", linestyle=":", linewidth=0.8)
ax1.axvline(28.0, color="#8b0000", linestyle=":", linewidth=0.9)
ax1.axvline(44.0, color="#2e7d32", linestyle=":", linewidth=0.9)

ax1.annotate("Zerg it!\n(h=64)", xy=(14.0, 5), xytext=(1.5, 26),
             fontsize=6.8, color="#222222",
             bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#cccccc", alpha=0.92, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#444444", lw=0.8))

ax1.annotate("Claude 解僱\n($8.7k)", xy=(28.0, 6), xytext=(15.5, 44),
             fontsize=6.8, color="#8b0000", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.2", facecolor="#fff8f8", edgecolor="#d9a0a0", alpha=0.94, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#8b0000", lw=0.8))

ax1.annotate("Tibo 滿額灌注\n(h=128)", xy=(44.0, 99), xytext=(46.2, 100),
             fontsize=6.8, color="#1b5e20", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.2", facecolor="#f4fbf4", edgecolor="#a3cfa5", alpha=0.94, lw=0.6),
             arrowprops=dict(arrowstyle="->", color="#1b5e20", lw=0.8))

ax1.set_xlim(0, 62)
ax1.set_ylim(0, 128)
ax1_r.set_ylim(0, 48)
ax1.set_xlabel("連續直播開發時數 (Hours)")
ax1.set_ylabel("剩餘 Token 配額 (%)", color="#1f4e79")
ax1_r.set_ylabel("累計消耗 ($k USD)", color="#b22222")
ax1.set_title("(a) 蜂群 Token 崩潰與 Tibo 額度調度動態", pad=6, fontweight="bold")
ax1.grid(True, linestyle="--", linewidth=0.4, alpha=0.45)
ax1.spines["top"].set_visible(False)
ax1_r.spines["top"].set_visible(False)

lines = [l1, l2]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc="upper center", ncol=2, frameon=True,
           facecolor="white", edgecolor="#cccccc", framealpha=0.95,
           fontsize=6.8, handlelength=1.6, columnspacing=0.9, borderpad=0.35)

# ==========================================
# Panel (b): Log-scale Development Time Comparison
# ==========================================
categories = [
    "獨立開發者\n(Solo Dev)",
    "單代理\nVibe Coding",
    "Juicer Swarm\n(h=128, Ours)"
]
minutes = [365 * 24 * 60, 240, 20]  # 525,600 min vs 240 min vs 20 min
colors = ["#6c757d", "#4a86b8", "#c0392b"]

bars = ax2.bar(categories, minutes, width=0.52, color=colors, edgecolor="#222222", linewidth=0.7, zorder=3)
ax2.set_yscale("log")
ax2.set_ylim(5, 5.5e6)
ax2.set_ylabel("遊戲原型產出耗時（分鐘，對數尺度）")
ax2.set_title("(b) 獨立遊戲原型開發速度比較", pad=6, fontweight="bold")
ax2.grid(True, axis="y", which="major", linestyle="--", linewidth=0.4, alpha=0.5, zorder=0)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

# Value annotations above bars
val_labels = ["≈ 1 年\n(525,600 m)", "≈ 4 小時\n(240 m)", "15–20 分鐘\n(20 m)"]
for bar, lbl in zip(bars, val_labels):
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2, h * 1.38, lbl,
             ha="center", va="bottom", fontsize=7.2, fontweight="bold" if "20 m" in lbl else "normal")

# Speedup bracket arrow between Solo Dev and Ours
ax2.annotate("26,280× 加速\n(附帶 Reddit 炎上)",
             xy=(2, 120), xytext=(0.95, 1.8e4),
             fontsize=7.0, fontweight="bold", color="#b22222", ha="center",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#fff5f5", edgecolor="#c0392b", lw=0.7),
             arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0, connectionstyle="arc3,rad=-0.2"))

plt.tight_layout(w_pad=2.0)
svg_path = os.path.join(out_dir, "fig2_benchmarks.svg")
png_path = os.path.join(out_dir, "fig2_benchmarks.png")
fig.savefig(svg_path, format="svg", bbox_inches="tight")
fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("Saved:", svg_path)
