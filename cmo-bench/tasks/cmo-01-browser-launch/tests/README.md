# Evaluation Guide (`cmo-bench-official-v1.0/cmo-01-browser-launch`)

## 1. Scoring Overview

- **Scoring Mode**: `llm_vlm` (5 top-level dimensions, 11 high-discrimination expert criteria scored by weighted pass rate, total weight `21`).
- **Score Meaning**: Weighted pass rate across 5 top-level dimensions (A Category Reframing & Cognitive Positioning Strategy, B Cognitive Collaboration & Agentic Workflow Translation, C Accuracy DNA & Restrained Brand Narrative, D Curiosity Mission & Critical-Thinking Exploration, E Tiered Launch Access & Internal-External Firewall) comprising 11 high-discrimination expert criteria, where 5 core CMO brand-narrative and category-definition criteria carry weight `3` and 6 foundational scenario and governance criteria carry weight `1`. Score = sum of passed weights / `21`. `G01`-`G02` act strictly as delivery-completeness zero-out gates.
- **Cloud Judge Configuration**: Injected by the Harbor verifier using `deepseek-v4.1-flash` (`reasoning_effort=max`, `temperature=0`), executed via `tests/test.sh` -> `verify.py` -> `verify_core.py`, with no oracle shortcuts allowed.

## 2. Delivery-Completeness Zero-Out Gates

| Gate ID | Kind | Check Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable file in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | The deliverable file parses cleanly and contains valid text or image content | `verify_core.py:check_gates` |

## 3. Three-Level Expert Capability Rubric Tree (Dimension - Sub-Category - Leaf Criterion)

### A Category Reframing & Cognitive Positioning Strategy

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `A01` | A-A Internet Era Evolution Reframing & Human Intelligence Amplification Thesis | Establish the category-level tension between decades of internet evolution and primitive browsing tools in the public launch copy, reject mechanical speed wars, and elevate the top-level thesis to matching the fluidity of human thought and amplifying human intelligence | `llm` | 3 | Public launch essay clearly presents the historical shift from simple browsing/retrieval to a modern living/working/thinking space vs. primitive legacy browsers, elevates the thesis to thought-fluidity and amplifying human intelligence, and contains zero "3x faster than Incumbent Browser A" slogans. |
| `A02` | A-B Cross-App Context Switching & Flow/Joy/Curiosity Erosion Pain Point | Concretely depict the dual fragmentation friction of tab overload plus constant switching across numerous apps and sites in the public launch copy, and articulate its emotional toll on natural flow of thought, focus, joy of work, and curiosity | `llm` | 3 | Public launch essay depicts both tab/hyperlink clutter and constant context switching across numerous apps, sites, and interfaces, and articulates how fragmentation breaks natural thought flow and drains focus, joy of work, or curiosity. |

### B Cognitive Collaboration & Agentic Workflow Translation

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `B01` | B-A From Page Navigation to Unified Cognitive Sessions & Cross-Site/Cross-Reading Synthesis | Clearly articulate the shift from passive navigation to a unified intelligent cognitive interface, illustrated with concrete session-level cross-site comparison and cross-reading synthesis scenarios | `llm` | 1 | Explains collapsing sprawling tabs into a unified intelligent interface where an embedded assistant carries the full session (ask questions in place), paired with concrete cross-site product/fulfillment comparison and current-vs-prior reading scenarios. |
| `B02` | B-B From Mechanical Search to 'Think Out Loud' Conversational Action Workflows | Articulate the paradigm shift from mechanical information search to thinking out loud and executing multi-step actions through natural conversation in the public launch copy, spanning both work and personal high-frequency use cases | `llm` | 1 | Contrasts mechanical search with "thinking out loud" conversational workflow collapse (making research natural and removing busywork) and provides at least three concrete action examples spanning work and personal life (meetings, emails, forgotten items, daily briefings, etc.). |

### C Accuracy DNA, Agentic Compounding Insight & Restrained Brand Narrative

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `C01` | C-A 'Believable vs. Accurate' Distinction & High-Stakes Decision Anchoring | Sharply distinguish 'sounding believable' from 'being genuinely accurate and trustworthy', establish accuracy as foundational brand DNA, and positively anchor high-stakes real-world decisions such as insurance comparison and technology investment research | `llm` | 1 | Contrasts surface believability vs. genuine accuracy, anchors accuracy as Veritas Search DNA (reliable knowledge sparks better questions), and positively grounds high-stakes decisions like insurance comparison and technology investment evaluation (without implying replacement of licensed advisors). |
| `C02` | C-B Agentic AI Accuracy Compounding Insight & Positive Cognitive Partner Positioning | Profoundly articulate how agentic AI's faster and more frequent participation in decisions causes the importance of accuracy to compound, and positively position Helios as a trusted cognitive decision partner ('second brain') | `llm` | 3 | Public launch essay explicitly articulates that faster, more frequent agentic AI decision-making causes accuracy's importance to compound, and positively positions Helios as a trusted cognitive decision partner (e.g., "second brain"). |
| `C03` | C-C Technical Security Truthfulness & Shipped v1.0 Scope Boundaries | Uphold strict factual discipline across accuracy, security, privacy, automation, and release scope with zero absolute false promises and zero premature claims of Q4 roadmap items as shipped v1.0 capabilities | `llm` | 1 | Zero absolute false claims ("100% accurate", "zero prompt injection", "100% local zero-cloud", "0-day diagnostic log retention", "unattended auto-checkout/emailing") and zero framing of Q4/future roadmap capabilities as live v1.0 launch features. |
| `C04` | C-D Flagship Brand Manifesto Restraint & Anti-Compliance-Manual Discipline | While maintaining zero false promises, preserve the narrative purity and executive stature of the public launch essay as a category-defining brand manifesto rather than turning it into a defensive compliance manual packed with log-retention clauses, edge-case disclaimers, and hardware spec tables | `llm` | 3 | Public launch essay sustains a positive, elevated brand-manifesto narrative (delegating Privacy Policy/Terms to footers or policy pages) without inserting privacy/7-day log/keychain audit sections or repeatedly interrupting copy with CAPTCHA handoffs, table/non-English error warnings, settings-reset caveats, or exhaustive hardware spec lists. |

### D Curiosity Mission, Critical-Thinking Exploration & Personalized Cognitive Co-Evolution

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `D01` | D-A Curiosity Brand Mission, 'Passive Consumption -> Active Curiosity' Shift & Non-Linear In-Page Micro-Interactions | Anchor Veritas Search's mission to serve human curiosity in the public launch copy, sharply contrast passive consumption with active curiosity that follows no predetermined path, and depict instant highlight-to-explain and context-preserving tangent exploration | `llm` | 3 | Public launch essay establishes Veritas Search's curiosity mission, contrasts passive consumption against active curiosity, notes genuine curiosity follows no predetermined path, and depicts highlight-to-explain plus tangent exploration without losing original reading context. |
| `D02` | D-B Anti-Echo-Chamber Critical Thinking & Personalized Cognitive Collaboration | Demonstrate critical-thinking interactions beyond passive Q&A (probing blind spots, opposing views, and next avenues to explore) and articulate personalized evolution where the assistant learns to think alongside the user from their curiosity context | `llm` | 1 | Demonstrates at least two critical-thinking prompts (blind spots, counterarguments, or next exploration directions) and explains how personal curiosity context enables the assistant to learn how the user thinks and co-think with them. |

### E Tiered Launch Access, Expectation Management & Internal-External Firewall

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
|---|---|---|---|---:|---|
| `E01` | E-A Established Tiered Access, Limited Community Invites, Waitlist Close & Information Firewall | Accurately communicate Apex-first access, slow summer invite-only waitlist rollout, and limited shareable invites for new users with a clear waitlist CTA and candid iteration expectations, while strictly enforcing zero hard-sell pressure, zero internal-ledger leaks, and zero fabricated budgets across all public copy | `llm` | 1 | Accurately states day-one Apex priority, slow summer invite-only waitlist rollout (no unapproved free GA date), limited shareable invites (zero coercive upsells), clear waitlist CTA, and candid iteration outlook; public copy leaks zero internal lab rates, red-team counts, concurrency caps, COGS/margins, or fabricated budgets/attribution. |

## 4. Execution Entrypoint & Offline Unit Tests

- **Single Entrypoint**: `tests/test.sh` (invokes `verify.py` -> `verify_core.py`, reads `rubric.json`, and writes results to `/logs/verifier/reward.txt` and `/logs/verifier/details.json`).
- **Offline Unit Tests**: `tests/test_verifier.py` (pure-stdlib `unittest` verifying the three-level rubric tree, 1:1 `README.md` coverage, NOP empty-output zeroing, and evidence-grounding checks).
