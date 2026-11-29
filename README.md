# Regional Complementarity and Learned Weighting for Occluded Face Verification

Research by Sangiya Pararajasingham, Independent Researcher, Sri Lanka.

This study compares five DINOv2 configurations: frozen whole-face features with a learned projection, whole-face LoRA, periocular LoRA, fixed fusion and learned fusion. Each configuration was trained on CPU with seeds 7, 42 and 123 for five epochs. ROF is used for training and in-domain evaluation; retained MFR2 pairs and an exploratory RMFRD protocol provide cross-dataset tests.

## Files

| Location | Contents |
| --- | --- |
| `reproduction/research_completion_2026-11-02/` | Executed CPU training and testing code, runtime, experiment settings and recovery tests |
| `code/` | Data preparation, evaluation, plotting and result checks |
| `manifests/` | Image paths, identities, splits, hashes, pair lists and exclusions |
| `results/cpu_clean/` | Training progress, evaluation reports, raw scores and three-seed summaries |
| `results/sface/`, `results/shared_crop_sface/` | Aligned and shared-crop SFace tests |
| `results/strengthening/` | Masked-identity sensitivity results |
| `evidence/` | Dataset-source comparisons, build records and test evidence |
| `submission_ieee/`, `submission_arxiv/` | Final PDFs and LaTeX sources, including inline figures |
| `configs/` | Recorded packages and settings |

## Check the saved results

From this folder:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
python run_seed_sweep.py --status
```

The final trainer is `reproduction/research_completion_2026-11-02/train_cpu.py`; its evaluator is `evaluate_cpu.py` in the same directory.

These checks use Python only. They recompute stored-score metrics, compare tables, and check source and protocol hashes. They do not load images, repeat neural inference or require a GPU.

The complete process is in [RUNNING.md](RUNNING.md): environment setup, data preparation, CPU training, testing, recovery and figures. [DATASETS.md](DATASETS.md) gives download sources, folder layout and source-file comparisons. [ENVIRONMENT.md](ENVIRONMENT.md) records the completed experiment's settings.

## Manuscripts

- IEEE: [paper](submission_ieee/IEEE_TBIOM_Paper.pdf), [supplement](submission_ieee/IEEE_TBIOM_Supplement.pdf), [main source ZIP](submission_ieee/IEEE_TBIOM_Source.zip), [supplement source ZIP](submission_ieee/IEEE_TBIOM_Supplement_Source.zip).
- arXiv: [combined PDF](submission_arxiv/arXiv_Preprint.pdf), [source ZIP](submission_arxiv/arXiv_Source.zip).

Compile with pdfLaTeX. The plots and architecture are inside the LaTeX sources; no separate figure upload is needed.

## Data and scope

The final ROF manifest contains 6,171 images: 4,405 training, 844 validation and 922 test images, with disjoint ROF identities. External testing retains 802 MFR2 pairs and 21,798 exploratory RMFRD pairs. These are evaluation counts, not downloaded-dataset sizes.

Source face images, pretrained weights and trained checkpoints are excluded. Dataset access and image-use permissions must be established separately. No ethics committee reviewed this project, and no formal approval or exemption is claimed. Complete image-use permissions and individual consent records could not be verified.

Masked ROF testing includes nine identities. RMFRD is exploratory. SFace and DINOv2 differ in training and preprocessing. Unknown aliases, semantic-label errors and pretraining overlap remain possible. The results do not establish universal robustness or state-of-the-art performance.

See [LICENSE](LICENSE), [code/LICENSE](code/LICENSE) and [CITATION.cff](CITATION.cff) for software licensing and citation. Software licences do not grant image or model rights.
