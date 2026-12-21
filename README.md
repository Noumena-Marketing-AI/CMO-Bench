# Noumena Evaluation

Open-source evaluation suite from Noumena for real-world marketing AI agents.

**Current Release:** **CMO-Bench** — 15 de-identified **Harbor v1.4** task packages spanning all 6 marketing domains.

- **Paper:** [arXiv:2612.22656](https://arxiv.org/abs/2612.22656)
- **Website:** [marketinglastexam.ai](https://marketinglastexam.ai)
- **Dataset:** [Noumena-AI/CMO-Bench](https://huggingface.co/datasets/Noumena-AI/CMO-Bench)

Each task is self-contained with an offline rollout container (`environment/`), multi-file workspace (`environment/task_folder/`), real practitioner reference deliverable (`solution/artifacts/`, 14 PDFs + 1 PPTX), and standalone rubric-driven LLM/VLM verifier (`tests/`).

## CMO-Bench Tasks (15)

| # | Task ID | Domain | Stage | Workspace Files | Reference Deliverable | Criteria / Weight |
| :-: | :--- | :--- | :-: | :-: | :--- | :-: |
| 1 | [`cmo-01-browser-launch`](cmo-bench/tasks/cmo-01-browser-launch) | Insight & Strategies | Pre-Campaign | 6 | `helios-launch-web-print.pdf` | 11 / 21 |
| 2 | [`cmo-02-camping-operations`](cmo-bench/tasks/cmo-02-camping-operations) | Insight & Strategies | Pre-Campaign | 7 | `outdoor-camping-operation.pdf` | 10 / 17 |
| 3 | [`cmo-04-apparel-media`](cmo-bench/tasks/cmo-04-apparel-media) | Media Planning | Pre-Campaign | 9 | `project-apparel-media.pdf` | 12 / 12 |
| 4 | [`cmo-05-skincare-local`](cmo-bench/tasks/cmo-05-skincare-local) | Media Planning | Pre-Campaign | 7 | `project-skincare-local.pdf` | 12 / 12 |
| 5 | [`cmo-06-beauty-seeding`](cmo-bench/tasks/cmo-06-beauty-seeding) | Media Planning | Pre-Campaign | 9 | `project-beauty-seeding.pdf` | 12 / 27 |
| 6 | [`cmo-07-streaming-recap`](cmo-bench/tasks/cmo-07-streaming-recap) | Influencer Marketing | Post-Campaign | 6 | `project-streaming-recap.pdf` | 11 / 25 |
| 7 | [`cmo-08-chocolate-partners`](cmo-bench/tasks/cmo-08-chocolate-partners) | Influencer Marketing | Pre-Campaign | 17 | `project-chocolate-partners.pdf` | 10 / 22 |
| 8 | [`cmo-09-snack-creators`](cmo-bench/tasks/cmo-09-snack-creators) | Influencer Marketing | Post-Campaign | 4 | `cravebites-tiktok-case-study.pdf` | 10 / 21 |
| 9 | [`cmo-10-otc-content`](cmo-bench/tasks/cmo-10-otc-content) | Content Creation | Pre-Campaign | 7 | `project-otc-content.pdf` | 10 / 22 |
| 10 | [`cmo-13-chocolate-operations`](cmo-bench/tasks/cmo-13-chocolate-operations) | Media Operations | In-Campaign | 8 | `project-chocolate-operations.pdf` | 11 / 25 |
| 11 | [`cmo-14-hotel-operations`](cmo-bench/tasks/cmo-14-hotel-operations) | Media Operations | Pre-Campaign | 8 | `project-hotel-operations.pptx` | 12 / 27 |
| 12 | [`cmo-15-film-relaunch`](cmo-bench/tasks/cmo-15-film-relaunch) | Media Operations | In-Campaign | 9 | `project-film-relaunch.pdf` | 11 / 11 |
| 13 | [`cmo-16-meta-incrementality`](cmo-bench/tasks/cmo-16-meta-incrementality) | Measurement & Review | Post-Campaign | 13 | `project-meta-incrementality.pdf` | 12 / 28 |
| 14 | [`cmo-17-film-reach`](cmo-bench/tasks/cmo-17-film-reach) | Measurement & Review | Post-Campaign | 7 | `project-film-reach.pdf` | 10 / 22 |
| 15 | [`cmo-18-telecom-b2b`](cmo-bench/tasks/cmo-18-telecom-b2b) | Measurement & Review | Post-Campaign | 7 | `project-telecom-b2b.pdf` | 10 / 22 |

All 15 Harbor task packages are hosted directly in [`cmo-bench/tasks/`](cmo-bench/tasks) (mirrored 1:1 with [HuggingFace `Noumena-AI/CMO-Bench`](https://huggingface.co/datasets/Noumena-AI/CMO-Bench)) and pass verifier self-check (`Oracle = 1.00`, `NOP = 0.00`). Machine-readable metadata is available in [`cmo-bench/manifest.json`](cmo-bench/manifest.json).

## Quickstart

**1. Use the bundled Harbor task packages directly (or download from HuggingFace)**

All 15 task packages are available directly under `./cmo-bench/tasks/` after cloning this repository.

If you prefer downloading only the dataset mirror from HuggingFace:

```bash
python3 scripts/download_dataset.py --output-dir ./cmo-bench-data
# or directly via the HuggingFace CLI:
hf download Noumena-AI/CMO-Bench --repo-type dataset --local-dir ./cmo-bench-data
```

**2. Run offline verifier contract self-tests (no API key required)**

```bash
python3 scripts/verify_contracts.py
```

**3. Configure the judge and build standalone Harbor containers**

```bash
export JUDGE_API_KEY="<your-api-key>"
# Optional overrides (defaults shown):
export JUDGE_API_BASE="https://api.deepseek.com/v1"
export JUDGE_MODEL="deepseek-v4.1-flash"

docker build -t cmo-01-env ./cmo-bench/tasks/cmo-01-browser-launch/environment
docker build -t cmo-01-verifier ./cmo-bench/tasks/cmo-01-browser-launch/tests
```

Agents execute offline in `/workspace`, read workspace files from `/workspace/task_folder/`, and write deliverables to `/workspace/output/`. The verifier writes normalized scores in `[0.0, 1.0]` to `/logs/verifier/reward.txt`.

## Repository Structure

```text
.
├── README.md
├── cmo-bench/
│   ├── manifest.json          # English metadata index for all 15 Harbor tasks
│   └── tasks/                 # 15 standalone Harbor v1.4 task packages (mirrored with HuggingFace)
│       └── cmo-*/
│           ├── task.toml
│           ├── instruction.md
│           ├── environment/   # Offline rollout container + task_folder/
│           ├── solution/      # Oracle solve.sh + practitioner reference deliverable
│           └── tests/         # Standalone rubric.json + LLM/VLM verifier + contract tests
└── scripts/
    ├── download_dataset.py    # Optional: download Noumena-AI/CMO-Bench mirror from HuggingFace
    └── verify_contracts.py    # Run offline verifier contract tests across all tasks
```

## Citation

If you use CMO-Bench in your research, please cite:

```bibtex
@misc{zou2026cmobenchmeasuringmarketingjudgment,
      title={CMO-Bench: Measuring Marketing Judgment of AI Agents Across the Digital Campaign Lifecycle},
      author={Guanyun Zou and Fei Ye and Tianyi Zhang and Zeming Liu and Jianghao Lin and Quanming Yao and Yangqiu Song and Jiajun Li and Huan Zhao},
      year={2026},
      eprint={2612.22656},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2612.22656},
}
```

## Contact

For inquiries or research collaboration, contact [hello@noumena.com.cn](mailto:hello@noumena.com.cn).
