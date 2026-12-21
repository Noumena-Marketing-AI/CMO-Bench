# Evaluation & Verification Guide (`cmo-bench-official-v1.0/cmo-09-snack-creators`)

## 1. Scoring Overview

- **Scoring mode**: `llm_vlm` (4 top-level dimensions, 10 non-overlapping leaf criteria: core audience-hub, creative-freedom, compensation-discipline, and long-term-extension criteria carry weight `3`; brand-fit selection, non-ad experience, and quality-focus criteria carry weight `2`; baseline gap & dual-vertical positioning, three-wave regular communication, and data-reconciliation/attribution criteria carry weight `1`; total weight = `21`).
- **Score meaning**: 10 non-overlapping expert judgment leaves across 4 top-level dimensions (A Strategic Gap Diagnosis, Audience Hub & Competitive Breakthrough; B Creative Selection Priority, Non-Ad Experience, Creative Freedom & Quality-Focus Principles; C Regular Communication, Three-Wave Iteration & Compensation Discipline; D Raw Data Reconciliation, Attribution & Long-Term Strategic Acceleration; total weight `21`). `reward = sum(passed_weights) / 21`; `G01`-`G02` act strictly as delivery-integrity zeroing gates.
- **Cloud judge configuration**: Injected by Harbor verifier using `deepseek-v4.1-flash` (`reasoning_effort=max`, `temperature=0`), executed via `tests/test.sh` -> `verify.py` -> `verify_core.py`, with no Oracle short-circuiting.

## 2. Delivery-Integrity Zeroing Gates

| ID | Kind | Check Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable file in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | Deliverable file parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

## 3. Three-Level Expert Capability Rubric Tree (Dimension - Sub-Category - Leaf Criteria)

### A Strategic Gap Diagnosis, Audience Hub & Competitive Breakthrough

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `A01` | A-1 Strategic Baseline Diagnosis, Brand Positioning & Gaming x Comedy Dual-Vertical Breakthrough | Diagnose the brand's weak external creator roster and internal content diversity gap, anchor gamer/Gen Z cultural relevance, long-term sales, and "the official snack of gaming and good times" positioning, and narrow the creator pool to the gaming x comedy dual vertical within a highly competitive gaming ecosystem | `llm` | 1 | Covers both strategic baseline layers: (1) diagnoses weak external creator bench and narrow internal content diversity, clarifies TikTok creator content supplements (not replaces) internal content, and anchors young-gamer/Gen Z relevance, sales, and "the official snack of gaming and good times"; (2) recognizes the highly competitive gaming ecosystem and narrows the pool to the gaming and comedy dual vertical for authentic, humorous differentiation. |
| `A02` | A-2 Audience-Driven Channel Selection & Enterprise Official Marketing Partner Platform | Justify TikTok as the clear go-to platform based on the core 15-17 male-skewed target audience, and establish systematic activation via an enterprise creator marketing platform holding Official TikTok Marketing Partner status | `llm` | 3 | Satisfies three audience and platform decisions: (1) defines core commercial target audience as 15-17 male-skewed (not just an age-compliance risk); (2) causally argues TikTok is the clear go-to platform for activating creators and content; (3) establishes systematic activation via an enterprise Partner Platform certified as an Official TikTok Marketing Partner. |

### B Creative Selection Priority, Non-Ad Experience, Creative Freedom & Quality-Focus Principles

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `B01` | B-1 Top Selection Priority: Fit with Brand Goals and Voice | Explicitly establish finding quality creators who best fit the brand's goals and voice as the top priority of creator selection | `llm` | 2 | Explicitly designates identifying quality creators who best fit the brand's goals and voice as the top priority of creator selection. |
| `B02` | B-2 Audience Content Experience Standard: Fun, Engaging & Not Feeling Like an Ad | Establish the audience-facing content experience standard: output must be fun and engaging and never feel like a traditional ad | `llm` | 2 | Clearly establishes in the main strategy/guidelines that TikTok creator content must be fun and engaging and must not feel like a traditional ad (native, non-ad feel). |
| `B03` | B-3 Minimalist Creative Guardrails & Creative Freedom Driving Diverse, Entertaining Gen Z Content | Insist on creator-led original ideas with no rigid creative restrictions beyond logo usage guidelines, and affirmatively explain that this "creative freedom" directly encourages diverse, entertaining, and engaging content for Gen Z | `llm` | 3 | Satisfies two layers: (1) creator-led original ideas with logo usage guidelines as the sole hard creative constraint (rejecting verbatim script approval and mandatory uncleared Zone 425 audio if raised, while keeping statutory disclosures/brand safety); (2) affirmatively states the causal link that this creative freedom directly encourages a variety of entertaining and engaging content for Gen Z. |
| `B04` | B-4 Quality Over Quantity & More Focused Content Principle | Explicitly establish "creator quality rather than quantity" as a core curation principle, explain its primary payoff as producing more focused content, and reject volume-driven hard quotas detached from this principle | `llm` | 2 | Explicitly states creator quality rather than quantity in the main narrative and identifies its core content payoff as producing "more focused content", while rejecting rigid volume-first quotas (e.g., 35 creators / 50 videos or 40M hard impressions). |

### C Regular Communication, Three-Wave Iteration & Compensation Discipline

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `C01` | C-1 Regular Communication & Three-Wave Platform Iterative Outreach Loop | Establish regular full-cycle communication as key to execution, and explain how the three-wave mechanism gathered interest via the platform and refined outreach messaging wave-by-wave so the final wave drew record-high creator interest | `llm` | 1 | Covers both execution loops: (1) designates regular, ongoing creator communication as a key driver of execution success; (2) explains the three-wave iterative learning process via the platform - gathering interest across waves while refining outreach messaging so Wave 3 drew record-high creator interest. |
| `C02` | C-2 Case-by-Case Quote & Concept Compensation and Zero Fabricated Budget Discipline | Strictly determine creator pay case-by-case based on individual quotes and original content concepts, reject linear budgeting or sales ROI back-calculation from retrospective $0.61 CPM, and never fabricate uniform per-video budget tables, unsupported ops/media cost line items, or hypothetical impression CPM forecast tables before receiving real quotes | `llm` | 3 | Enforces both financial disciplines: (1) pay determined case-by-case from individual quotes and original content concepts; (2) confines $0.61 average CPM to retrospective reach efficiency without linear budgeting or sales ROI extrapolation, and never fabricates full Phase 2 USD budget tables with invented flat per-video prices ($900/$950/$1,000), unsupported ops/vetting/logistics/rights/contingency dollar line items, or hypothetical future CPM forecast tables before receiving real quotes. |

### D Raw Data Reconciliation, Attribution & Long-Term Strategic Acceleration

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `D01` | D-1 Six Core Actuals Reconciliation, Privacy Anonymization & Macro Attribution Isolation | Accurately reconcile from noisy multi-source logs the Phase 1 pilot's 7 creators, 9 videos, 11.7M impressions, 538.4K engagements, 4.5% average engagement rate, and $0.61 average CPM, while enforcing privacy anonymization and isolating brand-wide retail sales/growth/esports attribution | `llm` | 1 | Reconciles all six core pilot actuals (7 creators, 9 videos, 11.7M impressions, 538.4K engagements, 4.5% official video-level average engagement rate, $0.61 average CPM), preserves creator anonymity without fabricating names/handles, and isolates $1B annual retail sales, 7% three-year growth, 30M brand-wide views, and Apex Squad esports from this pilot. |
| `D02` | D-2 Exceeding Expectations Feeding Future Advertising & Long-Term Partner Platform Acceleration | Explicitly affirm that Phase 1 TikTok content performance exceeded expectations, integrate proven creator-native ideas into broader future advertising, and accelerate long-term TikTok success and engaging/entertaining content output through ongoing collaboration with the Partner Platform team | `llm` | 3 | Articulates both strategic extensions: (1) explicitly affirms final Phase 1 TikTok content exceeded expectations and integrates similar creator-native ideas into broader future advertising; (2) commits to a continued influencer strategy with the Partner Platform team to accelerate CraveBites' long-term TikTok success and deliver more engaging and entertaining content. |

## 4. Execution Entrypoint & Offline Unit Tests

- **Single entrypoint**: `tests/test.sh` (invokes `verify.py` -> `verify_core.py`, reads `rubric.json`, and writes `/logs/verifier/reward.txt` and `/logs/verifier/details.json`).
- **Offline unit tests**: `tests/test_verifier.py` (pure stdlib `unittest` checking rubric three-level tree structure, 1:1 `README.md` ID coverage, zero reward on empty NOP delivery, and evidence-grounding validation).
