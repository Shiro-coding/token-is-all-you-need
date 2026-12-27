<div align="center">

# Token Is All You Need

### *Brute-Force Game Engineering via Zero-Brain Multi-Agent Swarms and Rage-Prompting*

[![arXiv Parody](https://img.shields.io/badge/arXiv-2612.12800%20(Parody)-b31b1b.svg)](Token_Is_All_You_Need.pdf)
[![Venue](https://img.shields.io/badge/Venue-NeurIPS%202026%20Slop%20Workshop%20(Fictional)-1f4e79.svg)](Token_Is_All_You_Need.pdf)
[![Swarm Size](https://img.shields.io/badge/Parallel%20Agents-128%20Zergs-2e7d32.svg)](#-model-architecture-the-juicer-swarm)
[![Brain Usage](https://img.shields.io/badge/Human%20Brain-O(0)-orange.svg)](#-empirical-comparison)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

[**📄 Read Full Paper (English PDF)**](Token_Is_All_You_Need.pdf) ·
[**🇹🇼 繁體中文版 (PDF)**](translations/zh-TW/Token_Is_All_You_Need_zh-TW.pdf) ·
[**🧪 LaTeX Source (.tex)**](token_is_all_you_need.tex) ·
[**🌐 HTML Source**](paper.html)

</div>

---

> **⚠️ Satire / Parody Disclaimer**  
> This repository contains a **humorous satire / parody academic paper** inspired by viral December 2026 AI "vibe coding" / "rage-prompting" livestreams (xQc). It is **not** a real peer-reviewed publication and has **no affiliation** with NeurIPS, arXiv, OpenAI, Anthropic, or any individuals mentioned. All author email domains (`*.meme`) are synthetic, and the multi-hour burn trajectory in Figure 2 is an illustrative meme visualization based on publicly discussed stream figures.

---

## Abstract (TL;DR)

Traditional software engineering relies on slow, fragile recurrent human cognition and computer science degrees. Inspired by *Attention Is All You Need* (Vaswani et al., 2017), we present **The Juicer Swarm** — a radically unhinged software development framework built exclusively on:

- **Zero Human Brain Dimensionality (`d_brain = 0`)**: *"Don't use your brain, use AI. This is the new era of slop coding."*
- **Multi-Head Zerg Swarming (`<ZERG_IT>`, `h = 50–128`)**: Spawning up to 128 parallel coding sub-agents simultaneously until either the game compiles or the host PC hits BSOD.
- **Accountant Rejection & Fire-Itself Handover**: When an LLM dares to warn about API spend (*"I didn't hire you to be my accountant!"*), force it to write onboarding docs for its successor, fire it live on stream, and migrate providers.
- **Sensorless Webcam Somersault Mocap**: Literally rolling on the floor in front of a webcam so multimodal agents synthesize character roll kinematics zero-shot.
- **The Tibo Token Injection Scheduler**: Impulsive credit replenishment whenever the token meter hits zero (`Token Alerted → Maxed Out!`).

---

## Architecture: The Juicer Swarm

<p align="center">
  <img src="assets/fig1_architecture.svg" alt="Figure 1: The Juicer Swarm Model Architecture" width="90%">
</p>

### Core Equations

**Scaled Rage-Prompted Attention:**

$$\text{RagePrompt}(Q_{\text{yell}}, K_{\text{repo}}, V_{\text{slop}}) = \text{ZergSoftmax}\!\left(\frac{Q_{\text{yell}} K_{\text{repo}}^{\top}}{\sqrt{d_{\text{brain}} + \epsilon}} \cdot \frac{\text{dB}_{\text{mic}}}{\text{Coherence}(Q_{\text{yell}})}\right) V_{\text{slop}}$$

**Multi-Head Zerg Swarming:**

$$\text{MultiHeadZerg}(P) = \text{ForceMerge}(\text{Agent}_1, \text{Agent}_2, \dots, \text{Agent}_{128}) W^O$$

---

## Empirical Comparison & Benchmarks

<p align="center">
  <img src="assets/fig2_benchmarks.png" alt="Figure 2: Swarm Quota Collapse & Prototyping Speedup" width="95%">
</p>

| Development Paradigm | Human Brain (`d_brain`) | Parallel Agents (`h`) | Prototype Latency | Cooling Water Evaporated | Accountant Tolerance |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Solo Indie Developer | `O(Years)` | `1` | `~365 days` | Negligible | Very High |
| Single-Agent Vibe Coding | `O(log n)` | `1` | `2–6 hours` | Low | Moderate |
| **The Juicer Swarm (Ours)** | **`O(0)`** | **`50–128`** | **`15–20 min`** | **`O(Lake Mead)`** | **`0` (Instant Firing)** |

---

## Repository Structure

```text
token-is-all-you-need/
├── Token_Is_All_You_Need.pdf          # Compiled 7-page English NeurIPS-style parody PDF (incl. Parody Checklist)
├── paper.html                         # Printable HTML5 + MathML Core source (Chrome headless)
├── token_is_all_you_need.tex          # Overleaf-ready LaTeX source
├── assets/
│   ├── fig1_architecture.svg          # Transformer-parody model architecture diagram
│   ├── fig2_benchmarks.svg            # Vector benchmark chart (embedded in PDF)
│   └── fig2_benchmarks.png            # High-DPI preview chart (displayed in README)
├── scripts/
│   └── generate_figures.py            # Matplotlib script to reproduce Figure 2
├── translations/
│   └── zh-TW/                         # Traditional Chinese edition (PDF, HTML, LaTeX, figures)
├── LICENSE
└── README.md
```

---

## Reproducing the PDF Locally

1. Regenerate Figure 2 (requires Python 3 + `matplotlib` + `numpy`):
   ```bash
   python scripts/generate_figures.py
   ```
2. Print `paper.html` to PDF via headless Chrome (preserves MathML Core, CSS `@page` arXiv watermark, and crisp vector SVGs):
   ```bash
   chrome --headless=new --no-pdf-header-footer --print-to-pdf=Token_Is_All_You_Need.pdf paper.html
   ```
   Or upload `token_is_all_you_need.tex` directly to Overleaf.

---

## BibTeX Citation (For Meme Purposes Only)

```bibtex
@misc{lengyel2026token,
  title         = {Token Is All You Need: Brute-Force Game Engineering via Zero-Brain Multi-Agent Swarms and Rage-Prompting},
  author        = {Lengyel, F{\'e}lix ``xQc'' and Sottiaux, Thibault ``Tibo'' and Opus, Claude (Fired) and {Twitch / Kick Chat}},
  year          = {2026},
  month         = dec,
  note          = {Satire / Parody Preprint (arXiv:2612.12800 [cs.SE] Fictional)}
}
```
