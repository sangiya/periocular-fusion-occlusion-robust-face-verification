# Running the experiment

Use the repository folder name `publication_release`. The executed CPU code expects this folder beside the datasets and working folders. Use a separate checkout for new runs so that the released results remain intact.

## 1. Check the stored results

From `publication_release/`:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
python run_seed_sweep.py --status
```

These commands need Python's standard library only. They do not repeat training or inference. A passing check does not establish data permissions.

## 2. Arrange the training workspace

```text
data_plan/
  publication_release/
  research_completion_2026-11-02/
  data/
  work/
```

Copy the executed-source directory to the sibling location shown above. From `data_plan/`, in PowerShell:

```powershell
Copy-Item -LiteralPath publication_release/reproduction/research_completion_2026-11-02 -Destination research_completion_2026-11-02 -Recurse
```

On Linux or macOS:

```sh
cp -R publication_release/reproduction/research_completion_2026-11-02 research_completion_2026-11-02
```

Use a new destination. Keep `experiment/` and `cpu_runs/runtime/` with the scripts. Do not merge into an older training run. The released copy excludes checkpoints, caches and live process files. Its trainer and runtime retain their recorded bytes.

## 3. Install the environment and cache DINOv2

The completed run used Windows, Python 3.11 and CPU PyTorch. From `data_plan/`:

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in PowerShell, or `source .venv/bin/activate` in a POSIX shell. Then:

```sh
python -m pip install -r publication_release/configs/requirements-cpu-completed.txt
python -m pip check
```

The requirements file is the installed-environment snapshot; wheel availability and compatibility on another system are not guaranteed. Use a compatible CPU PyTorch build and record any changes with the new run. [ENVIRONMENT.md](ENVIRONMENT.md) gives the experimental settings.

The trainer sets offline mode. Cache its pretrained model while online, using the same user and cache as the later training run:

```sh
python -c "from transformers import AutoModel; AutoModel.from_pretrained('facebook/dinov2-base')"
```

Unset any enclosing shell's `HF_HUB_OFFLINE` and `TRANSFORMERS_OFFLINE` variables for this download. Model terms apply separately.

## 4. Prepare and check images

Follow [DATASETS.md](DATASETS.md). Put source images under `data_plan/data/` and restore existing periocular crops under `data_plan/work/` if available. From `data_plan/`:

```sh
python publication_release/tools/prepare_inputs.py --data-root . --report input_check.json
```

The helper checks source-image hashes, required files and recorded evaluation-crop hashes. Training crops without an archived crop hash are counted separately; existence alone cannot certify their original bytes.

To create missing crops at the exact paths named in the final manifests:

```sh
python publication_release/tools/prepare_inputs.py --data-root . --create-crops --report crop_preparation.json
```

It uses the included MediaPipe crop function with margin 0.20 and size 224. It preserves existing crops and manifests. It checks available hashes and fails on missing inputs, detection failures or mismatches. Do not ignore mismatches or substitute whole-face inputs for failed periocular crops. Different source images, MediaPipe or JPEG implementations may prevent exact reconstruction.

The row-by-row implementation is `code/generate_periocular_mediapipe.py`. Its default margin is 0.35, whereas the reported experiment used 0.20. Use the helper for frozen paths: generating filenames from a differently ordered manifest would change their meaning.

## 5. Train and test on CPU

From `data_plan/`:

```sh
python -u research_completion_2026-11-02/run_cpu_sweep.py
```

The coordinator trains and evaluates five configurations with seeds 7, 42 and 123. Recorded settings are five full epochs, batch size 16, eight CPU threads, AdamW learning rate 0.0001 and weight decay 0.0001. The reported runs have no batch limit.

To run one model instead of the sweep:

```sh
python -u research_completion_2026-11-02/train_cpu.py --seed 42 --variant gated_fusion --threads 8
python -u research_completion_2026-11-02/evaluate_cpu.py --seed 42 --variant gated_fusion --threads 8
```

Valid variants are `frozen_whole`, `whole_lora`, `peri_lora`, `fixed_fusion` and `gated_fusion`. Run one coordinator at a time. Its process lock was implemented for Windows; saved-score portability checks do not establish cross-platform training equivalence.

New checkpoints go to `research_completion_2026-11-02/cpu_runs/checkpoints/`, evaluation files to `cpu_runs/evaluation/`, and console logs to `cpu_runs/logs/`. These are separate from `publication_release/results/cpu_clean/`. Do not present archived results as outputs of a new run.

## 6. Monitor and resume

Once the coordinator has written its first status file:

```sh
python research_completion_2026-11-02/status_cpu.py
```

Restart the same coordinator command to resume a compatible incomplete run. Checkpoints contain model and optimizer state, sample order, next-batch position and random-number-generator states. They are saved about every ten minutes and at epoch boundaries. Unsaved batches are repeated. A changed resume signature causes an error.

Sleep pauses execution; shutdown stops it. Keep the computer powered and awake. Recorded elapsed times include interruptions and are not uninterrupted timing benchmarks.

The preserved numerical and recovery tests can be run without starting training, from the repository root with the recorded dependencies installed:

```sh
python -m unittest discover -s reproduction/research_completion_2026-11-02 -p "test_cpu_*.py" -v
```

These check validation thresholds, input hashes, bootstrap calculations and optimizer/RNG recovery. They do not initialize or train a DINOv2 model.

## 7. Summaries, controls and figures

After the new evaluations finish, from `data_plan/`:

```sh
python research_completion_2026-11-02/summarize_cpu_results.py
```

This reads the new reports and writes summary and paired-comparison results under the new run's `cpu_runs/` directory. Check its completion state and model count.

Aligned SFace uses `research_completion_2026-11-02/run_sface_baseline.py`. It expects `models/sface.onnx` and `models/yunet.onnx` under that directory. Use the [OpenCV Zoo SFace](https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface) `face_recognition_sface_2021dec.onnx` and [YuNet](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) `face_detection_yunet_2023mar.onnx` files, saved as `sface.onnx` and `yunet.onnx`. Compare their hashes with `results/sface/BASELINE_REPORT.json`. The shared-crop control uses `code/evaluate_shared_crop_sface.py --data-root <data_plan> --model <sface.onnx>` from a working repository. These are distinct preprocessing protocols. The shared-crop script writes to that working repository's result folder.

From a working copy of `publication_release/`:

```sh
python code/analyze_masked_identity_sensitivity.py
python code/regenerate_completed_assets.py
```

These regenerate the sensitivity analysis and five figures from that copy's saved results. To analyse a new run, arrange its outputs in a separate matching result layout first. Do not mix new and archived scores.

The earlier input manifests and exclusion records remain under `manifests/` to explain the final protocol. `prepare_experiment.py` under the executed-source directory reconstructs the ROF protocol from the retained image inventory, near-duplicate candidates and upstream annotation tree. The exclusion of the confirmed photograph was a recorded manual decision; new candidate lists need review. Run protocol preparation only in a separate workspace, as it writes its `experiment/` files. Training uses the supplied frozen files directly and does not need protocol preparation to be rerun.

Standalone figure PDFs have one copy in `submission_ieee/`. Both venue manuscripts draw their figures inline.

## 8. Compile and package the papers

Use a TeX installation with IEEEtran, PGFPlots and TikZ. All plots and the architecture diagram are inline.

- In `submission_ieee/`, run `pdflatex -halt-on-error main.tex` three times, and `pdflatex -halt-on-error supplement.tex` three times.
- In `submission_arxiv/`, run `pdflatex -halt-on-error main.tex` three times. This includes `supplement_body.tex`.

Compiler outputs are `main.pdf` and `supplement.pdf`; the named release PDFs are the checked builds. Changes to sources or compiler require checking the new PDF and updating its build record.

From the repository root:

```sh
python tools/package_release.py --sources-only
python tools/package_release.py
python tools/package_release.py --check
```

These rebuild upload ZIPs, create the full archive and check packaged hashes. Packaging does not rerun training or certify a newly compiled PDF.
