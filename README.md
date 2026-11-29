# Regional Complementarity and Learned Weighting for Occluded Face Verification

Code and recorded results for whole-face and periocular verification with DINOv2 and LoRA.

## Contents

- `code/`: preprocessing, evaluation, plotting and result verification.
- `reproduction/`: the executed CPU trainer, evaluator and recovery code.
- `configs/` and `manifests/`: environment records, training inputs and frozen pair protocols.
- `results/`: archived scores, training records, summaries, controls and CSV result tables.

The experiment contains 15 CPU training runs: five configurations, three seeds (7, 42, 123), five epochs each. ROF uses identity-disjoint splits. External evaluation retains 802 MFR2 pairs after a known training-name exclusion and 21,798 exploratory RMFRD pairs after exact-content exclusions.

## Check the results

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
```

Verification uses Python's standard library and archived scores; no GPU, images or model checkpoints are needed. It checks metrics, calibration, protocol/source hashes, seed summaries, sensitivity results and the numerical CSV tables. It does not repeat training or inference, or check manuscript wording, references or PDF layout.

For training, follow [the reproduction guide](WINDOWS_REPRODUCTION_GUIDE.md) and [environment details](ENVIRONMENT.md). To regenerate the plots, run `python code/regenerate_completed_assets.py` with NumPy and Matplotlib installed. Plots are written to `results/figures/`.

Source images, pretrained weights and trained checkpoint binaries are excluded. Dataset access, consent and complete image-use permissions have not been established by the available records. The small masked cohort, preprocessing differences and uncertain external identities limit generalisation; RMFRD is exploratory.

Use [CITATION.cff](CITATION.cff) for citation metadata. Software licensing is in [code/LICENSE](code/LICENSE); see also [LICENSE](LICENSE). These licences do not grant rights to third-party images or model weights.
