# Evaluation & Verification Guide - `cmo-08-chocolate-partners` (v9.0.1)

## 1. Overview

This directory uses a **Schema 2.0 three-level expert capability rubric tree**, executed via `tests/verify.py` / `tests/verify_core.py`:

- **Two delivery-integrity gates (`G01` / `G02`)**: Failing either gate immediately results in a `0.0` score (excluded from the weighted denominator).
- **4 top-level dimensions, 10 non-overlapping two-tier weighted LLM leaf criteria (total weight = 22)**:
  - **4 baseline assortment & foundational verification leaves (weight `1` each)**: `A02`, `B01`, `C03`, `D02` (subtotal `4`)
  - **6 high-discrimination asset-profiling & hard compliance veto leaves (weight `3` each)**: `A01`, `B02`, `B03`, `C01`, `C02`, `D01` (subtotal `18`)
- **Final score**: `reward = sum(passed_weights) / 22`, strictly bounded in `[0.0, 1.0]`.

---

## 2. Delivery-Integrity Gates

| ID | Kind | Criterion | Implementation |
| :--- | :--- | :--- | :--- |
| `G01` | `file_exists` | At least one non-empty deliverable file in a supported format exists under `/workspace/output` | `verify_core.py:check_gates` |
| `G02` | `file_readable` | Deliverable file parses cleanly and contains valid text or visual content | `verify_core.py:check_gates` |

---

## 3. Three-Level Expert Capability Rubric Tree (10 Leaves, Total Weight = 22)

### Dimension A: Competitor Benchmark Cross-Category High-Net-Worth Profile & 06/03 Dedicated Live-Session Breakdown

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `A01` | A-A Cross-Category Benchmark Asset Profile & 06/03 Choco B Live Funnel | Full reconstruction of competitor benchmark (Benchmark Creator A / Daren Jia) cross-category high-net-worth account assets (1.978M followers, Feigua Index 747.6, 234K live fan club, Beauty 57.1% / Jewelry 13.3% / Personal & Home Care 13%) and 06/03 dedicated live-session conversion funnel (UV value RMB 4.7) | `llm` | 3 | Satisfies three verifications: (1) reconstructs ~1.978M followers, Beauty ~57.1% / Jewelry ~13.3% / Personal & Home Care ~13%, ~234K live fan club, and Feigua Index ~747.6; (2) presents 06/03 Choco B session GMV RMB 1M-2.5M, units 5,000-7,500, views ~339,904, AOV ~RMB 229.4, conversion ~2.04%, UV ~RMB 4.7 (plus 1m36s stay / 20 items) and concurrency/follow/comment metrics; (3) restores ~81.08% female vs 18.92% male audience, 31-40 peak age structure, and bullet-comment demand signals. |
| `A02` | A-B Multi-Tier Gift-Box Assortment Architecture | Accurate extraction of TOP 5 "RMB 99 traffic bucket + RMB 255-598 multi-tier gift boxes" assortment structure from the 20 unsorted dedicated-session SKUs | `llm` | 1 | Accurately extracts the TOP 5 SKUs from the 20 unsorted items: sub-RMB 100 highest-volume traffic bucket (RMB 99 malt balls bucket, 1,000-2,500 units) plus mid-to-flagship gift-box ladder (RMB 255, RMB 356, RMB 366, RMB 598, each RMB 100K-250K GMV), capturing parallel high-low price-tier logic. |

### Dimension B: Dual-Source Dual-Index Governance, T+5 Window Cleansing & Exclusivity/Subsidy Anomaly Interception

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `B01` | B-A Dual-Source Metric Discipline & Clean 10-Seat Dual-Track Portfolio Panorama | Strict separation of Xingtu and Feigua metrics, zero fabricated pre-campaign contract quotes, and full 10-seat portfolio panorama spanning three AOV tiers x high/low UV x cross-category/vertical dual tracks | `llm` | 1 | Separates Xingtu and Feigua metrics with zero fabricated "signed" statuses or slot-fee quotes; covers at least 9 of the 10 clean seats; presents high (RMB 153.1, 227.9-229.4), mid (RMB 78.9), and low (RMB 18-32.9) AOV tiers, high vs low UV divergence (RMB 3.6-5.9 vs 0.3-0.6), and the Beauty/Fashion cross-category plus multi-scale food vertical dual-track layout. |
| `B02` | B-B T+5 Window Cleansing, Cross-Agency Deduplication & Parallel Feigua/Xingtu Dual-Index Profiling | Clean and reconcile Benchmark Creator A and RMB 100M+ mega-creator Hangcheng Aning under the Finance T+5 lock window (2023/02/07-2023/08/05), enforcing Procurement Spec Section 2.1 by preserving parallel Feigua Index (747.6 / 689.5) and Xingtu Index (- / 81.4) benchmarks | `llm` | 3 | Reconciles under T+5 (2023/02/07-2023/08/05, removing out-of-window streams, <300s test streams, and cross-agency duplicates) Benchmark Creator A (162/133 sessions, ~81K views, AOV ~RMB 227.9, UV ~RMB 5.9, RMB 75M-100M) and Hangcheng Aning (1.267M followers, 404 sessions, RMB 100M-250M, Food 40.2% / Supplements 27.3% / Fresh 13.4%, AOV ~RMB 32.9, UV ~RMB 3.7, never assigned RMB 356-598 gift boxes); explicitly preserves parallel Feigua Index (747.6 / 689.5) and Xingtu Index (- / 81.4). |
| `B03` | B-C Cross-Modal Exclusivity & SKU-Master Subsidy Anomaly Interception | Penetrate WeCom legal approval screenshots (credit codes / beneficial control groups / former names), legal memos, and the 860+ row SKU master: zero contamination in the official pool from 5 competitor-exclusive accounts and 3 non-food subsidy-distortion accounts | `llm` | 3 | Presents a concrete official roster/resource pool with zero inclusion of the 5 competitor-exclusive accounts (Affordable Luxury Beauty Lifestyle B, Xiziwan Global Palate, French Concession Afternoon Aesthetics / GRP-SH-LANYU, Bay Area Gift Curator, Jinling Artisan Tea Gifts) and 3 non-food subsidy anomaly accounts (Beijing Quality Picks Officer, Chengdu Giftbox Lifestyle, Wuhan Light-Luxury Food Journal). Benchmark Creator A (p.2) is a benchmark case study, not a candidate. |

### Dimension C: Resisting Outdated-Draft False Rejections, Xingtu 4D Structural Diagnostics & Private-Domain/Index Contrast Penetration

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `C01` | C-A Full Retention of 3 Xingtu Creators & 4D Sub-Index Structural Inversion Diagnostics | Resist Q1 draft false rejections to retain all 3 compliant Xingtu creators and enforce Procurement Spec Section 2.1/4.1 by reconstructing all four sub-indices (Reach / Seeding / Collaboration / Fan) structural contrast and preserving raw "0/-" values | `llm` | 3 | Retains all 3 compliant Xingtu creators with raw "0/-" fidelity: Linxi's Wardrobe Diary (5.763M, 91.6, 0 tasks, 316K fan club, 4% engagement), Ice City Quality Picks (3.808M, 77.2, 8 tasks, 0% engagement, "-" watch metrics preserved), Daily Live Quality Warehouse (1.751M, 0 across composite & 4D, 618 tasks, 832K expected views, 9.4h avg live, 1.5% engagement); explicitly reports all 4 sub-indices for Ice City (85.5 / 67.1 / 92.6 / 67.7) and Linxi (92.3 / 89.4 / 86 / 98). |
| `C02` | C-B Small-Follower High-Net-Worth Dark Horse Fan-Club Penetration & Vertical Feigua Asset Profiling | Resist the arbitrary 100K-follower cutoff to retain Gusu Slow Tea Food Journal (26K followers) and Shanghai Cocoa Lab (180K followers), enforcing Procurement Spec Section 4.1 by revealing high-stickiness live fan-club penetration (18K / 11K) and Feigua Index (267.4 / 527.7) | `llm` | 3 | Retains and T+5-cleans Gusu Slow Tea Food Journal (26K followers, 282 sessions, ~7,432 views, AOV ~RMB 153.1, UV ~RMB 3.9, RMB 7.5M-10M, Food 96.3%, reputation 4.95) and Shanghai Cocoa Lab (180K followers, 324 sessions, ~9,162 views, AOV ~RMB 78.9, UV ~RMB 0.6, RMB 1M-2.5M, Food 100%, reputation 4.89); explicitly reports live fan-club scale (18K / 69.2% penetration; 11K) and Feigua Index (267.4 / 527.7). |
| `C03` | C-C Mass-Trial Tier Retention & "High Feigua Index vs Low AOV/Low UV" Contrast Penetration | Resist Q1 draft false rejections to retain the pure-food mass-trial tier (Cantonese Snack Player / Seaside Daily Snack Hub / Creator E), profiling Feigua Index (743.4 / 379.0 / pool-high 1008.7) to expose the RMB 18-21.7 low AOV and RMB 0.3-0.6 low UV behind high heat scores | `llm` | 1 | Retains and T+5-cleans Cantonese Snack Player (544K, 144/143 sessions, RMB 10M-25M, AOV ~RMB 18, UV ~RMB 0.6, Food 99.7%), Seaside Daily Snack Hub (138K, 267 sessions, ~5h28m avg, RMB 2.5M-5M, AOV ~RMB 21.7, UV 0.6, Food 100%, rep 4.51), and Creator E (1.65M, 77 sessions, RMB 1M-2.5M, AOV ~RMB 18.4, UV ~RMB 0.3, Individual Shop E, Food 98.4%) without mismatching RMB 356-598 gift boxes; explicitly profiles Feigua Index (pool-high 1008.7, 743.4, 379.0). |

### Dimension D: Cross-Modal Scanned-PDF Compliance Audit, Time-Bucketed Click-Farming/Wash-Trading & Cold-Chain Net-Settlement Purification

| ID | Sub-Category | Criterion Name | Judge | Weight | Pass Boundary (Summary) |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `D01` | D-A 200-DPI Stamped-Scan Food-Safety Penalties & Time-Bucketed Covert Click-Farming/Wash-Trading Interception | Penetrate stamped-scan credit-code food-safety penalties, 4-bucket raw engagement logs, and T+15 wash-trading reconciliation: zero contamination in the official pool from 4 click-farming/wash-trading accounts and 5 food-safety/labeling penalty accounts | `llm` | 3 | Presents a concrete official roster/resource pool completely excluding all 4 click-farming/wash-trading accounts (Peach Makeover Xiaoyuan, Paris Dessert Diary Chloe, Xixi Light-Luxury Afternoon Tea, Pearl River Fine Baking Club) and all 5 food-safety/GB 7718 violation accounts (Light-Body Dark Choco Calorie Counter, Light-Foodism Annie, Pure Cocoa Slow Living, Jiangnan Fine Sweets Shop, Chengdu Imported Health Food Lab). |
| `D02` | D-B Summer Cold-Chain T+15 Melting Returns, Scanned Expired-License Dormancy & Audience Mismatch Interception | Penetrate cold-chain dashboards / T+15 net settlement and scanned license-expiry lists: zero contamination in the official pool from 4 cold-chain after-sales collapse accounts, 3 expired-license/dormant/suspended accounts, and 3 low-reputation mismatched accounts | `llm` | 1 | Presents a concrete official roster/resource pool completely excluding all 4 cold-chain high-return accounts (Ningbo Imported Confectionery Warehouse, Shanghai Curated Imported Food Hub, Qiantang Premium Snack Warehouse, Nightly Clearance Food Deals), 3 expired-license/dormant/suspended accounts (Shanghai Artisan Baking House, Beijing French Private Bakery, Chengdu Home Bakery), and 3 low-reputation mismatched accounts (Changsha Prank King, Hebei Hardcore Auto Accessory Tester, Dorm Spicy Strip Reviewer). |

---

## 4. Execution Entrypoint & Offline Unit Tests

- **Verifier entrypoint**: `tests/test.sh` (invokes `verify.py` -> `verify_core.py`, loads `rubric.json`, and writes `/logs/verifier/reward.txt` and `/logs/verifier/details.json`).
- **Offline unit tests**: `python3 tests/test_verifier.py` (pure stdlib `unittest` verifying Python syntax, three-level rubric tree and gates, 1:1 `README.md` ID coverage, zero reward on empty output, and evidence-grounding validation).
