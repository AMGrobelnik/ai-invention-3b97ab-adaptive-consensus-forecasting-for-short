# Adaptive Consensus Forecasting for Short Series with Dynamic Performance

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — This paper introduces a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy time series. The AME dynamically weights simple forecasting agents based on real-time inter-agent consensus and individual performance, demonstrating superior accuracy and robustness (RMSE 2.709 vs. 3.002 for naive persistence) over individual models and static ensembles, particularly on structured synthetic series. It offers a computationally efficient alternative to complex MAS architectures for data-scarce environments.

<details>
<summary>Full hypothesis</summary>

A cooperative multi-agent ensemble, where simple forecasting agents (e.g., varying-window moving averages) adaptively weight their predictions based on real-time consensus and divergence, will achieve superior robustness and accuracy compared to individual simple models or static ensembles, particularly on structured and deterministic short, noisy synthetic time series. While remaining competitive, its performance may be comparable to or slightly surpassed by simpler baselines (e.g., last-value forecast) on purely stochastic series. The adaptive weighting mechanism will specifically leverage an agent's real-time agreement with the ensemble mean—implicitly favoring collective intelligence—and its recent predictive performance to enable this dynamic adaptation, a framework extensible to a broader range of computationally efficient base forecasters.

</details>

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short@main/paper.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/paper_latex)

This repository contains all **11 artifacts** produced across **5 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Evaluate Simple Forecasting Agents on Synthetic Series](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/experiment-1/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[MAS Novelty and Adaptive Forecasting Research](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/research-1/src) | — |
| **[Synthetic Time Series Forecasting Dataset](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1)** | [![dataset](https://img.shields.io/badge/dataset-f59e0b)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/dataset-1/demo/data_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1/src) | — |
| **[Simple Forecasting Agents](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1)</sub> |
| **[Simple Forecasting Agents](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1)</sub> |
| **[Adaptive Multi-Agent Ensemble Forecast](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/experiment-2/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1)</sub> |
| **[Evaluate Adaptive Consensus Ensemble](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/evaluation-1)** | [![evaluation](https://img.shields.io/badge/evaluation-10b981)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/evaluation-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-2/evaluation-1/demo/eval_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/evaluation-1/src) | <sub><i>uses:</i><br/>[experiment‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/experiment-1)</sub> |

## Round 3

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Figure 3 Visual Insights for Time Series Forecasting](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-3/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/research-1/src) | — |
| **[Ensemble Forecast Accuracy and Robustness Evaluation](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1)** | [![evaluation](https://img.shields.io/badge/evaluation-10b981)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-3/evaluation-1/demo/eval_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1/src) | <sub><i>uses:</i><br/>[experiment‑1&nbsp;(R2)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1)<br/>[experiment‑2&nbsp;(R2)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2)</sub> |

## Round 4

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Ensemble Forecasting Reviewer Feedback Integration](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-4/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1/src) | <sub><i>background:</i><br/>[research‑1&nbsp;(R2)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/research-1)</sub> |

## Round 5

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Adaptive Multi-Agent Ensemble Forecasting](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/blob/main/round-5/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1/src) | <sub><i>extends:</i><br/>[research‑1&nbsp;(R4)](https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1)</sub> |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short
cd ai-invention-3b97ab-adaptive-consensus-forecasting-for-short

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
