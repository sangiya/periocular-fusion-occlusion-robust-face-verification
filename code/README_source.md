# Source entry points

- `verify_results.py`: check archived scores, calibration, hashes and CSV result tables.
- `verify_completed_cpu.py`: the 15 CPU models and their 120 score files.
- `verify_strengthening.py`: shared-crop SFace and masked-identity sensitivity results.
- `verify_result_tables.py`: compare numerical CSV tables with evaluation records.
- `check_paired_intervals.py`: independently reconstruct paired resampling intervals (NumPy).
- `regenerate_completed_assets.py`: regenerate five plots in `results/figures/` (NumPy and Matplotlib).
- `evaluate_shared_crop_sface.py` and `analyze_masked_identity_sensitivity.py`: additional recorded controls.

The final training and evaluation entry points are under `../reproduction/research_completion_2026-11-02/`. Those executed files and their manifests retain their original bytes because result signatures bind their hashes. `code/train.py` is a reference implementation, not the completed CPU sweep entry point. Use `manifests/cpu_followup/training_manifest.csv` for the final experiment.
