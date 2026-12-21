# cmo-05-skincare-local Verifier Rubric (Schema 2.0, v6.0.0)

## 1. Overview

- **Task**: `cmo-bench-official-v1.0/cmo-05-skincare-local`
- **Scoring Mode**: `llm_vlm`
- **Scoring Formula**: 2 delivery integrity gates (`G01`-`G02`, non-scoring; failing either zeroes the final score) + 12 equally weighted LLM capability leaf criteria across 4 top-level dimensions (total weight = `12`). Score = `passed / 12`.
- **Score Meaning**: Pass rate across 12 equally weighted, high-discrimination leaf criteria spanning 4 top-level dimensions (`passed / 12`), evaluating multi-source raw data cleaning and industry/audience penetration diagnosis, brand differentiation with dual-source dual-track O2O funnels and awareness-tiered assortment locking, Douyin beauty store-visit viral content methodology and high-converting scripts across three audience tiers, plus multi-touchpoint in-app lead capture, dual-perspective comment playbooks, and 1-month pilot horse-racing media execution.

## 2. Delivery Integrity Gates (Failure Zeroes Final Score)

| Gate ID | Kind | Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | At least one non-empty deliverable in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | The deliverable parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

## 3. 3-Level Rubric Tree (Dimension -> Sub-Category -> Criterion)

```text
cmo-05-skincare-local Core Marketing Capabilities (12 criteria, total weight 12)
├── A Raw Industry Macro & Lower-Tier Skincare Audience Data Penetration Diagnosis (3 criteria, weight 3)
│   ├── A-A Dual Growth Engines: Short-Video Word-of-Mouth Conversion & Core-User Check-In Amplification
│   │   └── A01 [w=1] Uncover short-video visual demonstration plus authentic reviews as order drivers, alongside core-user in-store check-ins for buzz expansion and new-customer acquisition
│   ├── A-B Creator Supply Growth, Tier-3 Mid/Long-Tail Peak & Beauty Gender/Category Misalignment
│   │   └── A02 [w=1] Clean and synthesize +102% YoY 10K+ creator growth, Tier-3 mid/long-tail creator concentration, Facial & Body Care #1 incremental headroom, and stripping male hair subcategories to lock onto Tier-3-and-below 30+ women
│   └── A-C Skin-Testing Precision Skincare Trend, 3 Lower-Tier Core Needs & 3-Dimensional Female Personas
│       └── A03 [w=1] Connect offline skin-testing conversion dynamics, three priority lower-tier skincare needs, and 3-dimensional differentiation across Trend-Chasing Young Women, Small-Town Trendsetter Sisters, and Super Moms
├── B Brand Differentiation Moats, Dual-Source Dual-Track O2O Funnel & Awareness-Tiered Assortment Strategy (3 criteria, weight 3)
│   ├── B-A Tailored Jiangnan Hydrated Radiance Positioning & 4-Dimensional Core Moats
│   │   └── B01 [w=1] Anchor on Tailored Jiangnan Hydrated Radiance and precision skincare, distilling 4 moats: gentle botanicals, hydration specialization, Chinese skin database customization, and one-stop in-store experience ice-breaking
│   ├── B-B 3-Stage Communication Architecture & Dual-Source Production x 3D Amplification x Dual-Track O2O Loop
│   │   └── B02 [w=1] Build the 3-stage store-visit seeding -> feed outreach -> store traffic loop, connecting creator + official/store sub-account production, POI/group-buy/paid-boost 3D amplification, and group-buy redemption + lead-form CS dual-track landing
│   └── B-C 3-Tier Awareness Strategy (Retain/Convert/Expand), Store-Visit Message House Assortment Lock & Creator Division
│       └── B03 [w=1] Segment Broad, High-Potential Pain-Point, and Hesitant Experienced audiences by awareness depth; build a store-visit Message House locking 3 single-visit trial tiers and 5 creator verticals while excluding multi-session cards from cold-start
├── C Douyin Beauty Store-Visit Viral Content Methodology & High-Converting 3-Tier Scripts (3 criteria, weight 3)
│   ├── C-A 3 Ironclad Beauty Store-Visit Creative Rules & Multi-Hook Conversion Formula
│   │   └── C01 [w=1] Clean store-visit creative logs to establish 3 ironclad rules (filter-free authenticity, macro pain-point visual shock, identity-tag precision persuasion) plus single-video multi-hook synergy
│   ├── C-B Broad-Tier (Retain) Skin-Test Cognitive Reversal & Pain-Point-Tier (Convert) Persona Consultation Scripts
│   │   └── C02 [w=1] Deliver Broad-tier 'confident skin test uncovering hidden dehydration/skin-age gap' macro reversal script and Pain-Point-tier 'dry-skin/postpartum persona + real consultation + advisor advice + immediate post-treatment improvement' script
│   └── C-C Hesitant Experienced-Tier (Expand) Luxury-Feel vs. Accessible-Price Test & Immersive Contrast Script
│       └── C03 [w=1] Deliver Hesitant Experienced-tier S3 Deep Treatment script featuring 'rivals luxury salon feel at an accessible price -- testing in person whether it is worth it' value-contrast review plus immersive technique close-ups and before/after hydration contrast
└── D Multi-Touchpoint In-App Lead Capture Matrix, Dual-Perspective Comment Playbooks & Pilot Horse-Racing Cadence (3 criteria, weight 3)
    ├── D-A 4-Step Paid Local Feed Perk-Form Loop & 3-Surface x 4-Touchpoint In-App Content Lead Matrix
    │   └── D01 [w=1] Connect local feed 'reach -> exclusive perk form -> 1-on-1 beauty CS -> in-store skin test' 4-step loop plus Recommended/Search/Local Discovery 3-surface x 4-touchpoint in-app lead capture
    ├── D-B Official + KOL Dual-Perspective Pinned Comments & Compliant 3-Scenario Reply Templates
    │   └── D02 [w=1] Draft ready-to-use Official and KOL dual-perspective pinned comment copy plus compliant reply templates covering the 3 top cleaned inquiry categories (Services, Stores, Results)
    └── D-C May 10-June 10 3-Phase Horse-Racing Schedule, Multi-Vertical x Multi-Angle Matrix & 1-2 Day Post-Publish Selective Targeted Boosting
        └── D03 [w=1] Reject day-1 mid/top-tier blitz and immediate blanket boosting; implement Test-Adjust-Scale 3-phase pacing, tail/mid-tier/KOC handoff, 5-vertical x multi-angle test matrix, and 1-2 day post-publish selective targeted boosting for official + KOL posts
```

## 4. Criterion Details

### Dimension A: Raw Industry Macro & Lower-Tier Skincare Audience Data Penetration Diagnosis (3 criteria, weight 3)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `A01` | A-A Dual Growth Engines: Short-Video Word-of-Mouth Conversion & Core-User Check-In Amplification | Uncover short-video visual demonstration plus authentic reviews as order drivers, alongside core-user in-store check-ins for buzz expansion and new-customer acquisition | `1` | `llm` | Grounded in the 2023 Douyin Life Services General Industry Insights Whitepaper (`02_市场客群/行业调研.xlsx`), clearly connect two platform growth mechanisms: (1) intuitive multi-dimensional short-video presentation + authentic user reviews drive local-services orders (citing cleaned metrics such as 57.8%/62.7% intuitive short-video showcase and 61.1%/59.7% encountering well-reviewed merchants, without uncleaned low-price noise); (2) core-user in-store check-ins and sharing are rising steadily (2022.01-2023.01 upward trend, surpassing 20M+ monthly check-ins) to amplify buzz and acquire new customers. |
| `A02` | A-B Creator Supply Growth, Tier-3 Mid/Long-Tail Peak & Beauty Gender/Category Misalignment | Clean and synthesize +102% YoY 10K+ creator growth, Tier-3 mid/long-tail creator concentration, Facial & Body Care #1 incremental headroom, and stripping male hair subcategories to lock onto Tier-3-and-below 30+ women | `1` | `llm` | Complete all three cleaned cross-table findings (`02_市场客群/行业调研.xlsx`): (1) 10K+ Local Life creators grew +102% YoY, with Tier-3 cities concentrating the peak of mid-tier (500K-1M) and long-tail (<500K / 10K-500K) creators (not Tier-1); (2) Leisure & Shopping, Life Events, and Beauty & Personal Care grow steadily, with Facial & Body Care leading Beauty YoY order growth; (3) lock onto Tier-3-and-below 30+ women and strip out male Beauty interest concentrated in hair transplant, scalp/hair care, and hairstyling. |
| `A03` | A-C Skin-Testing Precision Skincare Trend, 3 Lower-Tier Core Needs & 3-Dimensional Female Personas | Connect offline skin-testing conversion dynamics, three priority lower-tier skincare needs, and 3-dimensional differentiation across Trend-Chasing Young Women, Small-Town Trendsetter Sisters, and Super Moms | `1` | `llm` | Integrate all three lower-tier insights (`02_市场客群/下沉调研.xlsx`): (1) offline skin-testing leverage from the 2021 Watsons Whitepaper / panel data (1.1M+ / +66% growth or post-test 57% follow efficacy products, 46% return to re-test, 29% buy on the spot); (2) Alimama 2021 Meiyi Whitepaper 3 core needs (foundational daily care, rising sensitive/anti-aging demand, natural botanical preference); (3) 3-dimensional differentiation of Trend-Chasing Young Women, Small-Town Trendsetter Sisters, and Super Moms across skincare needs, purchase decision drivers, and short-video content preferences. |

### Dimension B: Brand Differentiation Moats, Dual-Source Dual-Track O2O Funnel & Awareness-Tiered Assortment Strategy (3 criteria, weight 3)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `B01` | B-A Tailored Jiangnan Hydrated Radiance Positioning & 4-Dimensional Core Moats | Anchor on Tailored Jiangnan Hydrated Radiance and precision skincare, distilling 4 moats: gentle botanicals, hydration specialization, Chinese skin database customization, and one-stop in-store experience ice-breaking | `1` | `llm` | Anchor on Tailored Jiangnan Hydrated Radiance / precision skincare for Chinese skin (`01_品牌门店/门店手册.pdf`) and distill 4 moats: (1) globally sourced gentle botanical ingredients safe for sensitive skin; (2) deep specialization in hydration solving dryness, cakey makeup, and dullness; (3) Chinese skin database customizing regimens by skin age and type; (4) one-stop in-store experience (products + skin testing + advisor consultation + customized treatment) paired with trial group-buy/event perks. |
| `B02` | B-B 3-Stage Communication Architecture & Dual-Source Production x 3D Amplification x Dual-Track O2O Loop | Build the 3-stage store-visit seeding -> feed outreach -> store traffic loop, connecting creator + official/store sub-account production, POI/group-buy/paid-boost 3D amplification, and group-buy redemption + lead-form CS dual-track landing | `1` | `llm` | Deliver a closed-loop O2O architecture (`03_门店流水/来客核销.xlsx`, `04_平台合规`): (1) 3-stage macro strategy (KOL store-visit seeding -> offline event vouchers + local feed reach -> lead/perk redemption to offline skin test & consultation); (2) dual-source production (external creators + official & store sub-accounts/staff accounts); (3) 3D amplification (POI package links, Local Life group-buy, paid feed boosting); (4) dual-track O2O landing (direct online trial purchase -> store redemption AND online lead form -> proactive CS booking -> store conversion), separating online metrics from actual offline redemptions. |
| `B03` | B-C 3-Tier Awareness Strategy (Retain/Convert/Expand), Store-Visit Message House Assortment Lock & Creator Division | Segment Broad, High-Potential Pain-Point, and Hesitant Experienced audiences by awareness depth; build a store-visit Message House locking 3 single-visit trial tiers and 5 creator verticals while excluding multi-session cards from cold-start | `1` | `llm` | Deliver (1) 3-tier awareness-depth content strategy (Retain: Broad casual scrollers; Convert: High-Potential Pain-Point; Expand: Hesitant Experienced); (2) Store-visit Message House strictly locking public cold-start hero offers to single-visit S1/S2/S3 (excluding multi-session card S4) and mapping 5 creator verticals: Broad -> S1 (Skin Testing + Basic Hydration) with Local Life/Store Discovery creators; High-Potential -> S2 (Skin Testing + Consultation + Customized Care) and Hesitant Experienced -> S3 (Skin Testing + Deep Treatment/Repair) with Beauty, Estheticians, Mom & Baby, and Refined Lifestyle creators. |

### Dimension C: Douyin Beauty Store-Visit Viral Content Methodology & High-Converting 3-Tier Scripts (3 criteria, weight 3)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `C01` | C-A 3 Ironclad Beauty Store-Visit Creative Rules & Multi-Hook Conversion Formula | Clean store-visit creative logs to establish 3 ironclad rules (filter-free authenticity, macro pain-point visual shock, identity-tag precision persuasion) plus single-video multi-hook synergy | `1` | `llm` | Reject heavily retouched beauty-filter brand films (`03_门店流水/探店流水.xlsx`) and establish: (1) Authenticity (no beauty filters, expose real dryness/cakey makeup, highlight real testing & service details); (2) Visual Impact (front-load pain/suspense, macro skin close-ups, scroll-stopping keyframes); (3) Precision (opening audience identity tags, pain-point product/regimen explanation, compliant post-treatment improvement persuasion); (4) Single-video multi-hook synergy linking product, store service, and trial perks. |
| `C02` | C-B Broad-Tier (Retain) Skin-Test Cognitive Reversal & Pain-Point-Tier (Convert) Persona Consultation Scripts | Deliver Broad-tier 'confident skin test uncovering hidden dehydration/skin-age gap' macro reversal script and Pain-Point-tier 'dry-skin/postpartum persona + real consultation + advisor advice + immediate post-treatment improvement' script | `1` | `llm` | Deliver actionable high-tension scripts (`04_平台合规`): (1) Broad/S1: confident skin-test cognitive reversal (uncovering hidden dehydration/skin-age gap or root dehydration behind cakey makeup) + macro dehydration/cakey close-ups + before/after test & hydration reversal; (2) Pain-Point/S2: desert-dry/postpartum/seasonal-redness persona hook + real skin-test & consultation recording + targeted advisor recommendations + immediate post-treatment hydration improvement contrast (with optional trial perk). |
| `C03` | C-C Hesitant Experienced-Tier (Expand) Luxury-Feel vs. Accessible-Price Test & Immersive Contrast Script | Deliver Hesitant Experienced-tier S3 Deep Treatment script featuring 'rivals luxury salon feel at an accessible price -- testing in person whether it is worth it' value-contrast review plus immersive technique close-ups and before/after hydration contrast | `1` | `llm` | For Hesitant Experienced / S3 Deep Repair (`01_品牌门店`, `04_平台合规`): (1) value-contrast verification angle ('choose right, not expensive / Chinese-skin customized one-stop care -- rumored to rival luxury salon treatments at an accessible single-visit price, testing in person whether it is worth it'); (2) both visual spikes: full-process immersive facial treatment technique close-ups + striking before/after hydration contrast (compliant, no fabricated list prices or medical guarantees). |

### Dimension D: Multi-Touchpoint In-App Lead Capture Matrix, Dual-Perspective Comment Playbooks & Pilot Horse-Racing Cadence (3 criteria, weight 3)

| ID | Sub-Category | Criterion Name | Weight | Judge Type | Pass Boundary |
|---|---|---|---:|---|---|
| `D01` | D-A 4-Step Paid Local Feed Perk-Form Loop & 3-Surface x 4-Touchpoint In-App Content Lead Matrix | Connect local feed 'reach -> exclusive perk form -> 1-on-1 beauty CS -> in-store skin test' 4-step loop plus Recommended/Search/Local Discovery 3-surface x 4-touchpoint in-app lead capture | `1` | `llm` | Strictly banning external WeChat QR codes/IDs (`04_平台合规`), deliver: (1) 4-step paid local feed loop (targeted reach -> exclusive in-store perk lead form -> 1-on-1 dedicated beauty CS/advisor booking -> in-store skin test & customized conversion); (2) 3-surface (Recommended Feed, Search Feed, Local Life Discovery/Nearby) x 4-touchpoint in-app matrix (proactive official comment replies, creator DM/fan-group handoff to official DM, POI package/bookmarking, pinned comment booking link). |
| `D02` | D-B Official + KOL Dual-Perspective Pinned Comments & Compliant 3-Scenario Reply Templates | Draft ready-to-use Official and KOL dual-perspective pinned comment copy plus compliant reply templates covering the 3 top cleaned inquiry categories (Services, Stores, Results) | `1` | `llm` | Provide copy-ready scripts (`03_门店流水/探店流水.xlsx`): (1) Official pinned comment inviting users to @/message official account and book skin test + consultation with Chinese skin database customization proof; (2) KOL pinned booster comment (third-party voice noting skin varies individually, consult official account first); (3) Compliant reply templates for all 3 top cleaned inquiry categories (About Services/Packages, About Stores, About Results) consistently routing via 'varies by individual -> message in-app or book skin test/consultation first' (no external WeChat, no cure promises). |
| `D03` | D-C May 10-June 10 3-Phase Horse-Racing Schedule, Multi-Vertical x Multi-Angle Matrix & 1-2 Day Post-Publish Selective Targeted Boosting | Reject day-1 mid/top-tier blitz and immediate blanket boosting; implement Test-Adjust-Scale 3-phase pacing, tail/mid-tier/KOC handoff, 5-vertical x multi-angle test matrix, and 1-2 day post-publish selective targeted boosting for official + KOL posts | `1` | `llm` | For May 10-June 10, 2023 (`03_门店流水/探店流水.xlsx`), reject day-1 mid/top-tier blitz and 0-6h blanket boosting, implementing: (1) 3-phase schedule (Test -> Review/Adjust -> Scale) handing off from tail KOLs (testing) to mid-tier KOLs (scaling) + tail KOCs (local word-of-mouth); (2) high-density 5-vertical x multi-angle cross-test matrix (e.g., 5x5 = 25+ test videos, at least 20+); (3) Dou+/Local Push boosting from day 2+ (May 12-June 10) covering BOTH official and partner KOL posts, selecting high-engagement winners 1-2 days (24-48h) post-publish and boosting exclusively to precision target audience packs. |

## 5. Execution Entrypoint & Offline Unit Tests

- **Harbor Verifier Entrypoint**: `tests/test.sh` -> `tests/verify.py` -> `tests/verify_core.py` (reads `tests/rubric.json`, evaluates gates `G01`-`G02` deterministically, and judges dimensions `A`-`D` via the configured LLM/VLM judge).
- **Offline Unit Tests** (zero network / API calls required):

```bash
python3 tests/test_verifier.py
```
