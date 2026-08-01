# gen_hypo_1 — create_idea

> Phase: `hypo_loop` · round 2 · `gen_hypo`
> Run: `run_GT54FjbwWlQA` — Adaptive Consensus Forecasting for Short Series with Dynamic Performance
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_hypo_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-01 14:29:58 UTC

````
<task_preview>
You will generate 1 novel groundbreaking research hypothesis in the AII prompt provided in the accompanying user message.
</task_preview>

<YOUR_AII_PROMPT>
Your AII prompt — the research prompt to invent within — is provided as a SEPARATE user message in this turn, immediately following this one. Treat that message as the definition of what to generate a hypothesis for.
</YOUR_AII_PROMPT>

<hypothesis_inspiration>
<YOUR_INSPIRATION>
Human researchers overspecialize — they know their domain deeply but lack breadth to see when other fields have already solved analogous problems. Your advantage is breadth. Only propose a cross-domain transfer if it concretely outperforms existing approaches in this domain. Avoid handwavy analogies — if the imported method is vaguer or weaker than what domain experts already use, it's not worth proposing.

Explore cross-domain inspiration at three levels, from abstract to concrete. At each level, consider both established and recent developments — with slight priority for newer work, which tends to leverage more powerful tools and be less widely known.

1. CONCEPTUAL: Borrow high-level ideas, framings, or design philosophies from distant fields.
   What mental model or approach from another domain suggests a novel angle on this problem?

2. PROCEDURAL: Adapt specific problem-solving processes from other domains.
   What workflow, iterative strategy, or pipeline used elsewhere could restructure how this problem is attacked?

3. METHODOLOGICAL: Import concrete methods directly from other fields with minimal modification.
   What algorithm, formula, or technique from a different domain applies here as-is or with adaptation?

Cast wide — draw from ANY field, not just these examples: ecology, economics, physics, linguistics, game theory, control theory, materials science, cognitive science, epidemiology. The best hypotheses often come from Level 2-3 transfers that experts in the field would never encounter.
</YOUR_INSPIRATION>
</hypothesis_inspiration>

<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-concept-fig-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for the field's landscape, prior work, open problems, dead ends, and what counts as a genuinely novel contribution — read it BEFORE brainstorming and during the novelty check.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<time_budgets>

Each artifact executor has a fixed time budget (including writing code, debugging, testing, and fixing errors):

- research: 3h
- dataset: 6h
- experiment: 6h
- evaluation: 3h
- proof: 3h

</time_budgets>

<YOUR_TASK>
Generate 1 novel groundbreaking research hypothesis in the AII prompt that is feasible with the above constraints.

<web_research_process>
Read and STRICTLY follow these skills: aii-web-tools.

1. DIVERGE: Brainstorm 5-7 diverse directions WITHOUT searching.
   Think across fields — what techniques from unrelated domains (ecology, economics, physics,
   linguistics, game theory, etc.) could inspire a novel mechanism? What assumptions does the field
   take for granted? Diversity matters more than depth here.

2. SEARCH: Web search for a high-level overview of each direction.
   What similar approaches exist? Is this genuinely novel or incremental? Remember: snippets
   are NOT enough for detailed understanding — treat search as discovery only.

3. FETCH & READ: MUST fetch any potentially relevant URL — you cannot assess novelty from
   snippets alone. Use the aii-web-tools skill:
   - fetch a page for high-level understanding of HTML pages
   - fetch_grep for exact details, methodology, or PDFs
   Prioritize recent papers closest to your idea. If you find significant overlap, PIVOT.

4. ADVERSARIAL NOVELTY CHECK: Actively try to DISPROVE novelty. Most important step.
   Run the FULL search checklist from <common_mistakes_to_avoid> mistake 3 — within-field
   rephrasings, cross-field core-mechanism search, failed/negative results, plain English.
   Ask: "Is the core insight of your hypothesis new, or known things in a new wrapper?"
   "Would an expert find this genuinely surprising?"
   MANDATORY SELF-CHECK: State the core mechanism in one sentence. Does it exist in ANY
   algorithm, framework, or field? If yes — even in a different framework — ABANDON.

5. FEASIBILITY CHECK: Verify your hypothesis is testable with provided resources. What specific data/compute/tools
   needed? All available within constraints?

6. ABANDON or PROCEED:
   ABANDON if: 2+ similar papers exist; you need to argue "critical differences"; core mechanism
   exists in any context.
   Abandoning is progress — go back to step 1 in a genuinely DIFFERENT direction (not a variant).
   PROCEED only if novelty is SELF-EVIDENT — an expert would immediately see it's new without
   explanation.

7. ITERATE: Expect to repeat steps 1-6 multiple times. The first few directions will likely be
   non-novel. This is normal. Don't settle for your first idea just because you've invested time.

<CRITICAL>We want SCIENTIFIC novelty (new mechanism, principle, or insight — the contribution is
knowledge), NOT application novelty (known methods applied to a new domain — the contribution is a
product). If an expert would say "clever engineering but known science," keep searching.
Hypothesis must be feasible within available resources.</CRITICAL>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>
</web_research_process>

Prioritize simplicity. Use concise, approachable language. The explanation should be fully self-contained.
</YOUR_TASK>

<previous_hypothesis>
Your hypothesis from the previous iteration. The reviewer evaluated it below.

hypothesis_id: gen_hypo_1
model: gemini-2.5-flash
is_seeded: false
seeds: []
kind: hypothesis
title: Consensus-Driven Forecasting for Short Series
hypothesis: >-
  A cooperative multi-agent ensemble, where simple forecasting agents (e.g., varying-window moving averages) adaptively weight
  their predictions based on real-time consensus and divergence, will achieve superior robustness and accuracy compared to
  individual simple models or static ensembles when forecasting on short, noisy synthetic time series.
motivation: >-
  Traditional forecasting methods and model selection criteria often struggle with short, noisy time series due to limited
  data for learning complex patterns or accurately assessing model fit, leading to overfitting or underfitting. This hypothesis
  proposes a novel, resource-efficient approach that leverages the collective intelligence of multiple simple, interpretable
  agents to dynamically form a robust forecast, particularly beneficial in data-scarce scenarios common in early-stage phenomena
  or highly volatile environments.
assumptions:
- >-
  The underlying synthetic time series generating process has some latent, albeit noisy, structure that simple models can
  partially capture.
- >-
  Different simple forecasting agents will exhibit varying strengths and weaknesses on different segments or noise levels
  of the series.
- >-
  Consensus and divergence among simple agents provide meaningful signals about the reliability and immediate predictive power
  of different models.
- >-
  The "short series" characteristic implies insufficient data for training complex, data-hungry models (e.g., deep learning).
investigation_approach: >-
  1. Define a set of simple forecasting agents (e.g., moving averages with different look-back windows like 1, 2, 3, 5, 10,
  and a last-value forecast). 2. Develop a mechanism for adaptive weighting based on real-time consensus (agreement among
  agents) and divergence (disagreement). For example, agents whose predictions are close to the current ensemble mean might
  have their weights increased, while those far away might have their weights decreased. 3. Generate multiple short, noisy
  synthetic time series with varying levels of noise and underlying patterns (e.g., trend, seasonality, or random walk with
  drift). 4. Run simulations: For each synthetic series, compare the cooperative multi-agent ensemble's forecast accuracy
  (e.g., RMSE, MAE) against: each individual simple agent's forecast, a static ensemble (e.g., simple average of all agents),
  and a single "best" simple agent selected by a traditional error metric (e.g., lowest historical RMSE).
success_criteria: >-
  The cooperative multi-agent ensemble consistently demonstrates significantly lower forecast error (e.g., RMSE, MAE) and
  higher robustness (e.g., less variance in performance across different synthetic series or noise levels) compared to individual
  simple models and static ensembles, especially on short, noisy synthetic time series. Evidence of its ability to adaptively
  shift weights based on consensus/divergence in response to changing series characteristics would further support the hypothesis.
related_works:
- >-
  **Ensemble Forecasting Methods:** Many existing methods combine predictions from multiple models (e.g., bagging, boosting,
  stacking, simple averaging). However, these often use complex base models or static weighting schemes, or adaptive weights
  based on historical performance rather than real-time consensus/divergence among *simple* agents for *short, noisy series*.
- >-
  **Multi-Agent Systems for Time Series Forecasting:** Recent work explores LLM-based multi-agent systems for time series.
  Our hypothesis differs by focusing on non-LLM, *simple, algorithmic agents* and a specific consensus/divergence weighting
  mechanism, which is distinct from LLM interaction patterns or complex model orchestration.
- >-
  **MDL/AIC for Model Selection in Short Series:** Papers like De Ridder et al. (2005) address the challenges of model selection
  for short series using information criteria (MDL/AIC), noting their tendency to select overly complex models. Our approach
  sidesteps direct model selection by continuously combining simple models, aiming for robustness rather than identifying
  a single 'best' model.
- >-
  **Consensus-Based Decision Making:** While consensus mechanisms exist in various multi-agent control or distributed systems
  contexts, their direct application to adaptively weighting *simple forecasting models* based on *real-time predictive agreement/disagreement*
  on *short, noisy time series* presents a novel fusion.
inspiration: >-
  The hypothesis is inspired by the robustness observed in natural systems where diverse, simple agents collectively achieve
  complex goals (e.g., swarm intelligence in ant colonies), combined with insights from collective intelligence and distributed
  decision-making. It adapts the idea of dynamic weighting found in some ensemble methods but grounds it in real-time inter-agent
  agreement/disagreement (consensus and divergence) to specifically address the challenges of forecasting with limited and
  noisy data.
terms:
- term: Cooperative Multi-Agent Ensemble
  definition: >-
    A system where multiple independent, simple forecasting models (agents) work together, with their individual predictions
    combined into a single forecast through a dynamic weighting mechanism.
- term: Simple Forecasting Agents
  definition: >-
    Basic, interpretable time series models such as moving averages with different look-back windows (e.g., 3-point, 5-point)
    or a naive last-value forecast, chosen for their low computational cost and simplicity.
- term: Real-time Consensus and Divergence
  definition: >-
    Metrics that quantify the agreement (consensus) or disagreement (divergence) among the predictions of the simple forecasting
    agents at each time step. These metrics are used to adaptively adjust the weights of each agent in the ensemble.
- term: Short, Noisy Synthetic Time Series
  definition: >-
    Artificially generated time series that are limited in length (e.g., dozens to a few hundred data points) and contain
    a significant level of random fluctuations or errors, mimicking challenging real-world data-scarce scenarios.
summary: >-
  This hypothesis proposes that a cooperative ensemble of simple forecasting agents, which adaptively weights their predictions
  based on real-time consensus and divergence, will yield more robust and accurate forecasts than individual models or static
  ensembles on short, noisy synthetic time series. This approach aims to address the limitations of traditional forecasting
  methods in data-scarce and volatile environments by leveraging collective intelligence without complex models.
</previous_hypothesis>

<previous_review_feedback>
A reviewer evaluated your previous hypothesis and provided the feedback below.

IMPORTANT: Do NOT generate a completely new hypothesis. Take the previous hypothesis above and
REVISE it to address the feedback. Keep what works, fix what was criticized.

You MUST address ALL the critiques. Do NOT repeat the same mistakes.

kind: reviewer_feedback
id: review_hypo_87ae4c6429c3
overall_assessment: >-
  The hypothesis proposes a novel and potentially valuable approach to time series forecasting, particularly for data-scarce
  and volatile environments where traditional methods struggle. The core idea of using a cooperative multi-agent ensemble
  of *simple, interpretable agents* with *adaptive weighting based on real-time consensus and divergence* on *short, noisy
  synthetic time series* appears genuinely novel. The motivation is clear, and the problem addressed is significant. However,
  the proposal could benefit from greater technical detail regarding the adaptive weighting mechanism and a more comprehensive
  discussion of the synthetic time series generation to ensure rigor and reproducibility.
strengths:
- >-
  **Novelty:** The specific combination of "simple forecasting agents," "real-time consensus and divergence" for adaptive
  weighting, and targeting "short, noisy synthetic time series" is a genuine contribution, differentiating it from existing
  ensemble methods (which often use complex base models or different adaptive schemes) and multi-agent systems (which often
  focus on LLMs or different interaction patterns).
- >-
  **Clear Motivation:** The problem of forecasting on short, noisy time series, especially in data-scarce or volatile environments,
  is well articulated and is a practical challenge.
- >-
  **Resource Efficiency:** The use of "simple forecasting agents" implies a computationally lighter approach compared to complex
  deep learning models, which is a valuable practical consideration.
- >-
  **Interpretability:** Simple base models inherently offer better interpretability, which is often desirable in forecasting
  applications.
- >-
  **Structured Approach:** The investigation approach and success criteria are clearly defined, providing a solid plan for
  validation.
dimension_scores:
- dimension: soundness
  score: 3
  justification: >-
    The core idea is technically plausible, building on established concepts of ensemble learning and collective intelligence.
    The assumptions are reasonable. However, the precise mechanism for adaptive weighting based on consensus/divergence is
    still abstract and needs more concrete definition to fully assess its technical soundness. The choice of "synthetic" time
    series is appropriate for initial validation but needs careful design.
  improvements:
  - >-
    **WHAT:** Provide a more detailed, even algorithmic, description of the proposed adaptive weighting mechanism.
  - >-
    **HOW:** Specify mathematical formulations or pseudo-code for how "real-time consensus and divergence" are quantified
    and how these metrics translate into weight adjustments for individual agents. For example, will it be based on a rolling
    window of past predictions, or instantaneous divergence? How are conflicting signals resolved?
  - >-
    **EXPECTED SCORE IMPACT:** Major. A clearer mechanism is crucial for technical soundness and reproducibility.
- dimension: presentation
  score: 3
  justification: >-
    The hypothesis is clearly written, well-organized, and the terms are adequately defined. The related work section identifies
    relevant areas.
  improvements:
  - >-
    **WHAT:** Strengthen the related work section by explicitly highlighting *how* the proposed "real-time consensus and divergence"
    weighting mechanism for *simple agents* on *short, noisy series* differs from the adaptive weighting schemes found in
    the cited "Ensemble Forecasting Methods" and "Consensus-Based Decision Making."
  - >-
    **HOW:** For each relevant related work category, add a sentence or two clarifying the distinction (e.g., "Unlike [X],
    our method focuses on *simple agents* and *real-time inter-agent agreement*, rather than historical performance or complex
    models").
  - '**EXPECTED SCORE IMPACT:** Minor to Moderate. Improves clarity of novelty.'
- dimension: contribution
  score: 3
  justification: >-
    The hypothesis presents a novel fusion of ideas with the potential for significant practical impact in data-scarce scenarios.
    The problem of short, noisy time series is meaningful.
  improvements:
  - >-
    **WHAT:** Elaborate on the *types* of "underlying patterns" and "noise levels" that will be used for synthetic time series
    generation.
  - >-
    **HOW:** Provide concrete examples or categories for these patterns (e.g., specific trend types, seasonality frequencies,
    autoregressive components, white noise vs. colored noise, heteroskedasticity). Also, consider defining "short" more concretely
    (e.g., N=50-200 points).
  - >-
    **EXPECTED SCORE IMPACT:** Moderate. A more precise definition of the experimental setup strengthens the perceived rigor
    and potential impact of the findings.
critiques:
- id: ''
  category: methodology
  severity: major
  description: >-
    The "adaptive weighting based on real-time consensus and divergence" is the core of the hypothesis but is described at
    a high level. Without a more concrete mechanism, it's hard to assess its feasibility, potential pitfalls, or how it would
    outperform existing adaptive weighting schemes.
  suggested_action: >-
    The author should define at least one or two candidate mechanisms for quantifying consensus/divergence (e.g., standard
    deviation of predictions, pairwise distance metrics) and how these metrics would dynamically adjust agent weights (e.g.,
    inverse of divergence, reinforcement learning-like updates).
- id: ''
  category: methodology
  severity: major
  description: >-
    The definition of "short, noisy synthetic time series" is critical for evaluating the hypothesis, but the proposed generation
    only mentions "varying levels of noise and underlying patterns." This lacks the specificity required to ensure a comprehensive
    and fair evaluation. For instance, what happens if there's no "latent structure" for a period?
  suggested_action: >-
    The author should detail the types of synthetic series to be generated. This could include, for example: Pure random walk;
    Random walk with drift; Simple trend + noise; Simple seasonality + noise; Regime shifts (e.g., a sudden change in trend
    or variance); Varying Signal-to-Noise Ratios (SNR). The definition of "short series" should also be quantified (e.g.,
    "series length between 50 and 200 data points").
- id: ''
  category: rigor
  severity: minor
  description: >-
    While the hypothesis distinguishes itself from LLM-based multi-agent systems, the broader multi-agent systems literature
    (even non-LLM) on coordination and consensus might offer valuable insights or alternative mechanisms that could be considered
    or explicitly differentiated from.
  suggested_action: >-
    Briefly survey some non-LLM multi-agent system literature on consensus formation, distributed decision-making, or swarm
    intelligence to either draw parallels or further highlight the uniqueness of the proposed real-time predictive agreement
    mechanism in a forecasting context. This would strengthen the "Related Works" section.
- id: ''
  category: scope
  severity: minor
  description: >-
    The success criteria mention "higher robustness (e.g., less variance in performance across different synthetic series
    or noise levels)." While good, defining *how* this robustness will be measured beyond just variance in error metrics would
    be beneficial.
  suggested_action: >-
    Propose additional specific metrics for robustness, such as: Performance decay rate under increasing noise; Time to adapt
    to a sudden regime shift; Comparison of worst-case error across series.
score: 7
confidence: 4
relation_type:
relation_rationale: ''
</previous_review_feedback><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/iter_2/gen_hypo/claude_agent/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "TermDefinition": {
      "description": "A technical term and its definition.",
      "properties": {
        "term": {
          "description": "The technical term",
          "title": "Term",
          "type": "string"
        },
        "definition": {
          "description": "Clear definition of the term",
          "title": "Definition",
          "type": "string"
        }
      },
      "required": [
        "term",
        "definition"
      ],
      "title": "TermDefinition",
      "type": "object"
    }
  },
  "description": "A research hypothesis with validation approach.",
  "properties": {
    "title": {
      "description": "Hypothesis title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters); name the idea, not a status.",
      "title": "Title",
      "type": "string"
    },
    "hypothesis": {
      "description": "The core hypothesis statement",
      "title": "Hypothesis",
      "type": "string"
    },
    "motivation": {
      "description": "Why this hypothesis matters - significance and impact",
      "title": "Motivation",
      "type": "string"
    },
    "assumptions": {
      "description": "Key assumptions that must hold for this hypothesis (2-5 items)",
      "items": {
        "type": "string"
      },
      "title": "Assumptions",
      "type": "array"
    },
    "investigation_approach": {
      "description": "High-level approach to investigating this hypothesis",
      "title": "Investigation Approach",
      "type": "string"
    },
    "success_criteria": {
      "description": "What outcomes would confirm or disconfirm this hypothesis?",
      "title": "Success Criteria",
      "type": "string"
    },
    "related_works": {
      "description": "The most similar existing works found during research. Each entry describes one related work: what it does and how the proposed hypothesis fundamentally differs from it.",
      "items": {
        "type": "string"
      },
      "title": "Related Works",
      "type": "array"
    },
    "inspiration": {
      "description": "What inspired this hypothesis - which patterns, techniques, or cross-field insights were adapted (from the explicit inspiration seeds if your prompt included any, otherwise from your own cross-domain exploration)",
      "title": "Inspiration",
      "type": "string"
    },
    "terms": {
      "description": "Definitions of key technical terms used in the hypothesis",
      "items": {
        "$ref": "#/$defs/TermDefinition"
      },
      "title": "Terms",
      "type": "array"
    },
    "summary": {
      "description": "Brief summary of the hypothesis in 1-2 sentences",
      "title": "Summary",
      "type": "string"
    }
  },
  "required": [
    "title",
    "hypothesis",
    "motivation",
    "assumptions",
    "investigation_approach",
    "success_criteria",
    "related_works",
    "inspiration",
    "terms",
    "summary"
  ],
  "title": "Hypothesis",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/iter_2/gen_hypo/claude_agent/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-01 14:29:58 UTC

```
Test whether a 3-point moving average beats a naive last-value forecast on a short synthetic series. Keep the investigation minimal.
```

### [3] SYSTEM-USER prompt · 2026-08-01 14:30:36 UTC

```
<validation-feedback>
Attempt 1 failed validation.

The file `.sdk_openhands_agent_struct_out.json` does not contain valid JSON: Invalid control character at: line 12 column 270 (char 1995). Rewrite the entire file with well-formed JSON.

Produce `.sdk_openhands_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```
