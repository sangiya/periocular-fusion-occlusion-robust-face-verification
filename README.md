# Regional Complementarity and Learned Weighting for Occluded Face Verification

This repository accompanies the paper by Sangiya Pararajasingham. It contains the training and testing code, frozen image and pair manifests, recorded scores, results, figures and supporting evidence.

The experiment compares five DINOv2 configurations across three seeds (7, 42 and 123). All 15 models completed five epochs on CPU. The final ROF manifest has 6,171 images: 4,405 for training, 844 for validation and 922 for testing. ROF identities are disjoint across those splits. External evaluation retains 802 MFR2 pairs and 21,798 exploratory RMFRD pairs after the recorded exclusions.

## Paper and supplementary material

- [IEEE paper](submission_ieee/IEEE_TBIOM_Paper.pdf) and [supplement](submission_ieee/IEEE_TBIOM_Supplement.pdf).
- [IEEE LaTeX package](submission_ieee/IEEE_TBIOM_Source.zip) and [supplementary LaTeX package](submission_ieee/IEEE_TBIOM_Supplement_Source.zip).
- [arXiv version](submission_arxiv/arXiv_Preprint.pdf) and [source package](submission_arxiv/arXiv_Source.zip).

The IEEE paper is 10 pages and its supplement is 3 pages. The arXiv version combines both into 13 pages. All six figures are drawn inside the LaTeX sources, which compile with pdfLaTeX. Current Word copies are also available in `submission_ieee/`; their layout differs from the IEEE PDF.

## Where the files are

| Folder or file | Contents |
| --- | --- |
| `reproduction/research_completion_2026-11-02/` | The CPU trainer, evaluator, sweep coordinator, runtime files and recovery tests used for the completed experiment |
| `code/` | Preprocessing, reference models, evaluation, figure generation and result verification |
| `configs/` and [ENVIRONMENT.md](ENVIRONMENT.md) | Recorded dependencies and training settings |
| `manifests/` | Image paths, identities, hashes, split assignments, pair protocols and exclusions |
| `results/cpu_clean/` | Training progress, evaluation reports, 120 raw-score files and the three-seed summary |
| `results/sface/` and `results/shared_crop_sface/` | Aligned and shared-crop SFace results and image ledgers |
| `results/strengthening/` | The masked-identity sensitivity analysis |
| `document/` | Dataset-source records, test results, numerical checks and manuscript build records |

[RESEARCH_FILES.txt](RESEARCH_FILES.txt) gives the main entry points and explains what each record can establish.

## Check the recorded results

From the repository root, run:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
```

These checks use Python's standard library. They recompute metrics from the saved scores, check calibration and hashes, compare the manuscript tables with the evaluation records, and check the source packages and compiled PDF bindings. They do not run the neural models again. Windows and Linux checks also run through [GitHub Actions](.github/workflows/verify-release.yml).

To inspect the completed training grid without starting another run:

```sh
python run_seed_sweep.py --status
```

For a new training run, follow [WINDOWS_REPRODUCTION_GUIDE.md](WINDOWS_REPRODUCTION_GUIDE.md). Use the executed trainer under `reproduction/`; `code/train.py` is a reference implementation. The executed sources and frozen manifests retain their original bytes because the result records bind their hashes.

## Dataset paths and access

The final training input is `manifests/cpu_followup/training_manifest.csv`. It records the face and periocular paths, identity, split and source-image hash. The evaluation image ledgers record face and crop paths with their hashes. Original source identifiers and the recorded Kaggle paths are described in [DATASET_SOURCE_TRACE.md](document/DATASET_SOURCE_TRACE.md).

Source face images, pretrained weights and trained checkpoint binaries are excluded. Repeating training or inference requires access to those files and the relevant permissions. A complete image-download history, individual consent and complete image-use permissions have not been established from the available records. No ethics committee reviewed this project, and no formal approval or exemption is claimed.

## Interpreting the results

The results describe the recorded protocols and trained models. Only nine identities are present in masked ROF testing. RMFRD is exploratory, and unknown aliases, semantic-label errors and pretraining overlap remain possible. The SFace comparisons use different training and preprocessing pipelines. The sensitivity intervals and high AUC values do not establish population-wide security or universal robustness.

Software licensing is recorded in [code/LICENSE](code/LICENSE); see also [LICENSE](LICENSE). These licences do not grant rights to third-party images or pretrained weights. Citation metadata is in [CITATION.cff](CITATION.cff).
