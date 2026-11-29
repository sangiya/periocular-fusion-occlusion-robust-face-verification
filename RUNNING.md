# Execution

Folders for ‘publication_release’, ‘data’ and ‘work’ need to be present and new checkouts should be used to ensure outputs are static.

## 1. Verification

In folder ‘publication_release/’ execute:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
python run_seed_sweep.py --status
```

Only base python packages are used. There is no re-training and/or re-inference. Being able to verify outputs does not imply data availability.

## 2. Training

```text
data_plan/
  publication_release/
  research_completion_2026-11-02/
  data/
  work/
```

Place code to execute in the above-level folder. In PowerShell in folder ‘data_plan/’:

```powershell
Copy-Item -LiteralPath publication_release/reproduction/research_completion_2026-11-02 -Destination research_completion_2026-11-02 -Recurse
```

Or, for Linux/macOS:

```sh
cp -R publication_release/reproduction/research_completion_2026-11-02 research_completion_2026-11-02
```

Ensure that the destination is distinct. As before, scripts should also be kept in ‘experiment/’ and ‘cpu_runs/runtime/’. No connection should be made to previous training. Whereas the reproduced output has runtime code, it does not contain model checkpoints, or cache and temporary files. Both the trainer and runtime keep a record of their source code bytes.

## 3. Environment and DINOv2 cache

Windows, Python 3.11 and CPU PyTorch were used for completion. Within ‘data_plan/’:

```sh
python -m venv .venv
```

Use .venv\Scripts\Activate.ps1 (PowerShell) or .venv/bin/activate (POSIX shell) to initiate this. Then execute:

```sh
python -m pip install -r publication_release/configs/requirements-cpu-completed.txt
python -m pip check
```

Software versions are specified at a particular point in time. There are no assurances that packages will be both available and suitable for alternative environments. Appropriate CPU PyTorch should be chosen and any changes made for the new execution noted. Additional environmental details are detailed in ENVIRONMENT.md.

Training is conducted in offline mode. Online, the trainer’s pre-trained model is cached under the same user account and cache as for subsequent training:

```sh
python -c "from transformers import AutoModel; AutoModel.from_pretrained('facebook/dinov2-base')"
```

Verify that neither the HF_HUB_OFFLINE nor TRANSFORMERS_OFFLINE environment variables are active in the current shell. Moreover, these pertain to different models.

## 4. Data and results checking

See DATASETS.md. Data should be deposited in ‘data_plan/data/'. Previous periocular crop data may also be re-introduced in ‘data_plan/work/'. Again in ‘data_plan/’:

```sh
python publication_release/tools/prepare_inputs.py --data-root . --report input_check.json
```

This checks data, and confirms essential data and periocular crop hash existence. Data containing training crops but without a periocular crop hash is separately investigated. Having data does not necessarily mean original bytes have been retained.

To generate periocular crops at the exact positions detailed in terminal manifests:

```sh
python publication_release/tools/prepare_inputs.py --data-root . --create-crops --report crop_preparation.json
```

MediaPipe is used for periocular cropping. Parameters are a 0.20 padding and 224 pixels. Current periocular crops and manifests are retained. Hashes are checked and where data, detection and/or hashes are missing, warnings are issued. Pay attention to discrepancies and do not substitute general facial data for failed periocular data. Variance between source, MediaPipe and/or JPEG data may prevent perfect reproducibility.

Code to generate periocular crops is in code/generate_periocular_mediapipe.py. Although default padding is 0.35, 0.20 was used for experimentation. This script should be used when periocular crop positions are fixed. Should the manifest order change then so too would file names and data importance.

## 5. CPU training and evaluation

In ‘data_plan/’:

```sh
python -u research_completion_2026-11-02/run_cpu_sweep.py
```

The coordinator trains and evaluates three seeds (7, 42 and 123) in five settings. Run parameters are 5 epochs, batch size 16, 8 CPU threads, and trainer: AdamW with a learning rate of 0.0001 and a weight decay of 0.0001. There is no batch-count limit; the batch size is 16.

For individual model training and evaluation:

```sh
python -u research_completion_2026-11-02/train_cpu.py --seed 42 --variant gated_fusion --threads 8
```
```sh
python -u research_completion_2026-11-02/evaluate_cpu.py --seed 42 --variant gated_fusion --threads 8
```

Options for --variant are frozen_whole, whole_lora, peri_lora, fixed_fusion and gated_fusion. Only one coordinator should be run at a time. Process blocking was designed for Windows. Equal training performance across platforms cannot be assured due to the incompatibility of score checking via transferable files.

New checkpoints are saved to research_completion_2026-11-02/cpu_runs/checkpoints/. Evaluation results are saved to cpu_runs/evaluation/. Logs are also saved to cpu_runs/logs/. These are separate from publication_release/results/cpu_clean/. Published results must not be mistaken for new run outputs.

## 6. Monitoring and resuming

After the initial creation of a coordinator status file:

```sh
python research_completion_2026-11-02/status_cpu.py
```

Issue the original coordinator command to resume a suitable mid-way run. Checkpoints contain model, optimiser, shuffling, batch and random state. They are roughly created every 10 minutes and on moving between epochs. Any missed batches are re-run. An alternate resuming signature results in an error.

Runs can be paused and stopped. The computer must stay on and functioning. Overall times incorporate pauses.

Even without training, post-run results and resuming checks can be made from the repository root using already installed dependencies:

```sh
python -m unittest discover -s reproduction/research_completion_2026-11-02 -p "test_cpu_*.py" -v
```

Scripts check evaluation boundaries, data, bootstrapping and resuming of both optimiser and random states. No DINOv2 model is initialised or trained.

## 7. Investigation, controls and representation

After new evaluation, within ‘data_plan/’:

```sh
python research_completion_2026-11-02/summarize_cpu_results.py
```

This investigates new reports and builds summary and comparative information about the new run in the cpu_runs/ folder. Confirm run and model numbers. Parallel SFace is controlled by research_completion_2026-11-02/run_sface_baseline.py. It is expected that ‘models/' inside this folder contains ‘models/sface.onnx’ and ‘models/yunet.onnx’. The OpenCV Zoo SFace model (face_recognition_sface_2021dec.onnx) and YuNet detector (face_detection_yunet_2023mar.onnx) should be renamed to sface.onnx and yunet.onnx respectively. Compare the hashes of these files with those in results/sface/BASELINE_REPORT.json. Common crop controls are performed via `python code/evaluate_shared_crop_sface.py --data-root <data_plan> --model <sface.onnx>` using an active repository. As with data, different data preparation approaches are taken. Shared crop scripts save data to an active repository’s results folder.

With an active ‘publication_release/’ checkout:

```sh
python code/analyze_masked_identity_sensitivity.py
```
```sh
python code/regenerate_completed_assets.py
```

These re-produce masked identity sensitivity and five representations based on saved outputs from this checkout. Before investigating new run results, its outputs should be organised in a similar manner to existing results. New and historic scores should not be combined.

Manifests and non-manifests are stored in the ‘manifests/’ folder. From the running code, ‘prepare_experiment.py’ analyses the present list of images, near-duplicates and existing annotation structure to infer how ROF data has been pre-processed. It was deliberately decided to omit verified images. Updated near-duplicate lists must be examined. Whilst pre-processing occurs in one specific area only as it generates files for the ‘experiment/’ folder, there is no requirement to again pre-process data for training. Training can instead immediately access and utilise given frozen manifests and procedures.

PDFs containing visualisations are in submission_ieee/. Hard copies also contain visualisations.

