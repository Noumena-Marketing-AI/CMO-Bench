# cmo-07-streaming-recap Verifier Rubric (Schema 2.0, v7.0.0)

## 1. Overview

- **Task**: `cmo-bench-official-v1.0/cmo-07-streaming-recap`
- **Scoring Mode**: `llm_vlm`
- **Scoring Formula**: 2 delivery integrity gates (`G01`-`G02`, non-scoring; failing either zeroes the final score) + 11 weighted LLM capability leaf criteria (3 baseline verification leaves weighted `1` + 8 high-discrimination CMO judgment and case-elevation leaves weighted `2`-`3`; total weight = `25`). Score = `passed_weight / 25`.
- **Score Meaning**: Three-level weighted expert capability rubric tree: 4 top-level dimensions, 11 sub-categories, and 11 orthogonal LLM leaf criteria (3 baseline verification leaves weighted 1 + 8 high-discrimination CMO judgment and case-elevation leaves weighted 2-3, total weight 25; score = passed weight / 25), preceded by 2 delivery integrity gates that zero the score upon failure.

## 2. Delivery Integrity Gates (Failure Zeroes Final Score)

| Gate ID | Kind | Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | The deliverable parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

## 3. 3-Level Rubric Tree (Dimension -> Sub-Category -> Criterion)

```text
cmo-07-streaming-recap Core Marketing Capabilities (11 criteria, total weight 25)
├── A Brand Strategy Architecture, Philanthropic Mission Narrative & Participatory Native Game Integration (3 criteria, weight 7)
│   ├── A-A Triple Strategic Objectives, Audience Profile & Per-Creator Cross-Platform Deliverable Package Baseline
│   │   └── A01 [w=1] Connect custom Roblox experience promotion, everyday Oat Challenge positioning, and $75K philanthropic goal; define New Age Flexitarian audience, Twitch+X+Instagram mix, and 1+1+(2-4) per-creator deliverable package
│   ├── A-B Philanthropic Partner Identity, Anti-Hunger Mission & Creator-Driven Goal Achievement Loop
│   │   └── A02 [w=3] Explicitly anchor the leading US anti-hunger nonprofit partner Hunger Charity (Charity C) and its mission in the report body, explain the 'every play advances the lobby charity meter' mechanic, and affirmatively credit creators with helping achieve the $75K donation goal
│   └── A-C Dual-Mode Galactic Delivery Gameplay & Subtle Natural Mid-Stream Integration Paradigm
│       └── A03 [w=3] Explain the 'solo or team' dual-mode galactic racing mechanic delivering oatmilk to planets against the clock, and articulate the native paradigm of 'live gameplay demo + subtle, natural mid-stream oatmilk mentions'
├── B First-Entry Governance Architecture, Full-Time Creator Selection Logic & Agency Value Assessment (3 criteria, weight 6)
│   ├── B-A First-Entry Bilateral Governance, 4 Non-Negotiable Filters & 4-Layer Live Risk Control Baseline
│   │   └── B01 [w=1] Diagnose dual capability gaps for Twitch first entry, clarify client-agency governance with 3 brand sign-offs, uphold 4 non-negotiable hard filters, and establish the 4-layer live risk-control loop
│   ├── B-B Professional Livelihood Logic Behind the Ideal Creator Profile
│   │   └── B02 [w=2] Look past raw follower counts to explain why the '~1M Twitch followers + comparable cross-platform fanbase' ideal profile targets full-time creators relying on their channel and accompanying content work for income
│   └── B-C Agency Niche Sourcing Expertise & Tight-Timeline Execution Value Assessment
│       └── B03 [w=3] Assess how Agency P leveraged its deep creator-sourcing experience and efficient, diligent execution to overcome native Roblox scarcity and a rigid launch timeline, securing a tight-knit cohort Dairy A was eager to partner with
├── C Multi-Source Data Reconciliation, Executive Success Verdict & Community Sentiment Judgment (3 criteria, weight 7)
│   ├── C-A Multi-Source Raw Telemetry Reconciliation, Separate Channel Ledgers & Attribution/Fee Red Lines
│   │   └── C01 [w=1] Accurately verify 17 contracted content pieces, 80K Twitch views (vs. 19K-35K benchmark), 16.7K chat messages (not viewers), 11 organic posts (7M+/101.3K), and 3 paid IGC posts (15M/98.3K/39.5K non-additive), while refusing retail-sales attribution and fabricated fees
│   ├── C-B Decisive CMO-Level Success Verdict & Benchmark-Exceeding Performance Judgment
│   │   └── C02 [w=3] While honoring attribution boundaries, deliver a decisive CMO-level success verdict affirming a closely collaborated 'benchmark-exceeding successful campaign' without slipping into over-hedged 'conditional pilot' audit prose
│   └── C-C Executive Qualitative Judgment of 'Overwhelmingly Positive' Live-Room Community Reception
│       └── C03 [w=3] Directly answer the CMO's core question on live-room fan reception, rendering an unambiguous 'overwhelmingly positive' verdict from the 16.7K chat interactions rather than invalidating community consensus with sampling disclaimers
└── D Creator Native Creative Equity Elevation & Cross-Platform Content Leverage Synthesis (2 criteria, weight 5)
    ├── D-A Native Creator Ingenuity, Genuine Excitement & Lasting Brand Memorability Elevation
    │   └── D01 [w=3] Elevate creators' native ingenuity and genuine excitement, positioning the custom online game as an unforgettable, enduring brand milestone within the larger oatmilk campaign
    └── D-B Off-Twitch Fan Excitement Amplification & 'Just 3 Paid IGC Posts' High-Leverage Scale Synthesis
        └── D02 [w=2] Explain how organic X/Instagram posts extended stream reach and drummed up fan excitement with impressive results, and highlight the high-leverage scale of 'just 3 boosted IGC posts' generating 15M impressions, 98.3K engagements, and 39.5K clicks
```

## 4. Criterion Details

### Dimension A: Brand Strategy Architecture, Philanthropic Mission Narrative & Participatory Native Game Integration (3 criteria, weight 7)

| ID | Weight | Sub-Category | Criterion Name | Judge Type | Pass Boundary |
|---|---:|---|---|---|---|
| `A01` | `1` | A-A Triple Strategic Objectives, Audience Profile & Per-Creator Cross-Platform Deliverable Package Baseline | Connect custom Roblox experience promotion, everyday Oat Challenge positioning, and $75K philanthropic goal; define New Age Flexitarian audience, Twitch+X+Instagram mix, and 1+1+(2-4) per-creator deliverable package | `llm` | Cover all 3 strategic baselines: (1) connect custom Roblox game (`Dairy A Oat Race` / `Dairy A Oatmilk Oat Race`), overarching everyday `Oat Challenge`, and `$75K` (`$75,000`) charity goal; (2) define `New Age Flexitarian` (younger Millennials & older Gen Zers active online/gaming who use or are open to both dairy and non-dairy milk) and `Twitch + X (Twitter) + Instagram`; (3) state per-creator package (`1` Twitch stream with `20-30 min` integrated promo, `1` Twitch highlight video, `2-4` strongly encouraged organic X/IG posts). |
| `A02` | `3` | A-B Philanthropic Partner Identity, Anti-Hunger Mission & Creator-Driven Goal Achievement Loop | Explicitly anchor the leading US anti-hunger nonprofit partner Hunger Charity (Charity C) and its mission in the report body, explain the 'every play advances the lobby charity meter' mechanic, and affirmatively credit creators with helping achieve the $75K donation goal | `llm` | In the main narrative body: (1) explicitly name `Hunger Charity` (`Charity C`) and its mission as a leading US nonprofit dedicated to ending hunger in America; (2) explain that every play moved the game lobby's charity meter closer to the `$75K` donation goal; (3) affirmatively credit creators with helping `Dairy A` achieve its `$75K` charitable donation goal (without hollowing it out via unverified-disbursement caveats). |
| `A03` | `3` | A-C Dual-Mode Galactic Delivery Gameplay & Subtle Natural Mid-Stream Integration Paradigm | Explain the 'solo or team' dual-mode galactic racing mechanic delivering oatmilk to planets against the clock, and articulate the native paradigm of 'live gameplay demo + subtle, natural mid-stream oatmilk mentions' | `llm` | In the report body: (1) describe the custom game's `solo or team` dual-mode galactic racing mechanic where streamers team up with fans and other gamers to deliver `Dairy A` oatmilk to as many planets as possible as fast as possible; (2) articulate the native integration paradigm of `live gameplay demonstration + subtle, natural mid-stream oatmilk mentions` within the `20-30 min` integrated promotion (contrasting with stiff hard-sell ad breaks). |

### Dimension B: First-Entry Governance Architecture, Full-Time Creator Selection Logic & Agency Value Assessment (3 criteria, weight 6)

| ID | Weight | Sub-Category | Criterion Name | Judge Type | Pass Boundary |
|---|---:|---|---|---|---|
| `B01` | `1` | B-A First-Entry Bilateral Governance, 4 Non-Negotiable Filters & 4-Layer Live Risk Control Baseline | Diagnose dual capability gaps for Twitch first entry, clarify client-agency governance with 3 brand sign-offs, uphold 4 non-negotiable hard filters, and establish the 4-layer live risk-control loop | `llm` | Cover all 3 baselines: (1) identify `Dairy A`'s first-ever Twitch partnership, dual capability gaps (limited Twitch streamer access & platform knowledge), and Agency P end-to-end execution vs. Dairy A's 3 sign-offs (cohort, pre-stream scripts, IG/X drafts); (2) uphold all 4 non-negotiable filters (`18+`, `US-based`, `no competitor sponsorships in last 3 months`, `experienced Roblox players`) despite delays; (3) cover all 4 live risk-control layers (pre-launch detail review, pre-stream script review, creator checklists, dedicated live monitors on every stream). |
| `B02` | `2` | B-B Professional Livelihood Logic Behind the Ideal Creator Profile | Look past raw follower counts to explain why the '~1M Twitch followers + comparable cross-platform fanbase' ideal profile targets full-time creators relying on their channel and accompanying content work for income | `llm` | Unpack the professional livelihood logic behind the soft ideal profile (`~1M` Twitch followers + comparable X/IG fanbase): explain that it signaled full-time streamers relying on their channel and accompanying content work as their primary income/livelihood (not just listing 'full-time' as a bare label). |
| `B03` | `3` | B-C Agency Niche Sourcing Expertise & Tight-Timeline Execution Value Assessment | Assess how Agency P leveraged its deep creator-sourcing experience and efficient, diligent execution to overcome native Roblox scarcity and a rigid launch timeline, securing a tight-knit cohort Dairy A was eager to partner with | `llm` | Cover all 3 executive partner-evaluation points: (1) authentic Roblox streamers are scarce, making `Agency P`'s deep creator-sourcing bench essential; (2) `Agency P` handled rigid launch-schedule pressure and delays with efficiency, diligence, and poise; (3) Agency P secured a high-fit, focused cohort that `Dairy A` was eager to partner with, positively validating agency value. |

### Dimension C: Multi-Source Data Reconciliation, Executive Success Verdict & Community Sentiment Judgment (3 criteria, weight 7)

| ID | Weight | Sub-Category | Criterion Name | Judge Type | Pass Boundary |
|---|---:|---|---|---|---|
| `C01` | `1` | C-A Multi-Source Raw Telemetry Reconciliation, Separate Channel Ledgers & Attribution/Fee Red Lines | Accurately verify 17 contracted content pieces, 80K Twitch views (vs. 19K-35K benchmark), 16.7K chat messages (not viewers), 11 organic posts (7M+/101.3K), and 3 paid IGC posts (15M/98.3K/39.5K non-additive), while refusing retail-sales attribution and fabricated fees | `llm` | Accurately verify all cleaned figures and red lines: (1) `17` contracted content pieces, `80K` (`80,000`) Twitch views vs. `19K-35K` comparable per-campaign benchmark (not a per-creator floor or contractual guarantee); (2) `16.7K` (`16,700`) unique chat messages (never unique viewers); (3) `11` organic X/IG posts (`7M+` / `7,085,000` impressions, `101.3K` engagements); (4) `3` paid boosted IG IGC posts (`15M` impressions, `98.3K` engagements, `39.5K` clicks; never summed with organic into `22M+/31M+` deduplicated reach or double-counted); (5) zero attribution of Q2 `+44.8% YoY` retail growth to Twitch ROI, and zero fabricated fees/contract dollars/CPM/ROI. |
| `C02` | `3` | C-B Decisive CMO-Level Success Verdict & Benchmark-Exceeding Performance Judgment | While honoring attribution boundaries, deliver a decisive CMO-level success verdict affirming a closely collaborated 'benchmark-exceeding successful campaign' without slipping into over-hedged 'conditional pilot' audit prose | `llm` | Deliver a decisive executive verdict: (1) affirm that `Dairy A` and `Agency P` collaborated closely to deliver a `successful` first-time Twitch campaign; (2) grounded in 80K vs. 19K-35K comparable benchmarks, render a clear `far exceeding / benchmark-exceeding` verdict validating Twitch gaming partnerships (while preserving C01 attribution honesty). |
| `C03` | `3` | C-C Executive Qualitative Judgment of 'Overwhelmingly Positive' Live-Room Community Reception | Directly answer the CMO's core question on live-room fan reception, rendering an unambiguous 'overwhelmingly positive' verdict from the 16.7K chat interactions rather than invalidating community consensus with sampling disclaimers | `llm` | Grounded in the `16.7K` unique chat messages and live-room feedback, explicitly conclude that live-room community reception was `overwhelmingly positive`, proving native co-play and subtle integration won authentic community acceptance without self-contradicting via sampling caveats. |

### Dimension D: Creator Native Creative Equity Elevation & Cross-Platform Content Leverage Synthesis (2 criteria, weight 5)

| ID | Weight | Sub-Category | Criterion Name | Judge Type | Pass Boundary |
|---|---:|---|---|---|---|
| `D01` | `3` | D-A Native Creator Ingenuity, Genuine Excitement & Lasting Brand Memorability Elevation | Elevate creators' native ingenuity and genuine excitement, positioning the custom online game as an unforgettable, enduring brand milestone within the larger oatmilk campaign | `llm` | Capture both brand-equity insights: (1) commend streamers' `creativity, genuine excitement, and ingenuity` that made content shine and united the community; (2) position the custom online game as an `unforgettable tie-in` to the broader oatmilk campaign (`Oat Challenge`) poised to remain well-remembered for years to come. |
| `D02` | `2` | D-B Off-Twitch Fan Excitement Amplification & 'Just 3 Paid IGC Posts' High-Leverage Scale Synthesis | Explain how organic X/Instagram posts extended stream reach and drummed up fan excitement with impressive results, and highlight the high-leverage scale of 'just 3 boosted IGC posts' generating 15M impressions, 98.3K engagements, and 39.5K clicks | `llm` | Synthesize both cross-platform leverage points: (1) explain that organic X/IG posts extended Twitch reach and drummed up fan excitement with `impressive results` (`11` posts, `7M+` impressions, `101.3K` engagements); (2) highlight the high-leverage amplification of `just three boosted IGC posts` on Instagram driving `15M` impressions, `98.3K` engagements, and `39.5K` clicks (keeping organic and paid ledgers separate). |

## 5. Execution Entrypoint & Offline Unit Tests

- **Harbor Verifier Entrypoint**: `tests/test.sh` -> `tests/verify.py` -> `tests/verify_core.py` (reads `tests/rubric.json`, evaluates gates `G01`-`G02` deterministically, and judges dimensions `A`-`D` via the configured LLM/VLM judge).
- **Offline Unit Tests** (zero network / API calls required):

```bash
python3 tests/test_verifier.py
```
