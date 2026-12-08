# Case 5 PDF compliance checklist

Source: `C:\Users\admin\Desktop\411大数据作业\case5\Case_5_Robot_Dataset_Abnormal_Detection.pdf` (4 pages).  
Checked against: `case5_robot_cleaning/` code, `outputs_reviewed/`, and `MFE411TC_Case5_Report_v5.docx`.

## Overall

The core technical workflow follows the Case 5 specification closely. Most required work is complete. The remaining items are mainly **packaging and report polish**, not analysis logic.

| # | PDF requirement | Status | Evidence / location | Notes |
|---|---|---|---|---|
| 1 | Reproducible workflow for abnormal episode detection and cleaning | Done | `run_analysis.py`, `src/`, `README.md` | Modular pipeline, fixed seed, logged thresholds, CLI. |
| 2 | Episode-level filtering only; no frame removal or value modification | Done | `src/pipeline.py`, `outputs_reviewed/clean/`, `abnormal/` | Whole files are assigned to one folder; source HDF5 files are read-only. |
| 3 | Preserve original dataset; no ground-truth labels; explicit criteria and evidence | Done | `episode_review.csv`, `evidence/`, report | No labels used; decisions backed by indicators and images. |
| 4 | Inspect every file; support different episode lengths | Done | 248 episodes, lengths 308–409 | All files processed; no hard-coded length. |
| 5 | Correct HDF5 structure: qpos (T,7), images (T,224,224,3), action (T,7) | Done | `src/hdf5_utils.py` | Validates required datasets and shapes. |
| 6 | Use per-step changes; no assumed velocities/units | Done | `src/indicators.py` | Position/rotation/gripper per-step deltas; no timestamps assumed. |
| 7 | Episode count and length distribution | Done | `reports/episode_lengths.png`, `indicators.csv` | 248 episodes; 308–409 steps. |
| 8 | Missing/unreadable datasets, shapes, sequence consistency | Done | `validation_report.json`, `indicators.csv` | All 248 structurally valid. |
| 9 | NaN, infinity, invalid numeric values | Done | `src/hdf5_utils.py`, validation report | None found. |
| 10 | Position, rotation, gripper distributions | Done | `indicators.csv`, summary plots | Thresholds derived from episode maxima. |
| 11 | Representative trajectory plots and image sequences for inspection | Partial | `evidence/` only for flagged episodes | Need at least one **normal/representative** episode plot and frame strip; currently only candidates have evidence. |
| 12 | Numerical trajectory indicators + image-based indicators | Done | `src/indicators.py` | Position/rotation/gripper jumps, image jumps, freeze/repeat, image quality, sync mismatch. |
| 13 | Suggested indicator directions | Mostly done | `episode_review.csv` columns | Trajectory jumps, unusual start/end, suspected freeze/repeat, image quality, gripper jumps, sync mismatch implemented. Explicit occlusion and prolonged-gripper-value indicators were not implemented; PDF says these are suggestions, not mandatory. |
| 14 | Use “suspected temporal discontinuity” wording when dropped frames cannot be confirmed | Done | Report Discussions section | Report states dropped frames cannot be confirmed without timestamps. |
| 15 | Treat automated detections as candidates; review evidence before final decision | Done | `manual_overrides.csv`, `outputs_reviewed/episode_review.csv` | 12 flagged episodes manually reviewed with trajectory and frame evidence. |
| 16 | For each flagged episode: identify issue and location | Done | `issue_type`, `frame_range` in review table | Frame range recorded where applicable; 0-based indexing stated in `frame_index_base`. |
| 17 | Inspect trajectory plots, state curves, camera frames | Done | `evidence/*.png` | 12 sets of trajectory and frame images reviewed. |
| 18 | Decide retain/exclude and record reason | Done | `outputs_reviewed/episode_review.csv` | All 12 retain decisions have evidence-based reasons prefixed `Manual review:`. |
| 19 | Explicit abnormality criteria, threshold selection, borderline handling | Done | README, report Methodology, `thresholds.json` | Episode-level median + scaled MAD; gripper floor 0.8; candidate-only robust-z; borderline cases explained. |
| 20 | Do not exclude solely for length/rarity/different path | Done | Report Discussions; review reasons | 8 unusual start/end episodes were flagged but retained after review. |
| 21 | If excluding task failures, define observable criteria | Done / N/A | Report | No task-failure exclusions were made, so no extra failure criterion needed. |
| 22 | Source unchanged; copy each episode into exactly one folder | Done | `outputs_reviewed/clean/`, `abnormal/`, validation report | 248 clean, 0 abnormal, no overlap. Outputs are hard links by default to save disk space; content and filenames are preserved and SHA-256 checked. If strict physical copies are required, switch copy mode in code. |
| 23 | Submission structure: `submission/{clean,abnormal,episode_review.csv,analysis.ipynb,report.pdf,README.md}` | Missing | Current outputs are in `outputs_reviewed/` and report in workspace root | Need assemble the final `submission/` folder. Scripts may replace `analysis.ipynb` if README explains workflow. |
| 24 | Validate: every source accounted for, no overlap, copies unchanged, review table matches folders | Done | `validation_report.json` | `validation_passed=true`, missing decisions `[]`. |
| 25 | `episode_review.csv` required fields | Done | `outputs_reviewed/episode_review.csv` | Has episode_id, num_steps, flagged, issue_type, frame_range, decision, reason. |
| 26 | Add numeric indicator columns; state frame index base | Done | `episode_review.csv` header | Many numeric columns; `frame_index_base=0`. |
| 27 | A flagged episode may be retained with justification | Done | 12 flagged rows all retain | Explicit manual-review justifications present. |
| 28 | Deliverables: clean/abnormal, review table, reproducible code, README | Done | `outputs_reviewed/`, `case5_robot_cleaning/` | Code and README are complete; final submission folder not yet assembled. |
| 29 | Report: methods, thresholds, representative cases, results, limitations | Done | `MFE411TC_Case5_Report_v5.docx` | All sections present; two summary figures inserted. |
| 30 | Report: compare before/after cleaning by episodes and time steps | Partial | Report currently gives episodes but not exact total steps | Exact values: before 248 episodes / 86,799 steps; after 248 episodes / 86,799 steps; excluded 0 episodes / 0 steps. Add this explicit comparison. |
| 31 | Report: examples of retained, excluded, borderline cases | Partial | Report has retained and borderline examples; no excluded examples | Because no episodes were excluded, state explicitly that there are no excluded examples and explain why. |
| 32 | Discussion: precision/recall unavailable; risks of both error types | Done | Report Discussions | States no ground truth; discusses excluding valid vs retaining problematic demonstrations. |

## Items to finish before submission

1. **Create the final `submission/` folder** and copy:
   - `outputs_reviewed/clean/`
   - `outputs_reviewed/abnormal/`
   - `outputs_reviewed/episode_review.csv`
   - `case5_robot_cleaning/README.md`
   - code files (`run_analysis.py`, `src/`, `requirements.txt`) replacing `analysis.ipynb`
   - final `report.pdf`
2. **Export the report to PDF** after filling personal details, GitHub link and AI declaration.
3. **Add exact before/after comparison** to the report: 248 / 86,799 steps before; 248 / 86,799 steps after; 0 excluded.
4. **Add one representative normal episode** trajectory plot and frame strip to satisfy Task A more literally.
5. Optionally change hard-link output copying to physical copying if the marker expects independent files; current files are content-identical and validated.
