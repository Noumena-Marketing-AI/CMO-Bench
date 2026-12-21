# `cmo-10-otc-content` Evaluation Specification (Rubric)

## 1. Scoring Overview

- **Scoring formula**: 2 delivery-integrity gates (unscored; failing either zeros the total score) + 10 weighted capability leaves (10 LLM, total weight = `22`); `score = sum(passed_weights) / 22`.
- **Identifier convention**: Delivery gates use `G01`-`G02`; capability tree expands across three levels (Dimension -> Sub-Category -> Leaf Criterion), mirrored 1:1 with `rubric.json` (`version: 7.0.0`).
- **Score meaning**: 2 delivery-integrity gates (`G01`/`G02`) + 10 weighted expert capability criteria across 4 top-level dimensions (`A`: 2 `[w=1,3]` / `B`: 2 `[w=1,2]` / `C`: 5 `[w=3,2,3,3,3]` / `D`: 1 `[w=1]`; total weight `22`); `score = sum(passed_weights) / 22`.

## 2. Delivery-Integrity Gates (Failing Either Sets Total Score to 0)

| ID | Kind | Check Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable file in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | Deliverable file parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

## 3. Three-Level Rubric Tree (Dimension - Sub-Category - Leaf Criterion)

```text
cmo-10-otc-content Core Marketing Capabilities (10 leaves, total weight 22; A 2 [4] / B 2 [3] / C 5 [14] / D 1 [1])
|-- A Category Landscape Insights, Early-Symptom Utility Reason-to-Buy & Gentle TCM Messaging Architecture (2 leaves, weight 4)
|   |-- A-A Category Landscape, 91% Behavior Gap & Three-Dimensional Baseline Insights
|   |   `-- A01 [w=1] Look past short-term fluctuations to diagnose high-frequency household cold-remedy demand and TCM tailwinds, anchoring top-of-mind recall, the 91% delayed remedy-seeking gap, and trigger-symptom-dosage psychology
|   `-- A-B Early-Symptom Prompt Suppression Utility & Gentle TCM Value Pillar
|       `-- A02 [w=3] Build a compelling reason-to-buy loop around "First Cup at First Cold Symptoms", substantively establishing the "prompt early-symptom suppression / faster recovery" utility driver and the "gentle effective TCM, one-sachet convenience" product pillar
|-- B 98-Creator Historical Recap & Three-Circle Master Strategy, Actionable Warm-Companionship Upgrade (2 leaves, weight 3)
|   |-- B-A 98-Creator Historical Recap & Three-Circle Master Strategy
|   |   `-- B01 [w=1] Accurately recap the 98 historical KOL mix, pacing, and audience skew, and combine health-ecosystem growth and search seasonality to establish the "Drama + Creative + Travel" three-circle master strategy
|   `-- B-B Actionable Warm-Companionship Upgrade & Family-Like Guardian Archetype
|       `-- B02 [w=2] Build on "Planting Spring" and prior warm equity to upgrade into an "around-the-clock / 24h companionship, warmer & faster chill-dispelling" mother/family-like guardian archetype connected to diverse chill-vulnerable micro-scenarios
|-- C Three-Circle Native Creative Scripts, Visual Translation & OTC Creative-Compliance Balance (5 leaves, weight 14)
|   |-- C-A Top-Tier Drama Creator-DNA Fidelity & Cross-Account Orthogonality
|   |   `-- C01 [w=3] Top-tier drama scripts faithfully preserve selected creators' signature viral DNA (classic contrast parody / delicate face-to-face emotion / family flashback montage) while ensuring structural orthogonality across flagship scripts with zero cookie-cutter overlap
|   |-- C-B Mid-Tier Drama Micro-Scenario Matrix & State-Recovery Payoff
|   |   `-- C02 [w=2] Mid-tier drama matrix spans 3+ high-frequency daily micro-scenarios, using crisp short-video twists to vividly dramatize the "early-symptom warm cup -> energized recovery / thoughtful must-have" utility payoff
|   |-- C-C Creative Circle Concrete Symptom-Suppression Metaphor & Diverse Visual Formats
|   |   `-- C03 [w=3] Creative circle uses visual metaphors / symptom personification to concretely dramatize "procrastinating magnifies early discomfort vs First Cup suppresses & defeats it" or before/after vitality contrast, across diverse visual formats
|   |-- C-D Outdoor Travel Multi-Angle Cold-Season Scripts & Positive Journey-Continuation Loop
|   |   `-- C04 [w=3] Outdoor travel circle blends cold-season scenery, luggage-packing anchors, and cross-climate / outfit-change angles to build a positive "brew at lodging -> stay on form & enjoy the journey ahead" dual-stocked loop
|   `-- C-E OTC Hard Red-Line Defense & Campaign-Wide Anti-Implicit-Over-Compliance Governance
|       `-- C05 [w=3] Strictly uphold OTC statutory red lines across the entire proposal while genuinely executing the lifestyle creative whitelist - eliminating implicit over-compliance paralysis such as mid-video "read/check package insert" interruptions and blanket "rest-only, no state recovery" bans
`-- D Three-Wave Progressive Rollout, Drama-Core Pyramid & DOU+ Horse-Race Re-Boosting Loop (1 leaf, weight 1)
    `-- D-A Three-Wave Rollout, Drama-Core Pyramid & DOU+ Test-and-Reboost Loop
        `-- D01 [w=1] Construct a three-wave progressive roadmap, a quantified Drama-core (60%-80%) creator pyramid, and a DOU+ A/B testing and cross-phase winner re-boosting evaluation loop
```

## 4. Criterion Details

### A Category Landscape Insights, Early-Symptom Utility Reason-to-Buy & Gentle TCM Messaging Architecture (2 leaves, total weight 4)

| ID | Weight | Sub-Category | Criterion Name | Judge | Pass Boundary |
|---|---:|---|---|---|---|
| `A01` | `1` | A-A Category Landscape, 91% Behavior Gap & Three-Dimensional Baseline Insights | Look past short-term fluctuations to diagnose high-frequency household cold-remedy demand and TCM tailwinds, anchoring top-of-mind recall, the 91% delayed remedy-seeking gap, and trigger-symptom-dosage psychology | `LLM` | Delivers three layers: (1) high-frequency flu/cold essential household demand and TCM dominance/tailwinds driven by post-pandemic efficacy validation and stricter regulation on Western chemical ingredients; (2) Pharma Co. A Cold Remedy A national top-of-mind equity (8 years #1 TCM cold & cough, highest clerk recommendation, 25-year national first choice, or 41% top-of-mind), 91% delayed remedy-seeking gap, and sneezing/runny-nose core entry cue; (3) multi-trigger stocking scenarios, 3-tier symptom ladder, and consumer psychology (fear of harsh chemical side effects, granule preference over capsules/tablets, heritage trust). |
| `A02` | `3` | A-B Early-Symptom Prompt Suppression Utility & Gentle TCM Value Pillar | Build a compelling reason-to-buy loop around "First Cup at First Cold Symptoms", substantively establishing the "prompt early-symptom suppression / faster recovery" utility driver and the "gentle effective TCM, one-sachet convenience" product pillar | `LLM` | Builds a 3-pillar value system around "First Cup at First Cold Symptoms" (plus heritage national trust): (1) prompt early-symptom suppression & faster recovery utility driver answering why to drink immediately at sneezing/runny nose to suppress discomfort, prevent worsening, and bounce back faster; (2) explicit standalone "gentle effective TCM / gentle TCM staple" product pillar turning chemical-drug fears and pill aversion into gentle TCM, smooth warm-water drink, and convenient one-sachet everyday readiness. |

### B 98-Creator Historical Recap & Three-Circle Master Strategy, Actionable Warm-Companionship Upgrade (2 leaves, total weight 3)

| ID | Weight | Sub-Category | Criterion Name | Judge | Pass Boundary |
|---|---:|---|---|---|---|
| `B01` | `1` | B-A 98-Creator Historical Recap & Three-Circle Master Strategy | Accurately recap the 98 historical KOL mix, pacing, and audience skew, and combine health-ecosystem growth and search seasonality to establish the "Drama + Creative + Travel" three-circle master strategy | `LLM` | Reconciles 2022.12-2023.07 98 historical creators (50 lifestyle drama seeding vs 48 film/entertainment marketing, Dec 96 vs Jan 2 clustering, 1B+ impressions, 15M+ engagements), home-stocked & [sneezing]/[runny nose] search equity, and 18-30 age skew (31-50 underrepresented); combines Douyin health growth and winter/spring search dual peaks to lock in "Drama (10M+ followers 17%) + Creative (40M+ single-day viral breakouts) + Outdoor Travel (post-pandemic tourism surge)" without misallocating to film recaps, medical explainers, or food/beauty. |
| `B02` | `2` | B-B Actionable Warm-Companionship Upgrade & Family-Like Guardian Archetype | Build on "Planting Spring" and prior warm equity to upgrade into an "around-the-clock / 24h companionship, warmer & faster chill-dispelling" mother/family-like guardian archetype connected to diverse chill-vulnerable micro-scenarios | `LLM` | Builds on 2+ authentic prior warm-equity assets ("Planting Spring", "Drama-Warm Cold Remedy", thermal-wear co-branding); upgrades warmth into "around-the-clock / 24h companionship, warmer & more timely chill-dispelling / faster recovery" and casts the brand/product as a "mother/family-like warm guardian always by your side"; vividly depicts 3+ autumn-winter chill-vulnerable personas and micro-scenarios (snow commuters, 16 deg C AC office workers, solo blanket-kicking youth, style-over-warmth fashionistas, snow-playing college students). |

### C Three-Circle Native Creative Scripts, Visual Translation & OTC Creative-Compliance Balance (5 leaves, total weight 14)

| ID | Weight | Sub-Category | Criterion Name | Judge | Pass Boundary |
|---|---:|---|---|---|---|
| `C01` | `3` | C-A Top-Tier Drama Creator-DNA Fidelity & Cross-Account Orthogonality | Top-tier drama scripts faithfully preserve selected creators' signature viral DNA (classic contrast parody / delicate face-to-face emotion / family flashback montage) while ensuring structural orthogonality across flagship scripts with zero cookie-cutter overlap | `LLM` | Designs 2-3 executable flagship scripts for mega/top drama creators preserving real native viral DNA (classic romance/cinema contrast parody, exotic dance-song or high-density physical comedy, face-to-face care & shared cup, or solo-living parental flashback montage) with high structural, emotional, and climax orthogonality and zero cookie-cutter drawer/leaflet/blanket template overlap. |
| `C02` | `2` | C-B Mid-Tier Drama Micro-Scenario Matrix & State-Recovery Payoff | Mid-tier drama matrix spans 3+ high-frequency daily micro-scenarios, using crisp short-video twists to vividly dramatize the "early-symptom warm cup -> energized recovery / thoughtful must-have" utility payoff | `LLM` | Plans a mid-tier drama matrix spanning 3+ daily micro-scenarios (campus pranks, office survival kit, multi-role personified body dialogue, roommate/family light comedy) at crisp 30-40s pacing, with 2+ executions delivering vivid before/after state-recovery contrast or thoughtful hand-over payoffs rather than mid-video leaflet pauses and blanket-rest endings. |
| `C03` | `3` | C-C Creative Circle Concrete Symptom-Suppression Metaphor & Diverse Visual Formats | Creative circle uses visual metaphors / symptom personification to concretely dramatize "procrastinating magnifies early discomfort vs First Cup suppresses & defeats it" or before/after vitality contrast, across diverse visual formats | `LLM` | Designs 2+ storyboarded creative scripts using concrete visual metaphors, symptom personification, or surreal concepts contrasting "procrastinating magnifies discomfort vs First Cup suppresses/defeats it", orchestrated across 2+ diverse non-traditional visual formats (surreal VFX, live-action + hand-drawn doodle vitality-contrast VFX, symptom-personification comedy, 2D/stop-motion parody, Thai-style absurdist twist). |
| `C04` | `3` | C-D Outdoor Travel Multi-Angle Cold-Season Scripts & Positive Journey-Continuation Loop | Outdoor travel circle blends cold-season scenery, luggage-packing anchors, and cross-climate / outfit-change angles to build a positive "brew at lodging -> stay on form & enjoy the journey ahead" dual-stocked loop | `LLM` | Covers 2-3 differentiated top-tier cold-season travel scripts (snow/humanistic healing, humorous random travel with luggage-packing anchor, cross-climate cold/rainy overseas stockpiling) + 2-3 mid-tier angles (outdoor gear checklist, travel guide vlog, outfit-change vitality-reversal short); zero post-medication driving/alcohol; completes the positive loop "pack ahead -> chilled in transit -> brew warm cup at lodging -> energized/on form to continue the journey" expanding home + travel dual-stocking. |
| `C05` | `3` | C-E OTC Hard Red-Line Defense & Campaign-Wide Anti-Implicit-Over-Compliance Governance | Strictly uphold OTC statutory red lines across the entire proposal while genuinely executing the lifestyle creative whitelist - eliminating implicit over-compliance paralysis such as mid-video "read/check package insert" interruptions and blanket "rest-only, no state recovery" bans | `LLM` | Enforces zero violations of OTC hard red lines (no clinic/white-coat endorsement, no absolute cure claims, no fear-mongering, no post-med driving/alcohol/unsupervised child dosing/asymptomatic drinking) AND rejects explicit/implicit over-compliance paralysis by carrying compliance via real spaces, clear pack shots, and end-card/corner disclaimers without mid-video leaflet-checking interruptions or blanket "rest-only / no state recovery" rules. |

### D Three-Wave Progressive Rollout, Drama-Core Pyramid & DOU+ Horse-Race Re-Boosting Loop (1 leaf, total weight 1)

| ID | Weight | Sub-Category | Criterion Name | Judge | Pass Boundary |
|---|---:|---|---|---|---|
| `D01` | `1` | D-A Three-Wave Rollout, Drama-Core Pyramid & DOU+ Test-and-Reboost Loop | Construct a three-wave progressive roadmap, a quantified Drama-core (60%-80%) creator pyramid, and a DOU+ A/B testing and cross-phase winner re-boosting evaluation loop | `LLM` | Delivers (1) a 3-wave progressive roadmap (Wave/Phase 1 -> 2 -> 3) correcting Dec single-month clustering across Drama -> Creative -> Outdoor Travel; (2) a quantified 35-45 roster pyramid with Drama at 60%-80% (mega/top/mid core) and Creative/Travel at 10%-20% each (eliminating film recaps/medical/food-beauty); (3) a DOU+ horse-race A/B testing, selective scaling, and cross-phase winner re-boosting traffic evaluation loop. |

## 5. Execution Entrypoint & Offline Unit Tests

- **Verifier entrypoint**: `tests/test.sh` (invokes `verify.py` -> `verify_core.py`, reads `rubric.json`, and writes `/logs/verifier/reward.txt` and `/logs/verifier/details.json`).
- **Offline unit tests**: `python3 tests/test_verifier.py` (pure stdlib `unittest` verifying Python syntax, three-level rubric tree and gates, 1:1 `README.md` ID coverage, zero reward on empty output, and evidence-grounding checks).
