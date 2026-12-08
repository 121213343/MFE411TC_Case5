# MFE411TC Case 5 — Abnormal Episode Detection and Robot Dataset Cleaning

This repository contains a reproducible Python workflow for the Case 5 scenario
pack. It inspects every HDF5 robot demonstration, derives numerical and
image-based abnormality indicators, generates review evidence, records an
episode-level decision, and copies each original file into `clean/` or
`abnormal/` without modifying its contents.

> **Important:** The source dataset must not be uploaded to GitHub. Only code,
> documentation and aggregated/anonymous outputs should be published. The
> default data path in the script is a local absolute path for convenience;
> replace it with a relative path or an environment-specific path before
> publishing the repository.

## 1. Repository structure

```text
case5_robot_cleaning/
├── run_analysis.py          # CLI entry point
├── requirements.txt
├── README.md
└── src/
    ├── __init__.py
    ├── config.py             # thresholds and command-line arguments
    ├── hdf5_utils.py         # episode loading and structural validation
    ├── indicators.py         # numerical / image indicators and thresholds
    ├── review.py             # decision rules and manual overrides
    ├── evidence.py           # plots and contact sheets for review
    └── pipeline.py           # end-to-end orchestration and validation
```

## 2. Installation

```bash
python -m pip install -r requirements.txt
```

Required packages: `numpy`, `pandas`, `matplotlib`, `h5py`.

## 3. Running the workflow

```bash
python run_analysis.py \
  --data-dir "C:/Users/admin/Desktop/411大数据作业/case5/data" \
  --output-dir "./outputs_final"
```

Use a fresh output directory for each complete run. The workflow does not
bulk-delete previous outputs, which keeps the run safe and auditable.

Useful options:

```bash
# Stricter rule: also exclude episodes with multiple corroborating jumps
python run_analysis.py --decision-mode strict

# Apply manual review decisions after inspecting the evidence
python run_analysis.py --manual-overrides ./manual_overrides.csv
```

A manual override file must contain:

```csv
episode_id,decision,reason
episode_000080.hdf5,retain,"Reviewed frames 222-226; jump corresponds to a fast but continuous motion."
episode_000147.hdf5,exclude,"Repeated abrupt rotation with visual discontinuity; unsuitable for training."
```

`decision` must be `retain` or `exclude`. Overrides always take precedence over
automated decisions.

## 4. What the code checks

### Task A — Inspection
- Episode count and length distribution.
- Required HDF5 datasets and consistent sequence lengths.
- NaN / infinite values in `qpos` and `action`.
- Image array shape and numeric validity.
- Position, rotation and gripper distributions.
- Checks that `/action` equals `/observations/qpos` in this dataset version.

### Task B — Indicators
- Per-step position-jump norm `||Δx,y,z||`.
- Per-step rotation-jump norm `||Δr1,r2,r3||`.
- Per-step gripper jump `|Δg|`.
- Longest run of near-zero state change (`suspected_freeze`).
- Longest run of near-identical downsampled images (`suspected_repeated_frames`).
- Image quality: darkness, overexposure, low contrast and low Laplacian variance.
- Visual discontinuity from frame-to-frame grayscale difference.
- State/image synchronisation mismatch.
- Robust z-scores for episode length, start/end positions and path excursion.

Thresholds for jump statistics are data-driven at the **episode level**:

```text
threshold = median(episode maximum) + k × 1.4826 × MAD(episode maximum)
```

with `k = 5` by default (`--episode-mad-k`). Using episode maxima instead of
every transition prevents tens of thousands of normal steps from creating
hundreds of false flags. The gripper threshold is never lower than 0.8 on the
normalised `[0, 1]` gripper scale. Candidate-only robust-z signals use
`--outlier-z` (default 10). Image-quality and freeze thresholds are explicit
configuration values and can be changed from the command line.

### Task C — Review
Automated detections are **candidates**, not ground truth. The default
`conservative` policy excludes only:

- structurally invalid or unreadable files,
- episodes with severe image-quality problems,
- long freezes or near-identical frame runs.

Large jumps and unusual paths are flagged for review but retained by default,
because a valid demonstration may contain fast motion. The `strict` policy
additionally excludes episodes with at least three corroborating position,
rotation and visual jumps.

### Task D — Output dataset and validation
- Source files are never modified.
- Each episode is placed byte-for-byte into exactly one of `clean/` or `abnormal/`.
  The code first tries a hard link (identical file content without duplicating
  the 6 GB dataset) and falls back to a normal copy if hard links are unavailable.
  Hard-linked files appear as ordinary files and pass the SHA-256 identity check.
- `validation_report.json` confirms completeness, no overlap, review agreement
  and SHA-256 identity of outputs.

## 5. Outputs

```text
outputs_final/
├── clean/                    # retained episodes (byte-identical copies)
├── abnormal/                 # excluded episodes (byte-identical copies)
├── episode_review.csv        # one row per episode
├── indicators.csv            # full numerical indicators
├── thresholds.json           # thresholds and reproducibility settings
├── validation_report.json    # output integrity checks
├── evidence/                 # per-flagged-episode plots and contact sheets
└── reports/
    ├── flagged_episodes.csv
    ├── episode_lengths.png
    ├── issue_counts.png
    ├── max_pos_jump_distribution.png
    ├── max_rot_jump_distribution.png
    ├── severe_image_frac_distribution.png
    └── decision_counts.png
```

`episode_review.csv` contains the required fields `episode_id`, `num_steps`,
`flagged`, `issue_type`, `frame_range`, `decision` and `reason`, plus numerical
indicator columns. **Frame indices are 0-based and refer to transitions
between frame `t` and `t+1`.**

## 6. Before submission

1. Inspect `evidence/*_trajectory.png` and `evidence/*_frames.png` for flagged
   episodes.
2. Add justified entries to `manual_overrides.csv` and re-run the pipeline.
3. Check `validation_report.json` reports `"passed": true`.
4. Upload only the code and README to GitHub; do **not** upload the HDF5 data.
5. In the report appendix, paste the GitHub link immediately after the
   reference list, as required by `MFE411TC_Coursework_ReportFormat.docx`.
6. Complete the AI-use declaration in your own words, stating how the generated
   code was checked and verified.

## 7. Mapping to the report template

| Report section | Evidence produced by this code |
|---|---|
| Introduction / Background | Dataset purpose, episode-level cleaning problem |
| Problem definition | `README.md` sections 1 and 4 |
| Dataset description | `episode_lengths.png`, `indicators.csv` |
| Methodology | Indicator formulas and threshold rule in section 4 |
| Experiments and results | `episode_review.csv`, `flagged_episodes.csv`, plots |
| Discussions | Decision policy, borderline cases, limitations in section 4 |
| Conclusions | Counts in the CLI summary and `decision_counts.png` |
| Appendix | GitHub repository link |
