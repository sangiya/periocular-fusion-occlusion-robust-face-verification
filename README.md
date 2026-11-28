# Regional Complementarity and Learned Weighting for Occluded Face Verification

Research by **Sangiya Pararajasingham**, Independent Researcher. [ORCID](https://orcid.org/0009-0005-3407-2154).

This repository contains the current manuscripts, training and evaluation code, frozen protocols, recorded scores and verification tools. Updated 29 November 2026. Journal/arXiv submission and acceptance are not asserted.

## Read the paper

| Version | PDF | Editable source |
| --- | --- | --- |
| IEEE T-BIOM manuscript | [Paper, 10 pages](submission_ieee/IEEE_TBIOM_Paper.pdf) and [Supplement, 3 pages](submission_ieee/IEEE_TBIOM_Supplement.pdf) | [LaTeX](submission_ieee/main.tex), [Supplement LaTeX](submission_ieee/supplement.tex), [Paper Word](submission_ieee/IEEE_TBIOM_Paper.docx), [Supplement Word](submission_ieee/IEEE_TBIOM_Supplement.docx) |
| arXiv preprint version | [Paper with supporting material, 13 pages](submission_arxiv/arXiv_Preprint.pdf) | [LaTeX](submission_arxiv/main.tex), [Supporting material](submission_arxiv/supplement_body.tex) |

The [IEEE main source ZIP](submission_ieee/IEEE_TBIOM_Source.zip) contains only `main.tex` and the unmodified `IEEEtran.cls`: all five graphs are drawn inside the source with PGFPlots. Upload the [supplement PDF](submission_ieee/IEEE_TBIOM_Supplement.pdf) separately; its [source ZIP](submission_ieee/IEEE_TBIOM_Supplement_Source.zip) is also available. The [arXiv source ZIP](submission_arxiv/arXiv_Source.zip) contains `main.tex`, `supplement_body.tex`, and `IEEEtran.cls`; the architecture is drawn inside the supplementary source. Compile with **pdfLaTeX**. The arXiv version appends the same supporting material; IEEE keeps it separate. References are inline. See [the file guide](SUBMISSION_GUIDE.txt).

## Verify the recorded results

From the repository root, with Python 3.10 or newer:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
```

These checks use only the Python standard library. They recompute metrics from archived scores, check protocol/source hashes and calibration, compare manuscript table values, and verify the paired venue sources and source ZIPs. They do not rerun neural inference or establish dataset permissions. Windows and Linux verification runs are configured in [GitHub Actions](.github/workflows/verify-release.yml).

## Code and experiment layout

| Location | Contents |
| --- | --- |
| [Executed training and evaluation sources](reproduction/research_completion_2026-11-02/) | CPU trainer, evaluator, sweep coordinator, runtime snapshots and recovery tests used for the final experiment |
| [Code entry points](code/README_source.md) | Verification, preprocessing, shared-crop SFace, sensitivity analysis and figure generation |
| [Environment](ENVIRONMENT.md) and `configs/` | Recorded software versions and experiment settings |
| [Training reproduction guide](WINDOWS_REPRODUCTION_GUIDE.md) | Required input layout and commands for reproducing the CPU sweep |
| [Manifest guide](manifests/README.txt) | Current training/test protocols and retained input/cleaning provenance |
| `results/cpu_clean/` | Fifteen completed model records, 120 raw-score files, calibration and paired comparisons |
| `results/sface/` and `results/shared_crop_sface/` | Aligned and shared-crop SFace controls, respectively |
| `results/strengthening/` | Masked-identity sensitivity results |
| `document/` | Build bindings, numerical/figure/reference audits and dataset-source evidence |

The experiment uses five configurations and seeds 7, 42 and 123. All 15 models completed five epochs on CPU, with 1,380 optimizer steps each. The final ROF manifest contains 6,171 images: 4,405 training, 844 validation and 922 test. External protocols retain 802 MFR2 pairs and 21,798 exploratory RMFRD pairs. Source face images, pretrained weights and the full trained checkpoints are not included.

To inspect completion without starting training:

```sh
python run_seed_sweep.py --status
```

Reproducing training requires permission to use the images, the recorded crops/paths, pretrained weights and the environment described in the guide. The executed source snapshots and frozen manifests retain their original bytes because result records bind them by SHA-256. Historical input-stage manifests are retained as cleaning evidence; use `manifests/cpu_followup/` for the final training protocol.

## Figures and release verification

```sh
python code/regenerate_completed_assets.py
python tools/audit_current_figures.py
python tools/audit_paired_intervals.py
```

These optional tools require the numerical/plotting dependencies in the recorded environment. Figure/source edits require recompilation and refreshed build bindings. To check packaged file hashes, run `python tools/package_release.py --check`. To rebuild the deterministic research archive, run `python tools/package_release.py`.

## Interpretation and data-use status

The study reports condition-dependent regional complementarity and negative gating findings. The SFace comparisons use different training/preprocessing pipelines; RMFRD remains exploratory. The small masked cohort, semantic-label uncertainty, unknown aliases and pretraining overlap limit generalisation claims.

The author confirms no external funding, no competing interests and no ethics committee review. Complete image-use permissions, participant consent and the applicable ethics-review requirement remain unverified. Public download availability is not treated as permission or consent. See [dataset-source evidence](document/DATASET_SOURCE_TRACE.md) and [the current release status](document/CURRENT_READINESS_RECHECK.md).

## Citation and licences

Use [CITATION.cff](CITATION.cff) to cite the research software and manuscript. Software licensing is recorded in [code/LICENSE](code/LICENSE); the existing data/documentation licence is in [LICENSE](LICENSE). These licences do not grant rights to third-party dataset images or pretrained weights.

Only current paper versions and current result families are kept in the shared tree. The [cleanup record](document/REPOSITORY_CLEANUP.json) documents removal of submission-only administration, superseded editorial records and generated test output. Previous versions remain recoverable through Git history.

The current inline figures can be checked with `python tools/inline_figures.py --check` (NumPy required). Standalone figure PDFs remain reproducibility assets; the main-paper upload does not depend on them. The Word copies were regenerated from the current sources; they use an editable single-column layout, and the IEEE PDF remains authoritative.
