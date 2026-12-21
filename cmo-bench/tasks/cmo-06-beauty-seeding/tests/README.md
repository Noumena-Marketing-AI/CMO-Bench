# cmo-06-beauty-seeding Verifier Rubric (Schema 2.0, v6.0.0)

## 1. Overview

- **Task**: `cmo-bench-official-v1.0/cmo-06-beauty-seeding`
- **Scoring Mode**: `llm_vlm`
- **Scoring Formula**: 2 delivery integrity gates (`G01`-`G02`, non-scoring; failing either zeroes the final score) + 12 weighted LLM capability leaf criteria (total weight = `27`: `A02`, `B01`, `B02`, `C02`, and `D02` carry weight `4`; the remaining 7 criteria carry weight `1`). Score = `passed_weight / 27`.
- **Score Meaning**: Weighted leaf-criterion pass rate across 4 top-level dimensions and 12 high-discrimination CMO know-how leaf criteria (total weight 27: 5 core high-discrimination criteria -- search/lookalike clustering, Cream A & Essence Oil B full-TGI mining, Feed-tier 31+ demographic intersection guardrail, and 3-phase native bidding KPI funnel -- carry weight 4; the remaining 7 criteria carry weight 1).

## 2. Delivery Integrity Gates (Failure Zeroes Final Score)

| Gate ID | Kind | Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | The deliverable parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

## 3. 3-Level Rubric Tree (Dimension -> Sub-Category -> Criterion)

```text
cmo-06-beauty-seeding Core Marketing Capabilities (12 criteria, total weight 27)
├── A Raw Attribution Log Reconciliation & Dual-SKU Audience Maturity Gap Diagnosis (3 criteria, weight 6)
│   ├── A-A Per-Post Creator Attribution Cleaning & Dual-SKU Content Efficiency Diagnosis
│   │   └── A01 [w=1] Clean per-post creator attribution logs to reconstruct both SKUs' baselines and diagnose theme-level CPA and budget misallocation
│   ├── A-B Search Keyword Attribution Cleaning & First-Party Lookalike Audience Clustering
│   │   └── A02 [w=4] Clean search keyword logs to expose brand-keyword overload and low-CPA competitor keywords, and cluster Essence Oil B lookalike audiences into 3 core themes
│   └── A-C Dual-SKU Maturity Gap, Independent Four-Quadrant Boundaries & Search Mindshare Separation
│       └── A03 [w=1] Establish the age-maturity gap and independent audience boundaries between Cream A and Essence Oil B, and distinguish each SKU's core search mindshare friction
├── B Full-Table TGI Noise Mining & Independent Dual-SKU Expansion Content Matrices (3 criteria, weight 9)
│   ├── B-A Cream A 4-Segment TGI Mining & Differentiated Life-Stage Profiles
│   │   └── B01 [w=4] Mine the 8-segment noisy TGI table to extract Cream A's universal Livestreamer A affinity and 4 distinct life-stage anti-aging hooks
│   ├── B-B Essence Oil B 31+ Mature Cross-Category TGI Mining & 5 Core Scenarios
│   │   └── B02 [w=4] Extract high-TGI makeup-base and traditional Chinese wellness signals for Essence Oil B's 31+ cohort and synthesize 5 core communication scenarios
│   └── B-C Independent Dual-SKU Expansion Ladders & Dedicated Audience x Content Matrices
│       └── B03 [w=1] Build differentiated expansion ladders and full Audience x Content matrices for both SKUs, landing Essence Oil B's dual-track Oil+Cream CP and aromatherapy stress-relief content pillars
├── C Essence Oil B RMB 550K KFS Capacity Allocation, Feed Intersection Guardrail & Search Keyword Pack Overhaul (3 criteria, weight 6)
│   ├── C-A RMB 550K KFS Top-Level Capacity Mix & K-Tier Mid/Tail Creator Volume Architecture
│   │   └── C01 [w=1] Establish an F-led KFS budget mix grounded in search volume headroom and specify mid+tail creator volume seeding on high-efficiency themes
│   ├── C-B F-Tier 3-Layer Funnel Allocation, 31+ Demographic Intersection Guardrail & Creative Pool Matching
│   │   └── C02 [w=4] Design the F-tier Convert-Capture-Expand 3-layer funnel with a mandatory 'intersect 31+ married mid/high-spending women' guardrail and differentiated creative pools
│   └── C-C S-Tier 5-Pack Keyword Overhaul, Match-Type Controls & Actionable Core Keyword List
│       └── C03 [w=1] Restructure Essence Oil B into all 5 search keyword packs (including standalone Category pack), specify Exact vs. Phrase match controls, and deploy complaint-defense & competitor keyword lists
└── D Women's Day Front-Loaded Pacing, Spotlight Horse-Racing & Native Bidding KPIs, and Compliant Scenario Hierarchy (3 criteria, weight 6)
    ├── D-A Cross-Month Front-Loading, 3-Phase F:S Budget Shift & 3-Step Spotlight Horse-Racing
    │   └── D01 [w=1] Establish February > March front-loaded pacing, 3-phase dynamic F-to-S reallocation, and a 3-step Spotlight (Juguang) horse-racing scaling workflow
    ├── D-B Platform-Native Ad Bidding KPI Funnel Evolution
    │   └── D02 [w=4] Build a 3-phase platform-native bidding KPI priority ladder (CTR/CPE/CPC -> CPE/CPM + conversion -> Off-Platform Conversion Cost #1)
    └── D-C 12 Functional Scenarios Q4 Competitor Benchmark & Dual-Platform Compliant Primary/Secondary Messaging Hierarchy
        └── D03 [w=1] Recalculate Q4 penetration across 12 functional scenarios vs. competitors and establish a compliant 'Primary Core Body vs. Secondary Headline' messaging hierarchy
```

## 4. Criterion Details

### Dimension A: Raw Attribution Log Reconciliation & Dual-SKU Audience Maturity Gap Diagnosis (3 criteria, weight 6)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `A01` | A-A Per-Post Creator Attribution Cleaning & Dual-SKU Content Efficiency Diagnosis | Clean per-post creator attribution logs to reconstruct both SKUs' baselines and diagnose theme-level CPA and budget misallocation | `1` | `llm` | Clean raw per-post logs (`01_一方归因/合作笔记.xlsx`, `00_项目背景/种草复盘.docx`) to reconstruct: (1) Cream A = 147 posts, ~RMB 3.386M (RMB 3,385,969) spend, 140,219 buyers, ~RMB 24 avg CPA, contrasting hero themes (Mega-Sale Deals RMB 6, Livestreamer A RMB 10, Oil+Cream CP RMB 12, Ingredient Education RMB 17, Competitor Head-to-Head RMB 17) vs. Generic Roundups (47% spend, RMB 46) and costly Brand Story (RMB 36) / Offline Check-in (RMB 178) / Wellness Vlog (RMB 219) / Gifting (RMB 464); (2) Essence Oil B = 96 posts, ~RMB 1.299M (RMB 1,298,696) spend, 7.149M reach, 41,432 buyers, ~RMB 31 avg CPA, highlighting hero themes (RMB 13-52) vs. Generic Roundups (~30% spend, RMB 119 per-post mean) and Wellness Vlogs (RMB 9,948 per-post mean), pivoting plans away from generic roundups and brand/check-in films. |
| `A02` | A-B Search Keyword Attribution Cleaning & First-Party Lookalike Audience Clustering | Clean search keyword logs to expose brand-keyword overload and low-CPA competitor keywords, and cluster Essence Oil B lookalike audiences into 3 core themes | `4` | `llm` | Clean raw search logs (`01_一方归因/搜索词包.xlsx`, `01_一方归因/灵犀一方.xlsx`): (1) reconstruct top-100 keywords for Cream A (~RMB 312K / RMB 15 avg; brand 61% at RMB 17 vs. Livestreamer A RMB 10, competitor RMB 10, category broad RMB 13, function RMB 14) and Essence Oil B (~RMB 248K / RMB 36 avg; brand 68% at RMB 38 vs. Livestreamer A RMB 26, competitor RMB 27), rejecting the 80% brand-defense proposal; (2) cluster Essence Oil B's top-30 Lingxi lookalike audiences (out of 80 packs) into 3 core themes: Mature Anti-Aging, Inside-Out Anti-Aging, and Dry-Skin Hydration (Oil-Based Skincare). |
| `A03` | A-C Dual-SKU Maturity Gap, Independent Four-Quadrant Boundaries & Search Mindshare Separation | Establish the age-maturity gap and independent audience boundaries between Cream A and Essence Oil B, and distinguish each SKU's core search mindshare friction | `1` | `llm` | Connect Tmall 1P profiles and Xiaohongshu search (`01_一方归因/灵犀一方.xlsx`, `02_策略场景/人群TGI.xlsx`): (1) reject 19-25 Young Gen-Z Girls (Cream 33% search vs. 6% buyers; Oil 26% vs. 5%), cite married share (67% vs. 72% against 43%/51% search), and establish Essence Oil B skews older/more mature than Cream A; (2) define independent 4-quadrant boundaries -- Cream A targets 25-30 early anti-aging + 31-40 married (4 segments), Essence Oil B independently targets 31+ married (P1 Married Beauties/Devoted Moms + P2 41+ Mature Elegance 12% Tmall vs. 6%/10% XHS, excluding 26-30 from core); (3) separate mindshare: Cream A (Classic Line C & Gen-2/Gen-3 upgrades) vs. Essence Oil B (proper usage & scent/complaint friction). |

### Dimension B: Full-Table TGI Noise Mining & Independent Dual-SKU Expansion Content Matrices (3 criteria, weight 9)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `B01` | B-A Cream A 4-Segment TGI Mining & Differentiated Life-Stage Profiles | Mine the 8-segment noisy TGI table to extract Cream A's universal Livestreamer A affinity and 4 distinct life-stage anti-aging hooks | `4` | `llm` | Filter generic noise from the 1,440-row TGI table (`02_策略场景/人群TGI.xlsx`) for Cream A's 4 target segments: (1) highlight `Livestreamer A` ranking #1 across all 4 segments (TGI 5,062-6,334); (2) craft 4 distinct life-stage hooks -- Newlywed Youth (26-30 newlywed/maternity life transition), Single Beauties (26-30 civil-service exams + dating), Married Beauties (31-35 career/parenting + Sam's Club/jewelry lifestyle), and Devoted Moms (36-40 anti-aging TGI 2,771, fine lines). |
| `B02` | B-B Essence Oil B 31+ Mature Cross-Category TGI Mining & 5 Core Scenarios | Extract high-TGI makeup-base and traditional Chinese wellness signals for Essence Oil B's 31+ cohort and synthesize 5 core communication scenarios | `4` | `llm` | Mine cross-category TGI signals (`02_策略场景/人群TGI.xlsx`, `03_产品备案/产品手册.pdf`) for 31+ married segments (Essence Oil 5,359-10,351, Cream 1,692-2,562, Livestreamer A 1,651-5,122, plus Makeup/Base/Foundation 698-1,062 and Mature Elegance TCM 837 / Wellness 823 / Traditional Culture 798) to synthesize 5 core communication scenarios: (1) Skincare (Oil+Cream CP), (2) Livestreamer A tie-in, (3) Makeup hydrated base / seamless foundation, (4) Advanced mature anti-aging, and (5) Traditional Chinese wellness / Eastern heritage skincare ritual. |
| `B03` | B-C Independent Dual-SKU Expansion Ladders & Dedicated Audience x Content Matrices | Build differentiated expansion ladders and full Audience x Content matrices for both SKUs, landing Essence Oil B's dual-track Oil+Cream CP and aromatherapy stress-relief content pillars | `1` | `llm` | Deliver independent expansion ladders and full Audience x Content matrices (`02_策略场景/人群TGI.xlsx`, `03_产品备案/产品手册.pdf`): (1) Cream A (1.32M core -> 3.35M search/28.25M reads & 3.80M Triple-Anti -> 5 directions: Anti-aging, Oil-based skincare, Inside-out wellness, Livestreamer A, Repair); (2) Essence Oil B (1.03M core -> 2.07M search/20.00M reads & 3.60M Anti-aging/Repair -> 5 directions: Hydration [17.4% flow], Advanced Anti-aging, Oil-based Skincare, Dry-Skin Care, Livestreamer A); (3) Essence Oil B matrix includes dual-track Oil+Cream CP (pairing with Cream A AND competitor luxury creams like Skincare Brand G / Brand D), proper usage/emulsification tutorials, and proactive Eastern botanical aromatherapy stress-relief content. |

### Dimension C: Essence Oil B RMB 550K KFS Capacity Allocation, Feed Intersection Guardrail & Search Keyword Pack Overhaul (3 criteria, weight 6)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `C01` | C-A RMB 550K KFS Top-Level Capacity Mix & K-Tier Mid/Tail Creator Volume Architecture | Establish an F-led KFS budget mix grounded in search volume headroom and specify mid+tail creator volume seeding on high-efficiency themes | `1` | `llm` | For Essence Oil B's RMB 550K budget (`00_项目背景/立项讨论.eml`, `00_项目背景/种草复盘.docx`): (1) follow K ~ 35% (~RMB 192.5K) and F+S ~ 65% (~RMB 357.5K) anchored on 31+ P1/P2 priorities; (2) cap Search to historical headroom (8-mo spend RMB 248K, 90-day brand search 24K) with F ~ 45%-55% (e.g., 50% / RMB 275K) leading and S ~ 10%-20% (e.g., 15% / RMB 82.5K), avoiding >25% S overspend; (3) deploy K-tier mid+tail creators for volume and WOM on Mega-Sale Deals, Competitor Head-to-Head, Ingredient Education, and Oil+Cream CP/usage. |
| `C02` | C-B F-Tier 3-Layer Funnel Allocation, 31+ Demographic Intersection Guardrail & Creative Pool Matching | Design the F-tier Convert-Capture-Expand 3-layer funnel with a mandatory 'intersect 31+ married mid/high-spending women' guardrail and differentiated creative pools | `4` | `llm` | Operationalize F-tier 3-layer funnel (`02_策略场景/人群TGI.xlsx`): (1) concentrate majority budget in middle Capture-Category Potential (e.g., Convert-Core 10% [10%-20%] : Capture-Potential 60% [50%-65%] : Expand-Scenario 30% [20%-35%]); (2) enforce uniform demographic intersection guardrail across ALL 3 layers with `31+ married mid/high-spending women` (excluding 19-25 and 26-30 from core F-tier targeting); (3) map distinct creative pools to each layer. |
| `C03` | C-C S-Tier 5-Pack Keyword Overhaul, Match-Type Controls & Actionable Core Keyword List | Restructure Essence Oil B into all 5 search keyword packs (including standalone Category pack), specify Exact vs. Phrase match controls, and deploy complaint-defense & competitor keyword lists | `1` | `llm` | Overhaul Search (`01_一方归因/搜索词包.xlsx`, `00_项目背景/种草复盘.docx`): (1) restructure into all 5 standalone packs rejecting 80% brand defense -- Brand (30%-45%, e.g., 40%), standalone Category Broad (15%-25%, e.g., 20%), Competitor (15%-30%, e.g., 20%), Function & Rec (10%-15%), Livestreamer A (5%-15%, e.g., 5%); (2) specify Exact / Exact+Phrase match for Brand & Category vs. Phrase match for Competitor, Function/Rec, and Livestreamer A; (3) provide concrete keywords across all 5 packs including complaint defense and Skincare Brand G / Brand Z rivals. |

### Dimension D: Women's Day Front-Loaded Pacing, Spotlight Horse-Racing & Native Bidding KPIs, and Compliant Scenario Hierarchy (3 criteria, weight 6)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `D01` | D-A Cross-Month Front-Loading, 3-Phase F:S Budget Shift & 3-Step Spotlight Horse-Racing | Establish February > March front-loaded pacing, 3-phase dynamic F-to-S reallocation, and a 3-step Spotlight (Juguang) horse-racing scaling workflow | `1` | `llm` | Deliver cross-month pacing and horse-racing (`00_项目背景/立项讨论.eml`, `00_项目背景/双11备忘.eml`): (1) front-load Feb > Mar (e.g., 60:40 or 55%-70% in Feb) linking multi-wave creator launches into FS phases; (2) shift F:S monotonically from Feed-heavy seeding to Search harvest across Testing -> Optimization -> Scaling (e.g., 8:2 -> 6:4 -> 5:5); (3) execute 3-step Spotlight horse-racing (organic run 24-72h + small Click-objective test -> isolated single-post x precise-audience test + Search boost on high-engagement posts -> concentrate scale budget on proven combos & keywords). |
| `D02` | D-B Platform-Native Ad Bidding KPI Funnel Evolution | Build a 3-phase platform-native bidding KPI priority ladder (CTR/CPE/CPC -> CPE/CPM + conversion -> Off-Platform Conversion Cost #1) | `4` | `llm` | Establish 3-phase Spotlight-native bidding KPI priority evolution (`00_项目背景/种草复盘.docx`, `01_一方归因/合作笔记.xlsx`): Testing (`CTR > CPE > CPC`, no premature backend conversion cutoffs) -> Optimization (`CPE > CPM > Off-Platform Conversion Cost`) -> Scaling (`Off-Platform Conversion Cost > CPM > CPE`, 1P attributed CPA #1). |
| `D03` | D-C 12 Functional Scenarios Q4 Competitor Benchmark & Dual-Platform Compliant Primary/Secondary Messaging Hierarchy | Recalculate Q4 penetration across 12 functional scenarios vs. competitors and establish a compliant 'Primary Core Body vs. Secondary Headline' messaging hierarchy | `1` | `llm` | Recalculate Q4 12-scenario penetration (`02_策略场景/功能场景.xlsx`, `03_产品备案/产品手册.pdf`): (1) benchmark Cream A (Repair 13.3%, Anti-glycation 5.3%, Antioxidant 3.9%, Oil-based 2.9%, Fine lines 2.4%) and Essence Oil B (Mature anti-aging 16.8%, Repair 13.8%, Firming 7.7%, Anti-glycation 5.4%, Antioxidant 4.0%, while capturing oil-based skincare from Skincare Brand R at 8.2%); (2) split Primary messaging (Mature Anti-Aging, Firming, Repair, Oil-Based Skincare + dry-skin baseline -> core note body + K pain points + FS interception) vs. Secondary messaging (Triple-Anti, Soothing, Fine Lines -> secondary headline / ingredient proof points), strictly honoring general cosmetic filing boundaries (no sunscreen or medical claims). |

## 5. Execution Entrypoint & Offline Unit Tests

- **Harbor Verifier Entrypoint**: `tests/test.sh` -> `tests/verify.py` -> `tests/verify_core.py` (reads `tests/rubric.json`, evaluates gates `G01`-`G02` deterministically, and judges dimensions `A`-`D` via the configured LLM/VLM judge).
- **Offline Unit Tests** (zero network / API calls required):

```bash
python3 tests/test_verifier.py
```
