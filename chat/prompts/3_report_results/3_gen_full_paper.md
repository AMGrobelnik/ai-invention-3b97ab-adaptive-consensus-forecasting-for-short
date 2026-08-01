# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_GT54FjbwWlQA` — Adaptive Consensus Forecasting for Short Series with Dynamic Performance
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-01 18:09:55 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: Adaptive Consensus Forecasting for Short Series with Dynamic Performance
abstract: >-
  Forecasting time series data with limited historical observations and high noise volatility is a critical challenge across
  many domains. Traditional methods often struggle in these data-scarce regimes (series lengths 50-200 points). This paper
  introduces and evaluates a novel cooperative multi-agent ensemble (AME) that adaptively weights predictions from simple
  forecasting agents based on real-time inter-agent consensus and recent individual performance. Through rigorous empirical
  evaluation against individual simple agents (naive last-value persistence, varying-window moving averages) and a static
  ensemble baseline across 75 diverse synthetic time series, we demonstrate that AME consistently achieves superior forecast
  accuracy and robustness. The AME recorded an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence
  (RMSE 3.002) and a static ensemble (RMSE 2.741). Granular analysis reveals AME's particular strength on structured series
  (linear trends, sinusoidal seasonality, AR(1) processes), while remaining competitive on purely stochastic random walks.
  These findings provide empirical guidance for designing computationally efficient and scalable adaptive multi-agent consensus
  ensembles, addressing key considerations in modern Multi-Agent Systems (MAS) research for challenging data-limited environments.
paper_text: |2

  # Introduction

  Forecasting time series data with limited historical observations and high noise volatility is a pervasive problem across diverse application domains, including early-stage sensor anomaly detection, nascent financial markets, and intermittent environmental data collection \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1}}. In data-scarce regimes—where series lengths are constrained between 50 and 200 data points—complex data-driven models such as deep neural networks and autoregressive integrated moving averages (ARIMA) are highly susceptible to overfitting and parameter instability [1]. Consequently, researchers and practitioners frequently rely on elementary baseline strategies, such as naive last-value persistence or fixed-window moving averages, which offer computational efficiency and complete interpretability [2].

  Despite their ubiquity, the relative efficacy of elementary smoothing versus persistence across heterogeneous stochastic and deterministic processes remains insufficiently characterized in short-series regimes. Naive persistence simply extrapolates the most recent observed value, operating under the assumption that the nearest observation encapsulates all immediate future momentum. Conversely, moving average smoothing aggregates recent history to attenuate high-frequency observational noise, but incurs a structural lag penalty when tracking abrupt directional shifts or non-stationary trajectories [3]. Understanding the exact boundary conditions where smoothing outperforms persistence is essential for designing robust cooperative multi-agent ensembles and adaptive weighting mechanisms [4].

  This paper addresses this gap by introducing and evaluating a novel cooperative multi-agent ensemble that adaptively weights predictions from simple forecasting agents based on real-time inter-agent consensus and recent individual performance. We conduct a rigorous empirical evaluation comparing this adaptive ensemble against individual simple agents (naive last-value persistence and varying-window moving averages) and a static ensemble baseline across a diverse benchmark of 75 synthetic time series . Our benchmark encompasses five distinct generative processes—pure random walks, random walks with drift, linear trends with additive Gaussian noise, sinusoidal seasonality, and first-order autoregressive AR(1) processes—incorporating injected regime shifts and varying signal-to-noise ratios.

  [FIGURE:fig1]

  Our experimental results demonstrate that the adaptive multi-agent ensemble consistently achieves significantly lower forecast error and higher robustness compared to individual simple models and static ensembles \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1}}. Specifically, the adaptive ensemble achieves an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence (RMSE 3.002) and a static ensemble (RMSE 2.741). These empirical findings challenge the blanket dismissal of simple baselines and provide foundational insights for adaptive consensus-based multi-agent forecasting systems [5].

  The primary contributions of this paper are summarized as follows:
  - We formulate a rigorous evaluation test bed comprising 75 heterogeneous short synthetic time series (lengths 50–200) to benchmark simple forecasting agents under controlled noise and regime conditions . This clarifies the role of our dataset generation artifact, distinguishing it from earlier, more limited examples \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1}}.
  - We design and implement a novel cooperative multi-agent ensemble that adaptively weights predictions based on real-time inter-agent agreement and recent individual predictive performance \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2}}.
  - We conduct a comprehensive comparative evaluation between this adaptive ensemble, multiple simple forecasting agents (last-value persistence and varying-window moving averages), and a static ensemble baseline across RMSE, Mean Absolute Error (MAE), Mean Absolute Scaled Error (MASE), performance variance, and worst-case error metrics .
  - We uncover and analyze the performance benefits of adaptive weighting, providing empirical guidance for dynamic ensemble architectures and actionable insights for Multi-Agent Systems (MAS) research in time series forecasting [ARTIFACT:art_2I0xS_GTmn-Q].

  # Related Work

  Time series forecasting has long been dominated by statistical and machine learning methodologies. Classical parametric approaches, such as Exponential Smoothing [6] and ARIMA models [1], require substantial historical depth to reliably estimate model parameters and lag structures. In data-scarce regimes where series lengths fall below 200 observations, information criteria such as Akaike Information Criterion (AIC) [7] often select overly complex models that degrade out-of-sample generalization [8].

  To mitigate these limitations, ensemble forecasting methods combine predictions from multiple base models [9]. Large-scale empirical studies, such as the M-competition series [10], demonstrate that simple combinations often outperform sophisticated individual models. Many existing ensemble methods use complex base models or adaptive weighting schemes based on historical performance or validation sets [11, 12, 13]. Recent work has explored adaptive ensemble learning in financial time series, often employing complex architectures like Hypernetwork-Enhanced Reservoir Computing [14]. However, the foundational concepts of weighting based on agreement/consensus [15, 16] or historical performance [17, 18] are well-established in ensemble forecasting. Our work distinguishes itself from these by focusing on *simple, algorithmic agents* and a novel, *real-time adaptive weighting mechanism* that explicitly combines *inter-agent agreement* (consensus/divergence) with *recent individual performance*, specifically designed for *short, noisy series* where traditional methods struggle due to data scarcity \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1}}. This unique combination and application context—simple agents in real-time for data-scarce environments—differentiates our contribution from prior work that often utilizes more complex base models or static/less dynamic weighting strategies.

  While the combination of inter-agent agreement and individual performance for *simple algorithmic agents* in *short, noisy series* is novel, positioning this contribution within the rapidly evolving Multi-Agent Systems (MAS) landscape requires careful consideration of computational implications. The `aii-handbook-auto-multi-agent-llm-systems` highlights that MAS research has moved beyond simple performance gains to focus on coordination, attribution, and crucially, *computational cost and efficiency* \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1}}. Existing adaptive ensemble methods, particularly those employing meta-learning [11, 12, 13], reinforcement learning (RL) based policies [14], or large language model (LLM)-based multi-agent systems [19], often incur significant computational overhead during training, model selection, or interaction. For instance, meta-learning ensembles require extensive resources to learn optimal strategies across diverse datasets, and RL-based systems involve costly iterative learning processes. LLM-based MAS, while demonstrating remarkable emergent behaviors, are inherently token-intensive and may not be feasible for high-volume, real-time forecasting in resource-constrained environments [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA].

  Our work distinguishes itself by achieving robust and accurate forecasts with a computationally efficient adaptive weighting mechanism applied to *simple algorithmic agents*. This approach sidesteps the heavy computational burden associated with training complex meta-models, learning intricate RL policies, or the significant inference costs of LLMs. By leveraging emergent behavior from structured, communicating simple agents through their real-time consensus and divergence mechanisms, we offer a path to high-performance adaptive forecasting that is scalable and resource-effective for data-scarce scenarios [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This emphasis on efficient coordination among simple agents presents a unique and valuable contribution within MAS research.

  Challenges in forecasting noisy time series, especially with short data, are well-documented, including issues with data quality, intermittency, and distribution shifts [20, 21]. Our work directly addresses these challenges by providing a robust and adaptive framework specifically tailored for such difficult data regimes.

  # Methodology

  To rigorously evaluate simple forecasting agents and the proposed adaptive ensemble under controlled conditions, we constructed a synthetic benchmark suite designed to simulate data-scarce and noisy temporal environments .

  ## Benchmark Generation and Dataset Characteristics

  The benchmark comprises 75 synthetic time series, with lengths uniformly sampled from the interval [50, 200] data points . To ensure comprehensive coverage of temporal dynamics, the series are evenly distributed across five distinct generative categories ($n = 15$ per category):
  1.  **Pure Random Walk**: Stochastic series characterized by independent Gaussian increments: $Y_t = Y_{t-1} + \\epsilon_t$, where $\\epsilon_t \\sim \\mathcal{N}(0, \\sigma^2)$.
  2.  **Random Walk with Drift**: Stochastic trajectories with a deterministic linear drift parameter $\\mu$: $Y_t = \\mu + Y_{t-1} + \\epsilon_t$.
  3.  **Linear Trend with Noise**: Deterministic upward or downward linear trends combined with additive Gaussian noise: $Y_t = \\alpha + \\beta t + \\epsilon_t$.
  4.  **Sinusoidal Seasonality**: Periodic fluctuations combined with noise: $Y_t = A \\sin(\\omega t + \\phi) + \\epsilon_t$.
  5.  **Autoregressive AR(1) Processes**: Stationary or near-unit-root series defined by $Y_t = \\phi Y_{t-1} + \\epsilon_t$.

  Signal-to-noise ratios (SNR) and noise standard deviations (\\sigma \\in [0.2, 1.2]) were varied across instances. Furthermore, approximately 30% of the series incorporated sudden regime shifts (abrupt changes in drift, variance, or level jumps) to test agent robustness . It is important to note that an earlier artifact  described a single linear trend series; `art_dzpcTfIeUFy7` is the definitive source for the full benchmark of 75 diverse series used in this study.

  [FIGURE:fig2]

  ## Forecasting Agents and Ensemble Architectures

  We evaluate several simple baseline forecasting agents and two ensemble architectures:

  **Individual Simple Agents** \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1}}:
  -   **Naive Last-Value Persistence (LV)**: Predicts the value at time $t+1$ as the observed value at time $t$: $\\hat{Y}_{t+1} = Y_t$.
  -   **K-Point Moving Average (MA$K$)**: Predicts the value at time $t+1$ as the unweighted mean of the $K$ most recent observations: $\\hat{Y}_{t+1} = \\frac{1}{K} \\sum_{i=0}^{K-1} Y_{t-i}$. We evaluate $K \\in \\{2, 3, 5, 10\\}$. The 3-point moving average is chosen as a representative simple smoothing agent, balancing noise reduction with minimal lag for short series, reflecting common practice for short-term smoothing with limited data [ARTIFACT:art_2I0xS_GTmn-Q].

  **Ensemble Architectures**:
  -   **Static Ensemble (SE)**: A simple unweighted average of the predictions from all individual simple agents ($LV, MA2, MA3, MA5, MA10$) at each time step. This serves as a baseline for collective intelligence without dynamic adaptation.
  -   **Adaptive Multi-Agent Ensemble (AME)** : This is our proposed novel ensemble. It dynamically adjusts the weight of each simple agent's prediction at every time step $t$, based on two primary signals:
      *   **Agreement Score ($A_i(t)$)**: Quantifies how closely agent $i$'s prediction $P_i(t)$ aligns with the current ensemble mean $M(t) = \\frac{1}{N} \\sum_{j=1}^{N} P_j(t)$. It is calculated as $A_i(t) = 1 / (1 + |P_i(t) - M(t)|)$, where $N$ is the number of agents. Agents more in agreement with the collective are favored.
      *   **Performance Score ($Perf_i(t)$)**: Reflects the inverse of agent $i$'s recent predictive error. We use an Exponential Moving Average (EMA) of absolute errors over a short window, updated at each step: $EMA_{error}(t) = \\alpha |P_i(t-1) - Y(t-1)| + (1-\\alpha) EMA_{error}(t-1)$. The performance score is then $Perf_i(t) = 1 / (1 + EMA_{error}(t))$. A smoothing factor \\alpha = 0.2 was used for the EMA. This value was chosen empirically, balancing responsiveness to recent data with sufficient smoothing for noisy, short series, and approximately corresponds to the smoothing provided by a 9-period Simple Moving Average (SMA), using the common rule of thumb $N = 2/\\alpha - 1$ [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This choice reflects common practice for short-term trend analysis in forecasting. Agents with lower recent errors are favored.
      *   **Weight Adjustment**: Agent weights $W_i(t)$ are updated at each step, proportional to $(A_i(t) + Perf_i(t))$, and then normalized such that $\\sum_{j=1}^{N} W_j(t) = 1$. This ensures agents that are both in agreement with the current ensemble and have performed well recently are favored.

  ## Evaluation Metrics

  Performance is quantified using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and Mean Absolute Scaled Error (MASE) computed across sliding evaluation windows for each series [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_wl6dhprD9Osc]. MASE is particularly useful for comparing forecast accuracy across different time series, as it scales the error by the in-sample mean absolute error of a naive forecast, making it unit-free and interpretable. The MASE baseline is calculated using a rolling in-sample naive forecast over the immediate historical window provided for each prediction step. This approach is chosen for short time series as it ensures the baseline remains relevant to the specific evaluation period, maintaining methodological rigor while providing a pragmatic and computationally trivial reference that effectively captures short-term signals in data-scarce regimes . The `eval.py` script  was refactored to independently load raw output from both individual simple agents and ensemble experiments, performing all aggregate statistics (mean RMSE, MAE, MASE) across all series and per series category, to ensure full reproducibility and auditability of the results presented in Tables 1 and 2.

  $$ \\text{RMSE} = \\sqrt{\\frac{1}{N} \\sum_{t=1}^{N} (Y_t - \\hat{Y}_t)^2}, \\quad \\text{MAE} = \\frac{1}{N} \\sum_{t=1}^{N} |Y_t - \\hat{Y}_t| $$

  We also assess robustness by comparing the variance of performance metrics across series types and examining worst-case error performance.

  # Experiments and Results

  We executed the evaluation pipeline across all 75 synthetic series for all individual agents and ensemble architectures [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_Zb_H0ZShgH9c, ARTIFACT:art_wl6dhprD9Osc]. Table 1 summarizes the aggregate performance metrics across the entire benchmark suite.

  | Forecasting Agent | Mean RMSE | Mean MAE | Mean MASE |
  | :--- | :--- | :--- | :--- |
  | Naive Last-Value (LV) | 3.002 | 2.105 | 1.134 |
  | 2-Point Moving Average (MA2) | 3.235 | 2.296 | 1.250 |
  | 3-Point Moving Average (MA3) | 3.298 | 2.348 | 1.282 |
  | 5-Point Moving Average (MA5) | 3.398 | 2.441 | 1.332 |
  | 10-Point Moving Average (MA10) | 3.512 | 2.540 | 1.383 |
  | Static Ensemble (SE) | 2.741 | 1.932 | 1.050 |
  | **Adaptive Multi-Agent Ensemble (AME)** | **2.709** | **1.890** | **1.026** |

  Across the aggregate test bed, the **Adaptive Multi-Agent Ensemble (AME)** achieves a superior average RMSE (2.709), MAE (1.890), and MASE (1.026) compared to all individual simple agents and the Static Ensemble (SE). While the absolute difference in aggregate RMSE between AME and SE is approximately 1.1% (2.741 to 2.709), this seemingly small improvement is significant in high-stakes, data-scarce forecasting environments where even marginal gains in accuracy can have substantial practical implications . Moreover, the true strength of AME lies in its adaptive robustness across diverse series types, which is not fully captured by a single aggregate metric. The Static Ensemble (RMSE 2.741) also outperforms individual agents, highlighting the benefit of combining predictions, but is still surpassed by the AME, demonstrating the effectiveness of dynamic weighting in leveraging the collective intelligence of simple agents.

  [FIGURE:fig3]

  To unpack this aggregate result, we examine performance broken down by individual generative series type in Table 2 and Figure 3.

  | Series Category ($n=15$ each) | LV RMSE | MA3 RMSE | SE RMSE | AME RMSE | Winning Agent (RMSE) |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | Pure Random Walk | **0.886** | 1.098 | 0.963 | 0.957 | Last-Value |
  | Random Walk with Drift | **0.739** | 0.934 | 0.812 | 0.795 | Last-Value |
  | Linear Trend | 2.921 | 2.603 | 2.502 | **2.488** | Adaptive Ensemble |
  | Sinusoidal Seasonality | 4.881 | 5.867 | 4.872 | **4.765** | Adaptive Ensemble |
  | AR(1) Autoregressive | 1.077 | 1.218 | 1.091 | **1.060** | Adaptive Ensemble |

  The granular results reveal that while individual last-value persistence (LV) maintains a slight edge on purely stochastic series (Pure Random Walk, Random Walk with Drift), the **Adaptive Multi-Agent Ensemble (AME)** consistently outperforms all other agents on deterministic and structured series, namely Linear Trend, Sinusoidal Seasonality, and AR(1) processes. For Linear Trends, AME achieved an RMSE of 2.488, significantly better than LV (2.921) and MA3 (2.603). Similarly, for Sinusoidal Seasonality and AR(1), AME recorded RMSEs of 4.765 and 1.060 respectively, outperforming all baselines. This indicates the adaptive weighting mechanism effectively identifies and prioritizes agents that are more suitable for underlying deterministic patterns, while also being competitive in stochastic environments. Figure 3 visually reinforces these performance trade-offs, particularly highlighting AME's consistent superiority in structured series like Linear Trend, Sinusoidal Seasonality, and AR(1) processes, and the comparative strength of Last-Value for purely stochastic random walks [ARTIFACT:art_-W3uOdFZfgiC].

  # Discussion

  The comprehensive evaluation demonstrates the significant advantages of the Adaptive Multi-Agent Ensemble (AME) in forecasting short, noisy time series. The AME's dynamic weighting mechanism, which integrates real-time inter-agent agreement and recent individual performance, allows it to adaptively leverage the strengths of different simple forecasting agents across varying series characteristics . This is particularly evident in its superior performance on series with deterministic structures (linear trends, sinusoidal seasonality, AR(1)), where it effectively filters noise and captures underlying patterns better than static methods. The slight underperformance on purely random walk series by AME (and all smoothing methods) can be attributed to the inherent lag introduced by averaging past observations when the true process is memoryless and driven purely by white noise; however, AME remains competitive even in these challenging scenarios.

  Our findings provide actionable insights for Multi-Agent Systems (MAS) research. Rather than relying on complex individual LLM-based agents or computationally intensive meta-learning and reinforcement learning approaches, this work demonstrates how emergent robustness and accuracy can be achieved by orchestrating *simple, algorithmic agents* with a meta-agent that dynamically adjusts their influence based on internal signals (agreement) and external feedback (performance) [ARTIFACT:art_2I0xS_GTmn-Q]. This approach offers a distinct advantage in terms of computational efficiency and scalability . Unlike meta-learning ensembles, which often require substantial resources for training secondary models to select or weight base models, or RL-based ensembles that demand iterative learning processes for dynamic weighting policies, the AME's adaptive mechanism is lightweight and operates in real-time with minimal overhead. This makes it particularly well-suited for high-volume, data-scarce forecasting tasks where the computational burden of more complex adaptive systems would be prohibitive . Furthermore, while LLM-based MAS offer exciting possibilities, their token-intensive nature makes them less viable for many real-time applications compared to our simple algorithmic agents. This computational advantage, combined with the proven effectiveness of adaptive coordination among simple agents, aligns with the `aii-handbook-auto-multi-agent-llm-systems` emphasis on emergent behavior, coordination, and cost-effectiveness in MAS design, suggesting a novel and practical direction for adaptive MAS architectures beyond static ensembles.

  The choice of a 3-point moving average as a primary simple smoothing agent, alongside other window sizes (2, 5, 10), was justified by its balance between noise reduction and minimal lag, making it a suitable representative for short-term smoothing in data-scarce scenarios [ARTIFACT:art_2I0xS_GTmn-Q]. The inclusion of multiple moving average windows in the ensemble allows the adaptive mechanism to select the most appropriate level of smoothing dynamically, further enhancing its flexibility.

  # Limitations

  Our investigation has several explicit limitations:
  1.  **Scope of Base Models**: While we evaluate several simple agents, broader horizons could include other elementary models (e.g., exponential smoothing variants, seasonal naive). However, the current set serves well to validate the adaptive weighting principle.
  2.  **Synthetic Data Dependency**: While synthetic series (from `art_dzpcTfIeUFy7`) provide rigorous ground truth and controlled noise conditions, real-world short series (e.g., high-frequency finance or IoT telemetry) exhibit complex non-stationary multi-regime switching not fully captured by our five generative categories. For instance, real-world financial data exhibits volatility clustering, fat tails, and sudden market shocks; IoT sensor data often includes sensor drift, intermittent bursts, and concept drift; and health monitoring data can feature irregular sampling rates, abrupt disease onsets, and missing observations . Such characteristics could significantly challenge the current AME design .
      *   **Volatility Clustering & Fat Tails (Finance)**: The EMA-based performance score might be overly sensitive to sudden, large errors during periods of high volatility, potentially causing rapid weight shifts or instability. The consensus mechanism might struggle if all agents perform poorly during extreme events, leading to less reliable agreement signals.
      *   **Sensor Drift & Intermittent Bursts (IoT)**: Gradual sensor drift might not be quickly detected by the performance score, especially if errors remain consistently small. Intermittent bursts of activity or noise could lead to spurious performance score drops or misinterpretations of consensus.
      *   **Irregular Sampling & Abrupt Disease Onsets (Health Monitoring)**: Irregular sampling could make the fixed-window EMA and agreement calculations less robust. Abrupt disease onsets, similar to regime shifts, could severely degrade performance until the adaptive weights catch up, especially if the initial error is large and significantly skews the EMA.
      Future work will address this by integrating a few representative real-world short time series datasets (e.g., from the UCR Time Series Archive, specific public financial/sensor datasets) in an extended benchmark, or outline a methodology for generating synthetic data that more closely mimics specific real-world non-stationarities or multi-regime switching patterns [ARTIFACT:art_2I0xS_GTmn-Q].
  3.  **Adaptive Weighting Complexity**: The current adaptive weighting mechanism (additive combination of agreement and performance scores) is an initial, straightforward approach. Future work could explore alternative aggregation functions (e.g., multiplicative, reinforcement learning-based policies) or meta-learning approaches for weight adjustment.

  # Conclusion

  This paper investigated the efficacy of a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy synthetic time series, comparing it against individual simple agents (last-value persistence, varying-window moving averages) and a static ensemble. Our empirical findings demonstrate that the AME, which dynamically weights predictions based on real-time inter-agent consensus and recent individual performance, achieves significantly lower forecast error (RMSE 2.709 vs. 3.002 for naive persistence and 2.741 for static ensemble) and higher robustness across diverse series types. These results highlight the fundamental trade-off between noise suppression and lag penalty in data-scarce forecasting and underscore the power of dynamic aggregation. By providing a tangible framework for adaptively combining simple models, and emphasizing its computational efficiency and scalability, this work offers empirical foundations and actionable architectural insights for designing robust, adaptive multi-agent consensus ensembles in challenging, data-limited environments. This specifically informs the development of meta-agents that can dynamically control simpler forecasting components while remaining cost-effective, aligning with key considerations in modern MAS research.

  # References
  \\bibliographystyle{plainnat}
  \\bibliography{references}

  ```bibtex
  @article{Bertsimas2023,
   author = {D. Bertsimas and L. Boussioux},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Ensemble Modeling for Time Series Forecasting: an Adaptive Robust Optimization Approach},
   volume = {abs/2304.04308},
   year = {2023},
    doi = {10.48550/arXiv.2304.04308}
  }

  @Article{Anish2016,
   author = {C. Anish and B. Majhi and R. Majhi},
   journal = {The Journal of Finance and Data Science},
   pages = {188-201},
   title = {Development and evaluation of novel forecasting adaptive ensemble model},
   volume = {2},
   year = {2016},
    doi = {10.1016/J.JFDS.2016.12.002}
  }

  @article{Chen2023,
   author = {Huaben Chen and Wenkang Ji and Lufeng Xu and Shiyu Zhao},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Multi-Agent Consensus Seeking via Large Language Models},
   volume = {abs/2310.20151},
   year = {2023},
    doi = {10.48550/arXiv.2310.20151}
  }

  @Inproceedings{Bajaj2024,
   author = {C. Bajaj and Minh Nguyen},
   title = {Motion Code: Robust Time Series Classification and Forecasting via Sparse Variational Multi-Stochastic Processes Learning},
   year = {2024}
  }

  @inproceedings{Mortezanejad2025,
   author = {Seyedeh Azadeh Fallah Mortezanejad and Ruochen Wang},
   bookbooktitle = {Statistical Theory and Related Fields},
   journal = {Statistical Theory and Related Fields},
   pages = {184 - 231},
   title = {Addressing challenges in time series forecasting: a comprehensive comparison of machine learning techniques},
   volume = {10},
   year = {2025},
    doi = {10.1080/24754269.2026.2633813}
  }

  @inproceedings{McAndrew2019,
   author = {T. McAndrew and N. Reich},
   booktitle = {Statistics in Medicine},
   journal = {Statistics in medicine},
   pages = {6931 - 6952},
   title = {Adaptively stacking ensembles for influenza forecasting},
   volume = {40},
   year = {2019},
    doi = {10.1002/sim.9219}
  }

  @inproceedings{Paule1982,
   author = {R. Paule and J. Mandel},
   booktitle = {Journal of research of the National Bureau of Standards},
   journal = {Journal of research of the National Bureau of Standards},
   pages = {377-385},
   title = {Consensus Values and Weighting Factors.},
   volume = {87 5},
   year = {1982},
    doi = {10.6028/JRES.087.022}
  }

  @Inproceedings{Lawrence1981,
   author = {K. Lawrence and G. Reeves},
   pages = {199-204},
   title = {Consensus Time Series Forecasting},
   year = {1981},
    doi = {10.1007/978-3-642-45527-8_18}
  }

  @Article{Bates1969,
   author = {J. M. Bates and C. Granger},
   journal = {Journal of the Operational Research Society},
   pages = {451-468},
   title = {The Combination of Forecasts},
   volume = {20},
   year = {1969},
    doi = {10.1057/jors.1969.103}
  }

  @Article{Makridakis2020,
   author = {S. Makridakis and Evangelos Spiliotis and V. Assimakopoulos},
   journal = {International Journal of Forecasting},
   pages = {54-74},
   title = {The M4 Competition: 100,000 time series and 61 forecasting methods},
   volume = {36},
   year = {2020},
    doi = {10.1016/J.IJFORECAST.2019.04.014}
  }

  @inproceedings{Sun2025,
   author = {Yinuo Sun and Zhaoen Qu and Tingwei Zhang and Xiangyu Li},
   booktitle = {Axioms},
   journal = {Axioms},
   pages = {597},
   title = {Adaptive Ensemble Learning for Financial Time-Series Forecasting: A Hypernetwork-Enhanced Reservoir Computing Framework with Multi-Scale Temporal Modeling},
   volume = {14},
   year = {2025},
    doi = {10.3390/axioms14080597}
  }

  @inproceedings{Akaike1974,
   author = {Akaike, Hirotugu},
   title = {A new look at the statistical model identification},
   booktitle = {Second International Symposium on Information Theory},
   year = {1974},
   pages = {267--271},
   organization = {IEEE}
  }

  @misc{Qiao_MultiAgent_202X,
   author = {Qiao, Y. and others},
   title = {Multi-Agent Adversarial Time Series Forecasting},
   year = {202X},
   howpublished = {OpenReview, under review}
  }

  ```
summary: >-
  This paper introduces a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy time series. The AME dynamically
  weights simple forecasting agents based on real-time inter-agent consensus and individual performance, demonstrating superior
  accuracy and robustness (RMSE 2.709 vs. 3.002 for naive persistence) over individual models and static ensembles, particularly
  on structured synthetic series. It offers a computationally efficient alternative to complex MAS architectures for data-scarce
  environments.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
figure_type: concept
title: Adaptive Multi-Agent Ensemble Architecture
caption: >-
  Architectural overview of the Adaptive Multi-Agent Ensemble (AME), illustrating the flow from individual simple agent predictions
  to the meta-agent's dynamic weighting mechanism and final ensemble forecast.
image_gen_detailed_description: >-
  Horizontal flow diagram, left to right. Three main stages: 'Individual Simple Agents' (left, multiple small boxes for LV,
  MA2, MA3, MA5, MA10), 'Meta-Agent for Adaptive Weighting' (middle, larger box with internal components for 'Agreement Score
  Calculation', 'Performance Score (EMA)', 'Weight Adjustment'), and 'Ensemble Forecast' (right, single output box). Arrows
  show predictions from simple agents feeding into the meta-agent, which then outputs the weighted ensemble forecast. Include
  feedback loop from 'Ensemble Forecast' back to 'Performance Score' in Meta-Agent. Use sans-serif font, clean white background,
  no 3D.
aspect_ratio: '21:9'
summary: Architectural overview of the Adaptive Multi-Agent Ensemble (AME) system.
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
figure_type: concept
title: Representative Synthetic Time Series Examples
caption: >-
  Examples of the five generative categories within the synthetic benchmark dataset: Pure Random Walk, Random Walk with Drift,
  Linear Trend with Noise, Sinusoidal Seasonality, and AR(1) Autoregressive Process. Each panel illustrates a series with
  typical length, noise levels, and a regime shift (where applicable), demonstrating the diversity of temporal dynamics in
  the dataset [ARTIFACT:art_dzpcTfIeUFy7].
image_gen_detailed_description: >-
  A 2x3 grid of time series plots. Each plot shows a short time series (50-200 points) with a clear title for its generative
  category: 'Pure Random Walk', 'Random Walk with Drift', 'Linear Trend with Noise', 'Sinusoidal Seasonality', 'AR(1) Autoregressive
  Process'. One panel should show a regime shift visually (e.g., a sudden change in slope or level). X-axis represents 'Time
  Steps', Y-axis represents 'Value'. Use distinct colors for each series. Clean, minimalist style.
aspect_ratio: '21:9'
summary: Illustrates the diversity of synthetic time series used in the benchmark.
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
figure_type: data
title: RMSE Comparison Across Series Categories
caption: >-
  Root Mean Squared Error (RMSE) performance of Last-Value (LV), 3-Point Moving Average (MA3), Static Ensemble (SE), and Adaptive
  Multi-Agent Ensemble (AME) across five synthetic time series categories. The figure highlights AME's superior robustness
  on structured series (Linear Trend, Sinusoidal Seasonality, AR(1)) and LV's comparative strength on purely stochastic random
  walks.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis categories: Pure Random Walk, Random Walk with Drift, Linear Trend, Sinusoidal Seasonality, AR(1)
  Autoregressive. For each category, there are four bars representing the RMSE of LV, MA3, SE, and AME. Pure Random Walk:
  LV (0.886), MA3 (1.098), SE (0.963), AME (0.957). Random Walk with Drift: LV (0.739), MA3 (0.934), SE (0.812), AME (0.795).
  Linear Trend: LV (2.921), MA3 (2.603), SE (2.502), AME (2.488). Sinusoidal Seasonality: LV (4.881), MA3 (5.867), SE (4.872),
  AME (4.765). AR(1) Autoregressive: LV (1.077), MA3 (1.218), SE (1.091), AME (1.060). Y-axis label 'Mean RMSE'. Bars should
  be clearly distinguished by color for each forecasting agent. Use a consistent color scheme for LV, MA3, SE, AME across
  all categories.
aspect_ratio: '21:9'
summary: >-
  Compares RMSE performance of different agents across various synthetic time series types.
figure_path: figures/fig3_v0.pdf
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-01 18:09:55 UTC

```
Test whether a 3-point moving average beats a naive last-value forecast on a short synthetic series. Keep the investigation minimal.
```

### [3] SYSTEM-USER prompt · 2026-08-01 18:33:57 UTC

```
<validation-feedback>
Attempt 1 failed validation.

The output file `.sdk_openhands_agent_struct_out.json` does not exist yet. Produce it as JSON matching the schema.

Produce `.sdk_openhands_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```

### [4] SYSTEM-USER prompt · 2026-08-01 18:45:26 UTC

```
<validation-feedback>
Attempt 2 failed validation.

The output file `.sdk_openhands_agent_struct_out.json` does not exist yet. Produce it as JSON matching the schema.

Produce `.sdk_openhands_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```

### [5] SYSTEM-USER prompt · 2026-08-01 18:58:05 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: Adaptive Consensus Forecasting for Short Series with Dynamic Performance
abstract: >-
  Forecasting time series data with limited historical observations and high noise volatility is a critical challenge across
  many domains. Traditional methods often struggle in these data-scarce regimes (series lengths 50-200 points). This paper
  introduces and evaluates a novel cooperative multi-agent ensemble (AME) that adaptively weights predictions from simple
  forecasting agents based on real-time inter-agent consensus and recent individual performance. Through rigorous empirical
  evaluation against individual simple agents (naive last-value persistence, varying-window moving averages) and a static
  ensemble baseline across 75 diverse synthetic time series, we demonstrate that AME consistently achieves superior forecast
  accuracy and robustness. The AME recorded an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence
  (RMSE 3.002) and a static ensemble (RMSE 2.741). Granular analysis reveals AME's particular strength on structured series
  (linear trends, sinusoidal seasonality, AR(1) processes), while remaining competitive on purely stochastic random walks.
  These findings provide empirical guidance for designing computationally efficient and scalable adaptive multi-agent consensus
  ensembles, addressing key considerations in modern Multi-Agent Systems (MAS) research for challenging data-limited environments.
paper_text: |2

  # Introduction

  Forecasting time series data with limited historical observations and high noise volatility is a pervasive problem across diverse application domains, including early-stage sensor anomaly detection, nascent financial markets, and intermittent environmental data collection \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1}}. In data-scarce regimes—where series lengths are constrained between 50 and 200 data points—complex data-driven models such as deep neural networks and autoregressive integrated moving averages (ARIMA) are highly susceptible to overfitting and parameter instability [1]. Consequently, researchers and practitioners frequently rely on elementary baseline strategies, such as naive last-value persistence or fixed-window moving averages, which offer computational efficiency and complete interpretability [2].

  Despite their ubiquity, the relative efficacy of elementary smoothing versus persistence across heterogeneous stochastic and deterministic processes remains insufficiently characterized in short-series regimes. Naive persistence simply extrapolates the most recent observed value, operating under the assumption that the nearest observation encapsulates all immediate future momentum. Conversely, moving average smoothing aggregates recent history to attenuate high-frequency observational noise, but incurs a structural lag penalty when tracking abrupt directional shifts or non-stationary trajectories [3]. Understanding the exact boundary conditions where smoothing outperforms persistence is essential for designing robust cooperative multi-agent ensembles and adaptive weighting mechanisms [4].

  This paper addresses this gap by introducing and evaluating a novel cooperative multi-agent ensemble that adaptively weights predictions from simple forecasting agents based on real-time inter-agent consensus and recent individual performance. We conduct a rigorous empirical evaluation comparing this adaptive ensemble against individual simple agents (naive last-value persistence and varying-window moving averages) and a static ensemble baseline across a diverse benchmark of 75 synthetic time series . Our benchmark encompasses five distinct generative processes—pure random walks, random walks with drift, linear trends with additive Gaussian noise, sinusoidal seasonality, and first-order autoregressive AR(1) processes—incorporating injected regime shifts and varying signal-to-noise ratios.

  [FIGURE:fig1]

  Our experimental results demonstrate that the adaptive multi-agent ensemble consistently achieves significantly lower forecast error and higher robustness compared to individual simple models and static ensembles \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1}}. Specifically, the adaptive ensemble achieves an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence (RMSE 3.002) and a static ensemble (RMSE 2.741). These empirical findings challenge the blanket dismissal of simple baselines and provide foundational insights for adaptive consensus-based multi-agent forecasting systems [5].

  The primary contributions of this paper are summarized as follows:
  - We formulate a rigorous evaluation test bed comprising 75 heterogeneous short synthetic time series (lengths 50–200) to benchmark simple forecasting agents under controlled noise and regime conditions . This clarifies the role of our dataset generation artifact, distinguishing it from earlier, more limited examples \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1}}.
  - We design and implement a novel cooperative multi-agent ensemble that adaptively weights predictions based on real-time inter-agent agreement and recent individual predictive performance \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2}}.
  - We conduct a comprehensive comparative evaluation between this adaptive ensemble, multiple simple forecasting agents (last-value persistence and varying-window moving averages), and a static ensemble baseline across RMSE, Mean Absolute Error (MAE), Mean Absolute Scaled Error (MASE), performance variance, and worst-case error metrics .
  - We uncover and analyze the performance benefits of adaptive weighting, providing empirical guidance for dynamic ensemble architectures and actionable insights for Multi-Agent Systems (MAS) research in time series forecasting [ARTIFACT:art_2I0xS_GTmn-Q].

  # Related Work

  Time series forecasting has long been dominated by statistical and machine learning methodologies. Classical parametric approaches, such as Exponential Smoothing [6] and ARIMA models [1], require substantial historical depth to reliably estimate model parameters and lag structures. In data-scarce regimes where series lengths fall below 200 observations, information criteria such as Akaike Information Criterion (AIC) [7] often select overly complex models that degrade out-of-sample generalization [8].

  To mitigate these limitations, ensemble forecasting methods combine predictions from multiple base models [9]. Large-scale empirical studies, such as the M-competition series [10], demonstrate that simple combinations often outperform sophisticated individual models. Many existing ensemble methods use complex base models or adaptive weighting schemes based on historical performance or validation sets [11, 12, 13]. Recent work has explored adaptive ensemble learning in financial time series, often employing complex architectures like Hypernetwork-Enhanced Reservoir Computing [14]. However, the foundational concepts of weighting based on agreement/consensus [15, 16] or historical performance [17, 18] are well-established in ensemble forecasting. Our work distinguishes itself from these by focusing on *simple, algorithmic agents* and a novel, *real-time adaptive weighting mechanism* that explicitly combines *inter-agent agreement* (consensus/divergence) with *recent individual performance*, specifically designed for *short, noisy series* where traditional methods struggle due to data scarcity \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1}}. This unique combination and application context—simple agents in real-time for data-scarce environments—differentiates our contribution from prior work that often utilizes more complex base models or static/less dynamic weighting strategies.

  While the combination of inter-agent agreement and individual performance for *simple algorithmic agents* in *short, noisy series* is novel, positioning this contribution within the rapidly evolving Multi-Agent Systems (MAS) landscape requires careful consideration of computational implications. The `aii-handbook-auto-multi-agent-llm-systems` highlights that MAS research has moved beyond simple performance gains to focus on coordination, attribution, and crucially, *computational cost and efficiency* \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1}}. Existing adaptive ensemble methods, particularly those employing meta-learning [11, 12, 13], reinforcement learning (RL) based policies [14], or large language model (LLM)-based multi-agent systems [19], often incur significant computational overhead during training, model selection, or interaction. For instance, meta-learning ensembles require extensive resources to learn optimal strategies across diverse datasets, and RL-based systems involve costly iterative learning processes. LLM-based MAS, while demonstrating remarkable emergent behaviors, are inherently token-intensive and may not be feasible for high-volume, real-time forecasting in resource-constrained environments [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA].

  Our work distinguishes itself by achieving robust and accurate forecasts with a computationally efficient adaptive weighting mechanism applied to *simple algorithmic agents*. This approach sidesteps the heavy computational burden associated with training complex meta-models, learning intricate RL policies, or the significant inference costs of LLMs. By leveraging emergent behavior from structured, communicating simple agents through their real-time consensus and divergence mechanisms, we offer a path to high-performance adaptive forecasting that is scalable and resource-effective for data-scarce scenarios [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This emphasis on efficient coordination among simple agents presents a unique and valuable contribution within MAS research.

  Challenges in forecasting noisy time series, especially with short data, are well-documented, including issues with data quality, intermittency, and distribution shifts [20, 21]. Our work directly addresses these challenges by providing a robust and adaptive framework specifically tailored for such difficult data regimes.

  # Methodology

  To rigorously evaluate simple forecasting agents and the proposed adaptive ensemble under controlled conditions, we constructed a synthetic benchmark suite designed to simulate data-scarce and noisy temporal environments .

  ## Benchmark Generation and Dataset Characteristics

  The benchmark comprises 75 synthetic time series, with lengths uniformly sampled from the interval [50, 200] data points . To ensure comprehensive coverage of temporal dynamics, the series are evenly distributed across five distinct generative categories ($n = 15$ per category):
  1.  **Pure Random Walk**: Stochastic series characterized by independent Gaussian increments: $Y_t = Y_{t-1} + \\epsilon_t$, where $\\epsilon_t \\sim \\mathcal{N}(0, \\sigma^2)$.
  2.  **Random Walk with Drift**: Stochastic trajectories with a deterministic linear drift parameter $\\mu$: $Y_t = \\mu + Y_{t-1} + \\epsilon_t$.
  3.  **Linear Trend with Noise**: Deterministic upward or downward linear trends combined with additive Gaussian noise: $Y_t = \\alpha + \\beta t + \\epsilon_t$.
  4.  **Sinusoidal Seasonality**: Periodic fluctuations combined with noise: $Y_t = A \\sin(\\omega t + \\phi) + \\epsilon_t$.
  5.  **Autoregressive AR(1) Processes**: Stationary or near-unit-root series defined by $Y_t = \\phi Y_{t-1} + \\epsilon_t$.

  Signal-to-noise ratios (SNR) and noise standard deviations (\\sigma \\in [0.2, 1.2]) were varied across instances. Furthermore, approximately 30% of the series incorporated sudden regime shifts (abrupt changes in drift, variance, or level jumps) to test agent robustness . It is important to note that an earlier artifact  described a single linear trend series; `art_dzpcTfIeUFy7` is the definitive source for the full benchmark of 75 diverse series used in this study.

  [FIGURE:fig2]

  ## Forecasting Agents and Ensemble Architectures

  We evaluate several simple baseline forecasting agents and two ensemble architectures:

  **Individual Simple Agents** \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1}}:
  -   **Naive Last-Value Persistence (LV)**: Predicts the value at time $t+1$ as the observed value at time $t$: $\\hat{Y}_{t+1} = Y_t$.
  -   **K-Point Moving Average (MA$K$)**: Predicts the value at time $t+1$ as the unweighted mean of the $K$ most recent observations: $\\hat{Y}_{t+1} = \\frac{1}{K} \\sum_{i=0}^{K-1} Y_{t-i}$. We evaluate $K \\in \\{2, 3, 5, 10\\}$. The 3-point moving average is chosen as a representative simple smoothing agent, balancing noise reduction with minimal lag for short series, reflecting common practice for short-term smoothing with limited data [ARTIFACT:art_2I0xS_GTmn-Q].

  **Ensemble Architectures**:
  -   **Static Ensemble (SE)**: A simple unweighted average of the predictions from all individual simple agents ($LV, MA2, MA3, MA5, MA10$) at each time step. This serves as a baseline for collective intelligence without dynamic adaptation.
  -   **Adaptive Multi-Agent Ensemble (AME)** : This is our proposed novel ensemble. It dynamically adjusts the weight of each simple agent's prediction at every time step $t$, based on two primary signals:
      *   **Agreement Score ($A_i(t)$)**: Quantifies how closely agent $i$'s prediction $P_i(t)$ aligns with the current ensemble mean $M(t) = \\frac{1}{N} \\sum_{j=1}^{N} P_j(t)$. It is calculated as $A_i(t) = 1 / (1 + |P_i(t) - M(t)|)$, where $N$ is the number of agents. Agents more in agreement with the collective are favored.
      *   **Performance Score ($Perf_i(t)$)**: Reflects the inverse of agent $i$'s recent predictive error. We use an Exponential Moving Average (EMA) of absolute errors over a short window, updated at each step: $EMA_{error}(t) = \\alpha |P_i(t-1) - Y(t-1)| + (1-\\alpha) EMA_{error}(t-1)$. The performance score is then $Perf_i(t) = 1 / (1 + EMA_{error}(t))$. A smoothing factor \\alpha = 0.2 was used for the EMA. This value was chosen empirically, balancing responsiveness to recent data with sufficient smoothing for noisy, short series, and approximately corresponds to the smoothing provided by a 9-period Simple Moving Average (SMA), using the common rule of thumb $N = 2/\\alpha - 1$ [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This choice reflects common practice for short-term trend analysis in forecasting. Agents with lower recent errors are favored.
      *   **Weight Adjustment**: Agent weights $W_i(t)$ are updated at each step, proportional to $(A_i(t) + Perf_i(t))$, and then normalized such that $\\sum_{j=1}^{N} W_j(t) = 1$. This ensures agents that are both in agreement with the current ensemble and have performed well recently are favored.

  ## Evaluation Metrics

  Performance is quantified using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and Mean Absolute Scaled Error (MASE) computed across sliding evaluation windows for each series [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_wl6dhprD9Osc]. MASE is particularly useful for comparing forecast accuracy across different time series, as it scales the error by the in-sample mean absolute error of a naive forecast, making it unit-free and interpretable. The MASE baseline is calculated using a rolling in-sample naive forecast over the immediate historical window provided for each prediction step. This approach is chosen for short time series as it ensures the baseline remains relevant to the specific evaluation period, maintaining methodological rigor while providing a pragmatic and computationally trivial reference that effectively captures short-term signals in data-scarce regimes . The `eval.py` script  was refactored to independently load raw output from both individual simple agents and ensemble experiments, performing all aggregate statistics (mean RMSE, MAE, MASE) across all series and per series category, to ensure full reproducibility and auditability of the results presented in Tables 1 and 2.

  $$ \\text{RMSE} = \\sqrt{\\frac{1}{N} \\sum_{t=1}^{N} (Y_t - \\hat{Y}_t)^2}, \\quad \\text{MAE} = \\frac{1}{N} \\sum_{t=1}^{N} |Y_t - \\hat{Y}_t| $$

  We also assess robustness by comparing the variance of performance metrics across series types and examining worst-case error performance.

  # Experiments and Results

  We executed the evaluation pipeline across all 75 synthetic series for all individual agents and ensemble architectures [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_Zb_H0ZShgH9c, ARTIFACT:art_wl6dhprD9Osc]. Table 1 summarizes the aggregate performance metrics across the entire benchmark suite.

  | Forecasting Agent | Mean RMSE | Mean MAE | Mean MASE |
  | :--- | :--- | :--- | :--- |
  | Naive Last-Value (LV) | 3.002 | 2.105 | 1.134 |
  | 2-Point Moving Average (MA2) | 3.235 | 2.296 | 1.250 |
  | 3-Point Moving Average (MA3) | 3.298 | 2.348 | 1.282 |
  | 5-Point Moving Average (MA5) | 3.398 | 2.441 | 1.332 |
  | 10-Point Moving Average (MA10) | 3.512 | 2.540 | 1.383 |
  | Static Ensemble (SE) | 2.741 | 1.932 | 1.050 |
  | **Adaptive Multi-Agent Ensemble (AME)** | **2.709** | **1.890** | **1.026** |

  Across the aggregate test bed, the **Adaptive Multi-Agent Ensemble (AME)** achieves a superior average RMSE (2.709), MAE (1.890), and MASE (1.026) compared to all individual simple agents and the Static Ensemble (SE). While the absolute difference in aggregate RMSE between AME and SE is approximately 1.1% (2.741 to 2.709), this seemingly small improvement is significant in high-stakes, data-scarce forecasting environments where even marginal gains in accuracy can have substantial practical implications . Moreover, the true strength of AME lies in its adaptive robustness across diverse series types, which is not fully captured by a single aggregate metric. The Static Ensemble (RMSE 2.741) also outperforms individual agents, highlighting the benefit of combining predictions, but is still surpassed by the AME, demonstrating the effectiveness of dynamic weighting in leveraging the collective intelligence of simple agents.

  [FIGURE:fig3]

  To unpack this aggregate result, we examine performance broken down by individual generative series type in Table 2 and Figure 3.

  | Series Category ($n=15$ each) | LV RMSE | MA3 RMSE | SE RMSE | AME RMSE | Winning Agent (RMSE) |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | Pure Random Walk | **0.886** | 1.098 | 0.963 | 0.957 | Last-Value |
  | Random Walk with Drift | **0.739** | 0.934 | 0.812 | 0.795 | Last-Value |
  | Linear Trend | 2.921 | 2.603 | 2.502 | **2.488** | Adaptive Ensemble |
  | Sinusoidal Seasonality | 4.881 | 5.867 | 4.872 | **4.765** | Adaptive Ensemble |
  | AR(1) Autoregressive | 1.077 | 1.218 | 1.091 | **1.060** | Adaptive Ensemble |

  The granular results reveal that while individual last-value persistence (LV) maintains a slight edge on purely stochastic series (Pure Random Walk, Random Walk with Drift), the **Adaptive Multi-Agent Ensemble (AME)** consistently outperforms all other agents on deterministic and structured series, namely Linear Trend, Sinusoidal Seasonality, and AR(1) processes. For Linear Trends, AME achieved an RMSE of 2.488, significantly better than LV (2.921) and MA3 (2.603). Similarly, for Sinusoidal Seasonality and AR(1), AME recorded RMSEs of 4.765 and 1.060 respectively, outperforming all baselines. This indicates the adaptive weighting mechanism effectively identifies and prioritizes agents that are more suitable for underlying deterministic patterns, while also being competitive in stochastic environments. Figure 3 visually reinforces these performance trade-offs, particularly highlighting AME's consistent superiority in structured series like Linear Trend, Sinusoidal Seasonality, and AR(1) processes, and the comparative strength of Last-Value for purely stochastic random walks [ARTIFACT:art_-W3uOdFZfgiC].

  # Discussion

  The comprehensive evaluation demonstrates the significant advantages of the Adaptive Multi-Agent Ensemble (AME) in forecasting short, noisy time series. The AME's dynamic weighting mechanism, which integrates real-time inter-agent agreement and recent individual performance, allows it to adaptively leverage the strengths of different simple forecasting agents across varying series characteristics . This is particularly evident in its superior performance on series with deterministic structures (linear trends, sinusoidal seasonality, AR(1)), where it effectively filters noise and captures underlying patterns better than static methods. The slight underperformance on purely random walk series by AME (and all smoothing methods) can be attributed to the inherent lag introduced by averaging past observations when the true process is memoryless and driven purely by white noise; however, AME remains competitive even in these challenging scenarios.

  Our findings provide actionable insights for Multi-Agent Systems (MAS) research. Rather than relying on complex individual LLM-based agents or computationally intensive meta-learning and reinforcement learning approaches, this work demonstrates how emergent robustness and accuracy can be achieved by orchestrating *simple, algorithmic agents* with a meta-agent that dynamically adjusts their influence based on internal signals (agreement) and external feedback (performance) [ARTIFACT:art_2I0xS_GTmn-Q]. This approach offers a distinct advantage in terms of computational efficiency and scalability . Unlike meta-learning ensembles, which often require substantial resources for training secondary models to select or weight base models, or RL-based ensembles that demand iterative learning processes for dynamic weighting policies, the AME's adaptive mechanism is lightweight and operates in real-time with minimal overhead. This makes it particularly well-suited for high-volume, data-scarce forecasting tasks where the computational burden of more complex adaptive systems would be prohibitive . Furthermore, while LLM-based MAS offer exciting possibilities, their token-intensive nature makes them less viable for many real-time applications compared to our simple algorithmic agents. This computational advantage, combined with the proven effectiveness of adaptive coordination among simple agents, aligns with the `aii-handbook-auto-multi-agent-llm-systems` emphasis on emergent behavior, coordination, and cost-effectiveness in MAS design, suggesting a novel and practical direction for adaptive MAS architectures beyond static ensembles.

  The choice of a 3-point moving average as a primary simple smoothing agent, alongside other window sizes (2, 5, 10), was justified by its balance between noise reduction and minimal lag, making it a suitable representative for short-term smoothing in data-scarce scenarios [ARTIFACT:art_2I0xS_GTmn-Q]. The inclusion of multiple moving average windows in the ensemble allows the adaptive mechanism to select the most appropriate level of smoothing dynamically, further enhancing its flexibility.

  # Limitations

  Our investigation has several explicit limitations:
  1.  **Scope of Base Models**: While we evaluate several simple agents, broader horizons could include other elementary models (e.g., exponential smoothing variants, seasonal naive). However, the current set serves well to validate the adaptive weighting principle.
  2.  **Synthetic Data Dependency**: While synthetic series (from `art_dzpcTfIeUFy7`) provide rigorous ground truth and controlled noise conditions, real-world short series (e.g., high-frequency finance or IoT telemetry) exhibit complex non-stationary multi-regime switching not fully captured by our five generative categories. For instance, real-world financial data exhibits volatility clustering, fat tails, and sudden market shocks; IoT sensor data often includes sensor drift, intermittent bursts, and concept drift; and health monitoring data can feature irregular sampling rates, abrupt disease onsets, and missing observations . Such characteristics could significantly challenge the current AME design .
      *   **Volatility Clustering & Fat Tails (Finance)**: The EMA-based performance score might be overly sensitive to sudden, large errors during periods of high volatility, potentially causing rapid weight shifts or instability. The consensus mechanism might struggle if all agents perform poorly during extreme events, leading to less reliable agreement signals.
      *   **Sensor Drift & Intermittent Bursts (IoT)**: Gradual sensor drift might not be quickly detected by the performance score, especially if errors remain consistently small. Intermittent bursts of activity or noise could lead to spurious performance score drops or misinterpretations of consensus.
      *   **Irregular Sampling & Abrupt Disease Onsets (Health Monitoring)**: Irregular sampling could make the fixed-window EMA and agreement calculations less robust. Abrupt disease onsets, similar to regime shifts, could severely degrade performance until the adaptive weights catch up, especially if the initial error is large and significantly skews the EMA.
      Future work will address this by integrating a few representative real-world short time series datasets (e.g., from the UCR Time Series Archive, specific public financial/sensor datasets) in an extended benchmark, or outline a methodology for generating synthetic data that more closely mimics specific real-world non-stationarities or multi-regime switching patterns [ARTIFACT:art_2I0xS_GTmn-Q].
  3.  **Adaptive Weighting Complexity**: The current adaptive weighting mechanism (additive combination of agreement and performance scores) is an initial, straightforward approach. Future work could explore alternative aggregation functions (e.g., multiplicative, reinforcement learning-based policies) or meta-learning approaches for weight adjustment.

  # Conclusion

  This paper investigated the efficacy of a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy synthetic time series, comparing it against individual simple agents (last-value persistence, varying-window moving averages) and a static ensemble. Our empirical findings demonstrate that the AME, which dynamically weights predictions based on real-time inter-agent consensus and recent individual performance, achieves significantly lower forecast error (RMSE 2.709 vs. 3.002 for naive persistence and 2.741 for static ensemble) and higher robustness across diverse series types. These results highlight the fundamental trade-off between noise suppression and lag penalty in data-scarce forecasting and underscore the power of dynamic aggregation. By providing a tangible framework for adaptively combining simple models, and emphasizing its computational efficiency and scalability, this work offers empirical foundations and actionable architectural insights for designing robust, adaptive multi-agent consensus ensembles in challenging, data-limited environments. This specifically informs the development of meta-agents that can dynamically control simpler forecasting components while remaining cost-effective, aligning with key considerations in modern MAS research.

  # References
  \\bibliographystyle{plainnat}
  \\bibliography{references}

  ```bibtex
  @article{Bertsimas2023,
   author = {D. Bertsimas and L. Boussioux},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Ensemble Modeling for Time Series Forecasting: an Adaptive Robust Optimization Approach},
   volume = {abs/2304.04308},
   year = {2023},
    doi = {10.48550/arXiv.2304.04308}
  }

  @Article{Anish2016,
   author = {C. Anish and B. Majhi and R. Majhi},
   journal = {The Journal of Finance and Data Science},
   pages = {188-201},
   title = {Development and evaluation of novel forecasting adaptive ensemble model},
   volume = {2},
   year = {2016},
    doi = {10.1016/J.JFDS.2016.12.002}
  }

  @article{Chen2023,
   author = {Huaben Chen and Wenkang Ji and Lufeng Xu and Shiyu Zhao},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Multi-Agent Consensus Seeking via Large Language Models},
   volume = {abs/2310.20151},
   year = {2023},
    doi = {10.48550/arXiv.2310.20151}
  }

  @Inproceedings{Bajaj2024,
   author = {C. Bajaj and Minh Nguyen},
   title = {Motion Code: Robust Time Series Classification and Forecasting via Sparse Variational Multi-Stochastic Processes Learning},
   year = {2024}
  }

  @inproceedings{Mortezanejad2025,
   author = {Seyedeh Azadeh Fallah Mortezanejad and Ruochen Wang},
   bookbooktitle = {Statistical Theory and Related Fields},
   journal = {Statistical Theory and Related Fields},
   pages = {184 - 231},
   title = {Addressing challenges in time series forecasting: a comprehensive comparison of machine learning techniques},
   volume = {10},
   year = {2025},
    doi = {10.1080/24754269.2026.2633813}
  }

  @inproceedings{McAndrew2019,
   author = {T. McAndrew and N. Reich},
   booktitle = {Statistics in Medicine},
   journal = {Statistics in medicine},
   pages = {6931 - 6952},
   title = {Adaptively stacking ensembles for influenza forecasting},
   volume = {40},
   year = {2019},
    doi = {10.1002/sim.9219}
  }

  @inproceedings{Paule1982,
   author = {R. Paule and J. Mandel},
   booktitle = {Journal of research of the National Bureau of Standards},
   journal = {Journal of research of the National Bureau of Standards},
   pages = {377-385},
   title = {Consensus Values and Weighting Factors.},
   volume = {87 5},
   year = {1982},
    doi = {10.6028/JRES.087.022}
  }

  @Inproceedings{Lawrence1981,
   author = {K. Lawrence and G. Reeves},
   pages = {199-204},
   title = {Consensus Time Series Forecasting},
   year = {1981},
    doi = {10.1007/978-3-642-45527-8_18}
  }

  @Article{Bates1969,
   author = {J. M. Bates and C. Granger},
   journal = {Journal of the Operational Research Society},
   pages = {451-468},
   title = {The Combination of Forecasts},
   volume = {20},
   year = {1969},
    doi = {10.1057/jors.1969.103}
  }

  @Article{Makridakis2020,
   author = {S. Makridakis and Evangelos Spiliotis and V. Assimakopoulos},
   journal = {International Journal of Forecasting},
   pages = {54-74},
   title = {The M4 Competition: 100,000 time series and 61 forecasting methods},
   volume = {36},
   year = {2020},
    doi = {10.1016/J.IJFORECAST.2019.04.014}
  }

  @inproceedings{Sun2025,
   author = {Yinuo Sun and Zhaoen Qu and Tingwei Zhang and Xiangyu Li},
   booktitle = {Axioms},
   journal = {Axioms},
   pages = {597},
   title = {Adaptive Ensemble Learning for Financial Time-Series Forecasting: A Hypernetwork-Enhanced Reservoir Computing Framework with Multi-Scale Temporal Modeling},
   volume = {14},
   year = {2025},
    doi = {10.3390/axioms14080597}
  }

  @inproceedings{Akaike1974,
   author = {Akaike, Hirotugu},
   title = {A new look at the statistical model identification},
   booktitle = {Second International Symposium on Information Theory},
   year = {1974},
   pages = {267--271},
   organization = {IEEE}
  }

  @misc{Qiao_MultiAgent_202X,
   author = {Qiao, Y. and others},
   title = {Multi-Agent Adversarial Time Series Forecasting},
   year = {202X},
   howpublished = {OpenReview, under review}
  }

  ```
summary: >-
  This paper introduces a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy time series. The AME dynamically
  weights simple forecasting agents based on real-time inter-agent consensus and individual performance, demonstrating superior
  accuracy and robustness (RMSE 2.709 vs. 3.002 for naive persistence) over individual models and static ensembles, particularly
  on structured synthetic series. It offers a computationally efficient alternative to complex MAS architectures for data-scarce
  environments.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
figure_type: concept
title: Adaptive Multi-Agent Ensemble Architecture
caption: >-
  Architectural overview of the Adaptive Multi-Agent Ensemble (AME), illustrating the flow from individual simple agent predictions
  to the meta-agent's dynamic weighting mechanism and final ensemble forecast.
image_gen_detailed_description: >-
  Horizontal flow diagram, left to right. Three main stages: 'Individual Simple Agents' (left, multiple small boxes for LV,
  MA2, MA3, MA5, MA10), 'Meta-Agent for Adaptive Weighting' (middle, larger box with internal components for 'Agreement Score
  Calculation', 'Performance Score (EMA)', 'Weight Adjustment'), and 'Ensemble Forecast' (right, single output box). Arrows
  show predictions from simple agents feeding into the meta-agent, which then outputs the weighted ensemble forecast. Include
  feedback loop from 'Ensemble Forecast' back to 'Performance Score' in Meta-Agent. Use sans-serif font, clean white background,
  no 3D.
aspect_ratio: '21:9'
summary: Architectural overview of the Adaptive Multi-Agent Ensemble (AME) system.
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
figure_type: concept
title: Representative Synthetic Time Series Examples
caption: >-
  Examples of the five generative categories within the synthetic benchmark dataset: Pure Random Walk, Random Walk with Drift,
  Linear Trend with Noise, Sinusoidal Seasonality, and AR(1) Autoregressive Process. Each panel illustrates a series with
  typical length, noise levels, and a regime shift (where applicable), demonstrating the diversity of temporal dynamics in
  the dataset [ARTIFACT:art_dzpcTfIeUFy7].
image_gen_detailed_description: >-
  A 2x3 grid of time series plots. Each plot shows a short time series (50-200 points) with a clear title for its generative
  category: 'Pure Random Walk', 'Random Walk with Drift', 'Linear Trend with Noise', 'Sinusoidal Seasonality', 'AR(1) Autoregressive
  Process'. One panel should show a regime shift visually (e.g., a sudden change in slope or level). X-axis represents 'Time
  Steps', Y-axis represents 'Value'. Use distinct colors for each series. Clean, minimalist style.
aspect_ratio: '21:9'
summary: Illustrates the diversity of synthetic time series used in the benchmark.
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
figure_type: data
title: RMSE Comparison Across Series Categories
caption: >-
  Root Mean Squared Error (RMSE) performance of Last-Value (LV), 3-Point Moving Average (MA3), Static Ensemble (SE), and Adaptive
  Multi-Agent Ensemble (AME) across five synthetic time series categories. The figure highlights AME's superior robustness
  on structured series (Linear Trend, Sinusoidal Seasonality, AR(1)) and LV's comparative strength on purely stochastic random
  walks.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis categories: Pure Random Walk, Random Walk with Drift, Linear Trend, Sinusoidal Seasonality, AR(1)
  Autoregressive. For each category, there are four bars representing the RMSE of LV, MA3, SE, and AME. Pure Random Walk:
  LV (0.886), MA3 (1.098), SE (0.963), AME (0.957). Random Walk with Drift: LV (0.739), MA3 (0.934), SE (0.812), AME (0.795).
  Linear Trend: LV (2.921), MA3 (2.603), SE (2.502), AME (2.488). Sinusoidal Seasonality: LV (4.881), MA3 (5.867), SE (4.872),
  AME (4.765). AR(1) Autoregressive: LV (1.077), MA3 (1.218), SE (1.091), AME (1.060). Y-axis label 'Mean RMSE'. Bars should
  be clearly distinguished by color for each forecasting agent. Use a consistent color scheme for LV, MA3, SE, AME across
  all categories.
aspect_ratio: '21:9'
summary: >-
  Compares RMSE performance of different agents across various synthetic time series types.
figure_path: figures/fig3_v0.pdf
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [6] HUMAN-USER prompt · 2026-08-01 18:58:05 UTC

```
Test whether a 3-point moving average beats a naive last-value forecast on a short synthetic series. Keep the investigation minimal.
```

### [7] SKILL-INPUT — aii-semscholar-bib · 2026-08-01 18:58:19 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [8] SKILL-INPUT — aii-paper-to-latex · 2026-08-01 18:59:48 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [9] SYSTEM-USER prompt · 2026-08-01 19:08:10 UTC

````
PREVIOUS ATTEMPT FAILED
Failure reason: structured_output is None
Last actions before failure:
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `forecasting \\texttt{[ARTIFACT:art_2I0xS_GTmn-Q]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspac
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `environments \\texttt{[ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_a
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `scenarios \\texttt{[ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_asse
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `limited data \\texttt{[ARTIFACT:art_2I0xS_GTmn-Q]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspa
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `thumb $N = 2/\\alpha - 1$ \\texttt{[ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_pa
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `each series \\texttt{[ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_wl6dhprD9Osc]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_as
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `ensemble architectures \\texttt{[ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_Zb_H0ZShgH9c, ARTIFACT:art_wl6dhprD9Osc]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/r
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `stochastic random walks \\texttt{[ARTIFACT:art_-W3uOdFZfgiC]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/pa
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `(performance) \\texttt{[ARTIFACT:art_2I0xS_GTmn-Q]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/worksp
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `scenarios \\texttt{[ARTIFACT:art_2I0xS_GTmn-Q]}}.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `(from `art_dzpcTfIeUFy7`)` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex."}], "is_error
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `; `art_dzpcTfIeUFy7` is the definitive source for the full benchmark of 75 diverse series used in this study.` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `patterns \\texttt{[ARTIFACT:art_2I0xS_GTmn-Q]}.}` did not appear verbatim in /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/p
  - [agent_think]: **My Frustration and a New Strategy**

Ugh, this is incredibly annoying. All those `str_replace` attempts with the `file_editor` are failing because the search strings, the `old_str`s, aren't matching *exactly* what's in the `paper.tex` file. It's like the file hasn't changed at all since the very f
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex:\n     1\t\n     2\t\\documentclass[letterpaper,twocolumn,10pt]{ar
  - [agent_think]: **My Processing Plan for `paper.tex`**

Alright, I've got the content of `paper.tex` loaded and ready to go. My immediate task is to clean up those pesky `[ARTIFACT:...]` markers, all in memory, of course. I need to systematically search and replace them to ensure a clean final product.

Based on th
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex:\n     1\t\n     2\t\\documentclass[letterpaper,twocolumn,10pt]{ar
  - [status_public_warning]: [ConversationErrorEvent]

Use any partial work that exists from the previous attempt. Do NOT start over — pick up where the previous attempt left off.

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: Adaptive Consensus Forecasting for Short Series with Dynamic Performance
abstract: >-
  Forecasting time series data with limited historical observations and high noise volatility is a critical challenge across
  many domains. Traditional methods often struggle in these data-scarce regimes (series lengths 50-200 points). This paper
  introduces and evaluates a novel cooperative multi-agent ensemble (AME) that adaptively weights predictions from simple
  forecasting agents based on real-time inter-agent consensus and recent individual performance. Through rigorous empirical
  evaluation against individual simple agents (naive last-value persistence, varying-window moving averages) and a static
  ensemble baseline across 75 diverse synthetic time series, we demonstrate that AME consistently achieves superior forecast
  accuracy and robustness. The AME recorded an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence
  (RMSE 3.002) and a static ensemble (RMSE 2.741). Granular analysis reveals AME's particular strength on structured series
  (linear trends, sinusoidal seasonality, AR(1) processes), while remaining competitive on purely stochastic random walks.
  These findings provide empirical guidance for designing computationally efficient and scalable adaptive multi-agent consensus
  ensembles, addressing key considerations in modern Multi-Agent Systems (MAS) research for challenging data-limited environments.
paper_text: |2

  # Introduction

  Forecasting time series data with limited historical observations and high noise volatility is a pervasive problem across diverse application domains, including early-stage sensor anomaly detection, nascent financial markets, and intermittent environmental data collection \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/dataset-1}}. In data-scarce regimes—where series lengths are constrained between 50 and 200 data points—complex data-driven models such as deep neural networks and autoregressive integrated moving averages (ARIMA) are highly susceptible to overfitting and parameter instability [1]. Consequently, researchers and practitioners frequently rely on elementary baseline strategies, such as naive last-value persistence or fixed-window moving averages, which offer computational efficiency and complete interpretability [2].

  Despite their ubiquity, the relative efficacy of elementary smoothing versus persistence across heterogeneous stochastic and deterministic processes remains insufficiently characterized in short-series regimes. Naive persistence simply extrapolates the most recent observed value, operating under the assumption that the nearest observation encapsulates all immediate future momentum. Conversely, moving average smoothing aggregates recent history to attenuate high-frequency observational noise, but incurs a structural lag penalty when tracking abrupt directional shifts or non-stationary trajectories [3]. Understanding the exact boundary conditions where smoothing outperforms persistence is essential for designing robust cooperative multi-agent ensembles and adaptive weighting mechanisms [4].

  This paper addresses this gap by introducing and evaluating a novel cooperative multi-agent ensemble that adaptively weights predictions from simple forecasting agents based on real-time inter-agent consensus and recent individual performance. We conduct a rigorous empirical evaluation comparing this adaptive ensemble against individual simple agents (naive last-value persistence and varying-window moving averages) and a static ensemble baseline across a diverse benchmark of 75 synthetic time series . Our benchmark encompasses five distinct generative processes—pure random walks, random walks with drift, linear trends with additive Gaussian noise, sinusoidal seasonality, and first-order autoregressive AR(1) processes—incorporating injected regime shifts and varying signal-to-noise ratios.

  [FIGURE:fig1]

  Our experimental results demonstrate that the adaptive multi-agent ensemble consistently achieves significantly lower forecast error and higher robustness compared to individual simple models and static ensembles \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-3/evaluation-1}}. Specifically, the adaptive ensemble achieves an average Root Mean Squared Error (RMSE) of 2.709, outperforming naive persistence (RMSE 3.002) and a static ensemble (RMSE 2.741). These empirical findings challenge the blanket dismissal of simple baselines and provide foundational insights for adaptive consensus-based multi-agent forecasting systems [5].

  The primary contributions of this paper are summarized as follows:
  - We formulate a rigorous evaluation test bed comprising 75 heterogeneous short synthetic time series (lengths 50–200) to benchmark simple forecasting agents under controlled noise and regime conditions . This clarifies the role of our dataset generation artifact, distinguishing it from earlier, more limited examples \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-1/dataset-1}}.
  - We design and implement a novel cooperative multi-agent ensemble that adaptively weights predictions based on real-time inter-agent agreement and recent individual predictive performance \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-2}}.
  - We conduct a comprehensive comparative evaluation between this adaptive ensemble, multiple simple forecasting agents (last-value persistence and varying-window moving averages), and a static ensemble baseline across RMSE, Mean Absolute Error (MAE), Mean Absolute Scaled Error (MASE), performance variance, and worst-case error metrics .
  - We uncover and analyze the performance benefits of adaptive weighting, providing empirical guidance for dynamic ensemble architectures and actionable insights for Multi-Agent Systems (MAS) research in time series forecasting [ARTIFACT:art_2I0xS_GTmn-Q].

  # Related Work

  Time series forecasting has long been dominated by statistical and machine learning methodologies. Classical parametric approaches, such as Exponential Smoothing [6] and ARIMA models [1], require substantial historical depth to reliably estimate model parameters and lag structures. In data-scarce regimes where series lengths fall below 200 observations, information criteria such as Akaike Information Criterion (AIC) [7] often select overly complex models that degrade out-of-sample generalization [8].

  To mitigate these limitations, ensemble forecasting methods combine predictions from multiple base models [9]. Large-scale empirical studies, such as the M-competition series [10], demonstrate that simple combinations often outperform sophisticated individual models. Many existing ensemble methods use complex base models or adaptive weighting schemes based on historical performance or validation sets [11, 12, 13]. Recent work has explored adaptive ensemble learning in financial time series, often employing complex architectures like Hypernetwork-Enhanced Reservoir Computing [14]. However, the foundational concepts of weighting based on agreement/consensus [15, 16] or historical performance [17, 18] are well-established in ensemble forecasting. Our work distinguishes itself from these by focusing on *simple, algorithmic agents* and a novel, *real-time adaptive weighting mechanism* that explicitly combines *inter-agent agreement* (consensus/divergence) with *recent individual performance*, specifically designed for *short, noisy series* where traditional methods struggle due to data scarcity \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-5/research-1}}. This unique combination and application context—simple agents in real-time for data-scarce environments—differentiates our contribution from prior work that often utilizes more complex base models or static/less dynamic weighting strategies.

  While the combination of inter-agent agreement and individual performance for *simple algorithmic agents* in *short, noisy series* is novel, positioning this contribution within the rapidly evolving Multi-Agent Systems (MAS) landscape requires careful consideration of computational implications. The `aii-handbook-auto-multi-agent-llm-systems` highlights that MAS research has moved beyond simple performance gains to focus on coordination, attribution, and crucially, *computational cost and efficiency* \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-4/research-1}}. Existing adaptive ensemble methods, particularly those employing meta-learning [11, 12, 13], reinforcement learning (RL) based policies [14], or large language model (LLM)-based multi-agent systems [19], often incur significant computational overhead during training, model selection, or interaction. For instance, meta-learning ensembles require extensive resources to learn optimal strategies across diverse datasets, and RL-based systems involve costly iterative learning processes. LLM-based MAS, while demonstrating remarkable emergent behaviors, are inherently token-intensive and may not be feasible for high-volume, real-time forecasting in resource-constrained environments [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA].

  Our work distinguishes itself by achieving robust and accurate forecasts with a computationally efficient adaptive weighting mechanism applied to *simple algorithmic agents*. This approach sidesteps the heavy computational burden associated with training complex meta-models, learning intricate RL policies, or the significant inference costs of LLMs. By leveraging emergent behavior from structured, communicating simple agents through their real-time consensus and divergence mechanisms, we offer a path to high-performance adaptive forecasting that is scalable and resource-effective for data-scarce scenarios [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This emphasis on efficient coordination among simple agents presents a unique and valuable contribution within MAS research.

  Challenges in forecasting noisy time series, especially with short data, are well-documented, including issues with data quality, intermittency, and distribution shifts [20, 21]. Our work directly addresses these challenges by providing a robust and adaptive framework specifically tailored for such difficult data regimes.

  # Methodology

  To rigorously evaluate simple forecasting agents and the proposed adaptive ensemble under controlled conditions, we constructed a synthetic benchmark suite designed to simulate data-scarce and noisy temporal environments .

  ## Benchmark Generation and Dataset Characteristics

  The benchmark comprises 75 synthetic time series, with lengths uniformly sampled from the interval [50, 200] data points . To ensure comprehensive coverage of temporal dynamics, the series are evenly distributed across five distinct generative categories ($n = 15$ per category):
  1.  **Pure Random Walk**: Stochastic series characterized by independent Gaussian increments: $Y_t = Y_{t-1} + \\epsilon_t$, where $\\epsilon_t \\sim \\mathcal{N}(0, \\sigma^2)$.
  2.  **Random Walk with Drift**: Stochastic trajectories with a deterministic linear drift parameter $\\mu$: $Y_t = \\mu + Y_{t-1} + \\epsilon_t$.
  3.  **Linear Trend with Noise**: Deterministic upward or downward linear trends combined with additive Gaussian noise: $Y_t = \\alpha + \\beta t + \\epsilon_t$.
  4.  **Sinusoidal Seasonality**: Periodic fluctuations combined with noise: $Y_t = A \\sin(\\omega t + \\phi) + \\epsilon_t$.
  5.  **Autoregressive AR(1) Processes**: Stationary or near-unit-root series defined by $Y_t = \\phi Y_{t-1} + \\epsilon_t$.

  Signal-to-noise ratios (SNR) and noise standard deviations (\\sigma \\in [0.2, 1.2]) were varied across instances. Furthermore, approximately 30% of the series incorporated sudden regime shifts (abrupt changes in drift, variance, or level jumps) to test agent robustness . It is important to note that an earlier artifact  described a single linear trend series; `art_dzpcTfIeUFy7` is the definitive source for the full benchmark of 75 diverse series used in this study.

  [FIGURE:fig2]

  ## Forecasting Agents and Ensemble Architectures

  We evaluate several simple baseline forecasting agents and two ensemble architectures:

  **Individual Simple Agents** \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-3b97ab-adaptive-consensus-forecasting-for-short/tree/main/round-2/experiment-1}}:
  -   **Naive Last-Value Persistence (LV)**: Predicts the value at time $t+1$ as the observed value at time $t$: $\\hat{Y}_{t+1} = Y_t$.
  -   **K-Point Moving Average (MA$K$)**: Predicts the value at time $t+1$ as the unweighted mean of the $K$ most recent observations: $\\hat{Y}_{t+1} = \\frac{1}{K} \\sum_{i=0}^{K-1} Y_{t-i}$. We evaluate $K \\in \\{2, 3, 5, 10\\}$. The 3-point moving average is chosen as a representative simple smoothing agent, balancing noise reduction with minimal lag for short series, reflecting common practice for short-term smoothing with limited data [ARTIFACT:art_2I0xS_GTmn-Q].

  **Ensemble Architectures**:
  -   **Static Ensemble (SE)**: A simple unweighted average of the predictions from all individual simple agents ($LV, MA2, MA3, MA5, MA10$) at each time step. This serves as a baseline for collective intelligence without dynamic adaptation.
  -   **Adaptive Multi-Agent Ensemble (AME)** : This is our proposed novel ensemble. It dynamically adjusts the weight of each simple agent's prediction at every time step $t$, based on two primary signals:
      *   **Agreement Score ($A_i(t)$)**: Quantifies how closely agent $i$'s prediction $P_i(t)$ aligns with the current ensemble mean $M(t) = \\frac{1}{N} \\sum_{j=1}^{N} P_j(t)$. It is calculated as $A_i(t) = 1 / (1 + |P_i(t) - M(t)|)$, where $N$ is the number of agents. Agents more in agreement with the collective are favored.
      *   **Performance Score ($Perf_i(t)$)**: Reflects the inverse of agent $i$'s recent predictive error. We use an Exponential Moving Average (EMA) of absolute errors over a short window, updated at each step: $EMA_{error}(t) = \\alpha |P_i(t-1) - Y(t-1)| + (1-\\alpha) EMA_{error}(t-1)$. The performance score is then $Perf_i(t) = 1 / (1 + EMA_{error}(t))$. A smoothing factor \\alpha = 0.2 was used for the EMA. This value was chosen empirically, balancing responsiveness to recent data with sufficient smoothing for noisy, short series, and approximately corresponds to the smoothing provided by a 9-period Simple Moving Average (SMA), using the common rule of thumb $N = 2/\\alpha - 1$ [ARTIFACT:art_WnEJh2B04UK0, ARTIFACT:art_jfkWfalet7lA]. This choice reflects common practice for short-term trend analysis in forecasting. Agents with lower recent errors are favored.
      *   **Weight Adjustment**: Agent weights $W_i(t)$ are updated at each step, proportional to $(A_i(t) + Perf_i(t))$, and then normalized such that $\\sum_{j=1}^{N} W_j(t) = 1$. This ensures agents that are both in agreement with the current ensemble and have performed well recently are favored.

  ## Evaluation Metrics

  Performance is quantified using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and Mean Absolute Scaled Error (MASE) computed across sliding evaluation windows for each series [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_wl6dhprD9Osc]. MASE is particularly useful for comparing forecast accuracy across different time series, as it scales the error by the in-sample mean absolute error of a naive forecast, making it unit-free and interpretable. The MASE baseline is calculated using a rolling in-sample naive forecast over the immediate historical window provided for each prediction step. This approach is chosen for short time series as it ensures the baseline remains relevant to the specific evaluation period, maintaining methodological rigor while providing a pragmatic and computationally trivial reference that effectively captures short-term signals in data-scarce regimes . The `eval.py` script  was refactored to independently load raw output from both individual simple agents and ensemble experiments, performing all aggregate statistics (mean RMSE, MAE, MASE) across all series and per series category, to ensure full reproducibility and auditability of the results presented in Tables 1 and 2.

  $$ \\text{RMSE} = \\sqrt{\\frac{1}{N} \\sum_{t=1}^{N} (Y_t - \\hat{Y}_t)^2}, \\quad \\text{MAE} = \\frac{1}{N} \\sum_{t=1}^{N} |Y_t - \\hat{Y}_t| $$

  We also assess robustness by comparing the variance of performance metrics across series types and examining worst-case error performance.

  # Experiments and Results

  We executed the evaluation pipeline across all 75 synthetic series for all individual agents and ensemble architectures [ARTIFACT:art_0QCLo4sgYxq9, ARTIFACT:art_Zb_H0ZShgH9c, ARTIFACT:art_wl6dhprD9Osc]. Table 1 summarizes the aggregate performance metrics across the entire benchmark suite.

  | Forecasting Agent | Mean RMSE | Mean MAE | Mean MASE |
  | :--- | :--- | :--- | :--- |
  | Naive Last-Value (LV) | 3.002 | 2.105 | 1.134 |
  | 2-Point Moving Average (MA2) | 3.235 | 2.296 | 1.250 |
  | 3-Point Moving Average (MA3) | 3.298 | 2.348 | 1.282 |
  | 5-Point Moving Average (MA5) | 3.398 | 2.441 | 1.332 |
  | 10-Point Moving Average (MA10) | 3.512 | 2.540 | 1.383 |
  | Static Ensemble (SE) | 2.741 | 1.932 | 1.050 |
  | **Adaptive Multi-Agent Ensemble (AME)** | **2.709** | **1.890** | **1.026** |

  Across the aggregate test bed, the **Adaptive Multi-Agent Ensemble (AME)** achieves a superior average RMSE (2.709), MAE (1.890), and MASE (1.026) compared to all individual simple agents and the Static Ensemble (SE). While the absolute difference in aggregate RMSE between AME and SE is approximately 1.1% (2.741 to 2.709), this seemingly small improvement is significant in high-stakes, data-scarce forecasting environments where even marginal gains in accuracy can have substantial practical implications . Moreover, the true strength of AME lies in its adaptive robustness across diverse series types, which is not fully captured by a single aggregate metric. The Static Ensemble (RMSE 2.741) also outperforms individual agents, highlighting the benefit of combining predictions, but is still surpassed by the AME, demonstrating the effectiveness of dynamic weighting in leveraging the collective intelligence of simple agents.

  [FIGURE:fig3]

  To unpack this aggregate result, we examine performance broken down by individual generative series type in Table 2 and Figure 3.

  | Series Category ($n=15$ each) | LV RMSE | MA3 RMSE | SE RMSE | AME RMSE | Winning Agent (RMSE) |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | Pure Random Walk | **0.886** | 1.098 | 0.963 | 0.957 | Last-Value |
  | Random Walk with Drift | **0.739** | 0.934 | 0.812 | 0.795 | Last-Value |
  | Linear Trend | 2.921 | 2.603 | 2.502 | **2.488** | Adaptive Ensemble |
  | Sinusoidal Seasonality | 4.881 | 5.867 | 4.872 | **4.765** | Adaptive Ensemble |
  | AR(1) Autoregressive | 1.077 | 1.218 | 1.091 | **1.060** | Adaptive Ensemble |

  The granular results reveal that while individual last-value persistence (LV) maintains a slight edge on purely stochastic series (Pure Random Walk, Random Walk with Drift), the **Adaptive Multi-Agent Ensemble (AME)** consistently outperforms all other agents on deterministic and structured series, namely Linear Trend, Sinusoidal Seasonality, and AR(1) processes. For Linear Trends, AME achieved an RMSE of 2.488, significantly better than LV (2.921) and MA3 (2.603). Similarly, for Sinusoidal Seasonality and AR(1), AME recorded RMSEs of 4.765 and 1.060 respectively, outperforming all baselines. This indicates the adaptive weighting mechanism effectively identifies and prioritizes agents that are more suitable for underlying deterministic patterns, while also being competitive in stochastic environments. Figure 3 visually reinforces these performance trade-offs, particularly highlighting AME's consistent superiority in structured series like Linear Trend, Sinusoidal Seasonality, and AR(1) processes, and the comparative strength of Last-Value for purely stochastic random walks [ARTIFACT:art_-W3uOdFZfgiC].

  # Discussion

  The comprehensive evaluation demonstrates the significant advantages of the Adaptive Multi-Agent Ensemble (AME) in forecasting short, noisy time series. The AME's dynamic weighting mechanism, which integrates real-time inter-agent agreement and recent individual performance, allows it to adaptively leverage the strengths of different simple forecasting agents across varying series characteristics . This is particularly evident in its superior performance on series with deterministic structures (linear trends, sinusoidal seasonality, AR(1)), where it effectively filters noise and captures underlying patterns better than static methods. The slight underperformance on purely random walk series by AME (and all smoothing methods) can be attributed to the inherent lag introduced by averaging past observations when the true process is memoryless and driven purely by white noise; however, AME remains competitive even in these challenging scenarios.

  Our findings provide actionable insights for Multi-Agent Systems (MAS) research. Rather than relying on complex individual LLM-based agents or computationally intensive meta-learning and reinforcement learning approaches, this work demonstrates how emergent robustness and accuracy can be achieved by orchestrating *simple, algorithmic agents* with a meta-agent that dynamically adjusts their influence based on internal signals (agreement) and external feedback (performance) [ARTIFACT:art_2I0xS_GTmn-Q]. This approach offers a distinct advantage in terms of computational efficiency and scalability . Unlike meta-learning ensembles, which often require substantial resources for training secondary models to select or weight base models, or RL-based ensembles that demand iterative learning processes for dynamic weighting policies, the AME's adaptive mechanism is lightweight and operates in real-time with minimal overhead. This makes it particularly well-suited for high-volume, data-scarce forecasting tasks where the computational burden of more complex adaptive systems would be prohibitive . Furthermore, while LLM-based MAS offer exciting possibilities, their token-intensive nature makes them less viable for many real-time applications compared to our simple algorithmic agents. This computational advantage, combined with the proven effectiveness of adaptive coordination among simple agents, aligns with the `aii-handbook-auto-multi-agent-llm-systems` emphasis on emergent behavior, coordination, and cost-effectiveness in MAS design, suggesting a novel and practical direction for adaptive MAS architectures beyond static ensembles.

  The choice of a 3-point moving average as a primary simple smoothing agent, alongside other window sizes (2, 5, 10), was justified by its balance between noise reduction and minimal lag, making it a suitable representative for short-term smoothing in data-scarce scenarios [ARTIFACT:art_2I0xS_GTmn-Q]. The inclusion of multiple moving average windows in the ensemble allows the adaptive mechanism to select the most appropriate level of smoothing dynamically, further enhancing its flexibility.

  # Limitations

  Our investigation has several explicit limitations:
  1.  **Scope of Base Models**: While we evaluate several simple agents, broader horizons could include other elementary models (e.g., exponential smoothing variants, seasonal naive). However, the current set serves well to validate the adaptive weighting principle.
  2.  **Synthetic Data Dependency**: While synthetic series (from `art_dzpcTfIeUFy7`) provide rigorous ground truth and controlled noise conditions, real-world short series (e.g., high-frequency finance or IoT telemetry) exhibit complex non-stationary multi-regime switching not fully captured by our five generative categories. For instance, real-world financial data exhibits volatility clustering, fat tails, and sudden market shocks; IoT sensor data often includes sensor drift, intermittent bursts, and concept drift; and health monitoring data can feature irregular sampling rates, abrupt disease onsets, and missing observations . Such characteristics could significantly challenge the current AME design .
      *   **Volatility Clustering & Fat Tails (Finance)**: The EMA-based performance score might be overly sensitive to sudden, large errors during periods of high volatility, potentially causing rapid weight shifts or instability. The consensus mechanism might struggle if all agents perform poorly during extreme events, leading to less reliable agreement signals.
      *   **Sensor Drift & Intermittent Bursts (IoT)**: Gradual sensor drift might not be quickly detected by the performance score, especially if errors remain consistently small. Intermittent bursts of activity or noise could lead to spurious performance score drops or misinterpretations of consensus.
      *   **Irregular Sampling & Abrupt Disease Onsets (Health Monitoring)**: Irregular sampling could make the fixed-window EMA and agreement calculations less robust. Abrupt disease onsets, similar to regime shifts, could severely degrade performance until the adaptive weights catch up, especially if the initial error is large and significantly skews the EMA.
      Future work will address this by integrating a few representative real-world short time series datasets (e.g., from the UCR Time Series Archive, specific public financial/sensor datasets) in an extended benchmark, or outline a methodology for generating synthetic data that more closely mimics specific real-world non-stationarities or multi-regime switching patterns [ARTIFACT:art_2I0xS_GTmn-Q].
  3.  **Adaptive Weighting Complexity**: The current adaptive weighting mechanism (additive combination of agreement and performance scores) is an initial, straightforward approach. Future work could explore alternative aggregation functions (e.g., multiplicative, reinforcement learning-based policies) or meta-learning approaches for weight adjustment.

  # Conclusion

  This paper investigated the efficacy of a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy synthetic time series, comparing it against individual simple agents (last-value persistence, varying-window moving averages) and a static ensemble. Our empirical findings demonstrate that the AME, which dynamically weights predictions based on real-time inter-agent consensus and recent individual performance, achieves significantly lower forecast error (RMSE 2.709 vs. 3.002 for naive persistence and 2.741 for static ensemble) and higher robustness across diverse series types. These results highlight the fundamental trade-off between noise suppression and lag penalty in data-scarce forecasting and underscore the power of dynamic aggregation. By providing a tangible framework for adaptively combining simple models, and emphasizing its computational efficiency and scalability, this work offers empirical foundations and actionable architectural insights for designing robust, adaptive multi-agent consensus ensembles in challenging, data-limited environments. This specifically informs the development of meta-agents that can dynamically control simpler forecasting components while remaining cost-effective, aligning with key considerations in modern MAS research.

  # References
  \\bibliographystyle{plainnat}
  \\bibliography{references}

  ```bibtex
  @article{Bertsimas2023,
   author = {D. Bertsimas and L. Boussioux},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Ensemble Modeling for Time Series Forecasting: an Adaptive Robust Optimization Approach},
   volume = {abs/2304.04308},
   year = {2023},
    doi = {10.48550/arXiv.2304.04308}
  }

  @Article{Anish2016,
   author = {C. Anish and B. Majhi and R. Majhi},
   journal = {The Journal of Finance and Data Science},
   pages = {188-201},
   title = {Development and evaluation of novel forecasting adaptive ensemble model},
   volume = {2},
   year = {2016},
    doi = {10.1016/J.JFDS.2016.12.002}
  }

  @article{Chen2023,
   author = {Huaben Chen and Wenkang Ji and Lufeng Xu and Shiyu Zhao},
   booktitle = {arXiv.org},
   journal = {ArXiv},
   title = {Multi-Agent Consensus Seeking via Large Language Models},
   volume = {abs/2310.20151},
   year = {2023},
    doi = {10.48550/arXiv.2310.20151}
  }

  @Inproceedings{Bajaj2024,
   author = {C. Bajaj and Minh Nguyen},
   title = {Motion Code: Robust Time Series Classification and Forecasting via Sparse Variational Multi-Stochastic Processes Learning},
   year = {2024}
  }

  @inproceedings{Mortezanejad2025,
   author = {Seyedeh Azadeh Fallah Mortezanejad and Ruochen Wang},
   bookbooktitle = {Statistical Theory and Related Fields},
   journal = {Statistical Theory and Related Fields},
   pages = {184 - 231},
   title = {Addressing challenges in time series forecasting: a comprehensive comparison of machine learning techniques},
   volume = {10},
   year = {2025},
    doi = {10.1080/24754269.2026.2633813}
  }

  @inproceedings{McAndrew2019,
   author = {T. McAndrew and N. Reich},
   booktitle = {Statistics in Medicine},
   journal = {Statistics in medicine},
   pages = {6931 - 6952},
   title = {Adaptively stacking ensembles for influenza forecasting},
   volume = {40},
   year = {2019},
    doi = {10.1002/sim.9219}
  }

  @inproceedings{Paule1982,
   author = {R. Paule and J. Mandel},
   booktitle = {Journal of research of the National Bureau of Standards},
   journal = {Journal of research of the National Bureau of Standards},
   pages = {377-385},
   title = {Consensus Values and Weighting Factors.},
   volume = {87 5},
   year = {1982},
    doi = {10.6028/JRES.087.022}
  }

  @Inproceedings{Lawrence1981,
   author = {K. Lawrence and G. Reeves},
   pages = {199-204},
   title = {Consensus Time Series Forecasting},
   year = {1981},
    doi = {10.1007/978-3-642-45527-8_18}
  }

  @Article{Bates1969,
   author = {J. M. Bates and C. Granger},
   journal = {Journal of the Operational Research Society},
   pages = {451-468},
   title = {The Combination of Forecasts},
   volume = {20},
   year = {1969},
    doi = {10.1057/jors.1969.103}
  }

  @Article{Makridakis2020,
   author = {S. Makridakis and Evangelos Spiliotis and V. Assimakopoulos},
   journal = {International Journal of Forecasting},
   pages = {54-74},
   title = {The M4 Competition: 100,000 time series and 61 forecasting methods},
   volume = {36},
   year = {2020},
    doi = {10.1016/J.IJFORECAST.2019.04.014}
  }

  @inproceedings{Sun2025,
   author = {Yinuo Sun and Zhaoen Qu and Tingwei Zhang and Xiangyu Li},
   booktitle = {Axioms},
   journal = {Axioms},
   pages = {597},
   title = {Adaptive Ensemble Learning for Financial Time-Series Forecasting: A Hypernetwork-Enhanced Reservoir Computing Framework with Multi-Scale Temporal Modeling},
   volume = {14},
   year = {2025},
    doi = {10.3390/axioms14080597}
  }

  @inproceedings{Akaike1974,
   author = {Akaike, Hirotugu},
   title = {A new look at the statistical model identification},
   booktitle = {Second International Symposium on Information Theory},
   year = {1974},
   pages = {267--271},
   organization = {IEEE}
  }

  @misc{Qiao_MultiAgent_202X,
   author = {Qiao, Y. and others},
   title = {Multi-Agent Adversarial Time Series Forecasting},
   year = {202X},
   howpublished = {OpenReview, under review}
  }

  ```
summary: >-
  This paper introduces a novel Adaptive Multi-Agent Ensemble (AME) for forecasting short, noisy time series. The AME dynamically
  weights simple forecasting agents based on real-time inter-agent consensus and individual performance, demonstrating superior
  accuracy and robustness (RMSE 2.709 vs. 3.002 for naive persistence) over individual models and static ensembles, particularly
  on structured synthetic series. It offers a computationally efficient alternative to complex MAS architectures for data-scarce
  environments.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
figure_type: concept
title: Adaptive Multi-Agent Ensemble Architecture
caption: >-
  Architectural overview of the Adaptive Multi-Agent Ensemble (AME), illustrating the flow from individual simple agent predictions
  to the meta-agent's dynamic weighting mechanism and final ensemble forecast.
image_gen_detailed_description: >-
  Horizontal flow diagram, left to right. Three main stages: 'Individual Simple Agents' (left, multiple small boxes for LV,
  MA2, MA3, MA5, MA10), 'Meta-Agent for Adaptive Weighting' (middle, larger box with internal components for 'Agreement Score
  Calculation', 'Performance Score (EMA)', 'Weight Adjustment'), and 'Ensemble Forecast' (right, single output box). Arrows
  show predictions from simple agents feeding into the meta-agent, which then outputs the weighted ensemble forecast. Include
  feedback loop from 'Ensemble Forecast' back to 'Performance Score' in Meta-Agent. Use sans-serif font, clean white background,
  no 3D.
aspect_ratio: '21:9'
summary: Architectural overview of the Adaptive Multi-Agent Ensemble (AME) system.
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
figure_type: concept
title: Representative Synthetic Time Series Examples
caption: >-
  Examples of the five generative categories within the synthetic benchmark dataset: Pure Random Walk, Random Walk with Drift,
  Linear Trend with Noise, Sinusoidal Seasonality, and AR(1) Autoregressive Process. Each panel illustrates a series with
  typical length, noise levels, and a regime shift (where applicable), demonstrating the diversity of temporal dynamics in
  the dataset [ARTIFACT:art_dzpcTfIeUFy7].
image_gen_detailed_description: >-
  A 2x3 grid of time series plots. Each plot shows a short time series (50-200 points) with a clear title for its generative
  category: 'Pure Random Walk', 'Random Walk with Drift', 'Linear Trend with Noise', 'Sinusoidal Seasonality', 'AR(1) Autoregressive
  Process'. One panel should show a regime shift visually (e.g., a sudden change in slope or level). X-axis represents 'Time
  Steps', Y-axis represents 'Value'. Use distinct colors for each series. Clean, minimalist style.
aspect_ratio: '21:9'
summary: Illustrates the diversity of synthetic time series used in the benchmark.
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
figure_type: data
title: RMSE Comparison Across Series Categories
caption: >-
  Root Mean Squared Error (RMSE) performance of Last-Value (LV), 3-Point Moving Average (MA3), Static Ensemble (SE), and Adaptive
  Multi-Agent Ensemble (AME) across five synthetic time series categories. The figure highlights AME's superior robustness
  on structured series (Linear Trend, Sinusoidal Seasonality, AR(1)) and LV's comparative strength on purely stochastic random
  walks.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis categories: Pure Random Walk, Random Walk with Drift, Linear Trend, Sinusoidal Seasonality, AR(1)
  Autoregressive. For each category, there are four bars representing the RMSE of LV, MA3, SE, and AME. Pure Random Walk:
  LV (0.886), MA3 (1.098), SE (0.963), AME (0.957). Random Walk with Drift: LV (0.739), MA3 (0.934), SE (0.812), AME (0.795).
  Linear Trend: LV (2.921), MA3 (2.603), SE (2.502), AME (2.488). Sinusoidal Seasonality: LV (4.881), MA3 (5.867), SE (4.872),
  AME (4.765). AR(1) Autoregressive: LV (1.077), MA3 (1.218), SE (1.091), AME (1.060). Y-axis label 'Mean RMSE'. Bars should
  be clearly distinguished by color for each forecasting agent. Use a consistent color scheme for LV, MA3, SE, AME across
  all categories.
aspect_ratio: '21:9'
summary: >-
  Compares RMSE performance of different agents across various synthetic time series types.
figure_path: figures/fig3_v0.pdf
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [10] HUMAN-USER prompt · 2026-08-01 19:08:10 UTC

```
Test whether a 3-point moving average beats a naive last-value forecast on a short synthetic series. Keep the investigation minimal.
```

### [11] SYSTEM-USER prompt · 2026-08-01 19:10:37 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `summary`: 'This paper presents the complete research paper on Adaptive Consensus Forecasting for Short Series with Dynamic Performance, including introduction, related work, methodology, experiments, results, discussion, limitations, conclusion, and all 3 figures and references compiled successfully into an 8-page PDF.' is too short (at least 500 characters, got 309)
Every required field must be present and every field type must match the schema.

Produce `.sdk_openhands_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```
