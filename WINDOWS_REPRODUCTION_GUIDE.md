# Windows CPU reproduction

The recorded 15-model experiment is complete. Checking its saved scores does not require a GPU or another training run.

From the repository root:

```powershell
python code/verify_results.py
python -m unittest discover -s code/tests -v
python run_seed_sweep.py --status
```

The verifier checks the archived scores, calibration, protocol hashes, executed-source hashes, manuscript tables and publication packages. It does not load the face images or rerun inference.

## Repeat training and evaluation

Arrange the folders under a common dataset root:

```text
data_plan/
  publication_release/
  research_completion_2026-11-02/
  data/
  work/
```

Copy the full `reproduction/research_completion_2026-11-02/` folder next to `publication_release/`. Keep `experiment/` and `cpu_runs/runtime/` with it. This preserves the relative paths expected by the executed code.

Restore the authorised source images and crops at the paths in the manifests. Install the recorded dependencies from `configs/requirements-cpu-completed.txt` and read `ENVIRONMENT.md`. Cache the DINOv2-base weights before running offline. Images, pretrained weights and trained checkpoint binaries are not included in this release.

The final training manifest is `manifests/cpu_followup/training_manifest.csv`. Its SHA-256 is `e1be6e7ce28e795a8b4a0d66cce8c704964b589607b0622ae9eea600682d8560`. The copy under the executed folder's `experiment/` directory must match it.

From the common root, using the Python environment prepared for training:

```powershell
python -u research_completion_2026-11-02/run_cpu_sweep.py
python research_completion_2026-11-02/status_cpu.py
```

The coordinator trains and evaluates five configurations with three seeds. The recorded settings are CPU execution, eight threads, batch size 16, five epochs and no batch limit. Run `code/train.py` only when using the reference implementation; it is not the entry point for the completed CPU experiment.

## Resume an interrupted run

The trainer saves the model, optimiser, sample order, next-batch position and random-number-generator states about every ten minutes and at epoch boundaries. Restarting the coordinator resumes a compatible incomplete run from its latest checkpoint. Unsaved batches are repeated. Verified completed runs are retained.

Sleep pauses execution. Shutdown ends it, so the coordinator must be launched again. A lock prevents two coordinators from running together in the recorded Windows setup. The retry logic handles one recorded Windows interruption condition; it is not a general automatic-restart service.

Keep the computer powered and awake during training. Recorded wall-clock times include interruptions and sleep. Exact agreement across other hardware or software versions is not guaranteed.

## Figures and records

Run `python code/regenerate_completed_assets.py` to recreate the five standalone result plots with the recorded plotting dependencies. The current publication files are in `submission_ieee/` and `submission_arxiv/`. Recompiling changed LaTeX sources also requires refreshing the build and package records.

Use `RESEARCH_FILES.txt` to locate image-path manifests, raw scores and test evidence. Preserve the executed-source and manifest bytes: the result records use their hashes to identify the experiment. A newly trained run needs its own progress and evaluation records.
