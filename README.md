# Regional Complementarity and Learned Weighting for Occluded Face Verification

Independent Researcher, Sri Lanka – Sangiya Pararajasingham

Five DINOv2 variants were analysed including a frozen global encoder with learnt projection, global LoRA, periocular LoRA, static and learnt fusion. Systems were trained for 5 epochs on a CPU with seeds of 7, 42 and 123. ROF is utilised for both training and in-domain testing. Retained MFR2 pairs and an exploratory RMFRD approach are applied for cross-dataset testing.

## Files

| Location | Content |
| --- | --- |
| `reproduction/research_completion_2026-11-02/` | Code and information relating to CPU training and testing. Run-time and recovery tests are also present. |
| `code/` | Data preparation, evaluation, plotting and checking. |
| `manifests/` | Lists of image locations, identities and data splits along with hashes and pairings. Exclusions are also present. |
| `results/cpu_clean/` | Information regarding training, evaluation, raw verification scores and a 3-seed summary. |
| `results/sface/` and `results/shared_crop_sface/` | Results from aligned and shared-crop SFace tests. |
| `results/strengthening/` | Information on masked identity sensitivity. |
| `evidence/` | Comparisons of data sources, build information and evaluation data. |
| `submission_ieee/` and `submission_arxiv/` | PDF versions, plus relevant LaTeX source material for manuscripts. Embedded plots are also present. |
| `configs/` | Information about packages and settings. |

## Verify results

In code directory, there exists:

```sh
python code/verify_results.py
python -m unittest discover -s code/tests -v
```

CPU training and testing scripts can be found in `reproduction/research_completion_2026-11-02/train_cpu.py` and `reproduction/research_completion_2026-11-02/evaluate_cpu.py`.

Python is used purely for verification. Data is reanalysed and table, source and protocol hash information is compared. Unlike image and neural network processing, a GPU is not needed for verification.

In-depth information on setting up an experimental environment, data preparation, CPU training and evaluation along with recovery, can be found in [RUNNING.md](RUNNING.md). Further details relating to data sources, directory organisation and source file comparisons are given in [DATASETS.md](DATASETS.md). Experimental environment details are specified in [ENVIRONMENT.md](ENVIRONMENT.md).

## Manuscripts

IEEE: Paper [paper](submission_ieee/IEEE_TBIOM_Paper.pdf), Supplement [supplement](submission_ieee/IEEE_TBIOM_Supplement.pdf), Main Source [ZIP](submission_ieee/IEEE_TBIOM_Source.zip) and Supplement Source [ZIP](submission_ieee/IEEE_TBIOM_Supplement_Source.zip).

arXiv: Preprint [PDF](submission_arxiv/arXiv_Preprint.pdf), Source [ZIP](submission_arxiv/arXiv_Source.zip).

These should be compiled using pdfLaTeX. As plots and system architecture are included in the LaTeX source files, there is no requirement to upload additional figures.

## Data and scope

The final ROF manifest has a total of 6171 images. Of these, 4405 are for training, 844 for validation and 922 for testing. There is no identity crossover between the ROF training, validation and testing data. During out-of-domain testing, 802 MFR2 and 21798 exploratory RMFRD pairs are used. Again, these are evaluation related and not related to the size of datasets downloaded.

No source face images, pre-training weights or trained model checkpoints are supplied. Suitable data and image usage permissions should be independently verified. This project did not undergo ethics committee review, and no formal approval or exemption is claimed. Comprehensive image usage permissions and personal consents could not be verified.

Nine identities were analysed during masked ROF testing. RMFRD is of an exploratory nature. Both SFace and DINOv2 utilise distinct training and data preparation approaches. Furthermore, there may be unknown identity aliases, semantic-label errors and pretraining overlap. Therefore, it is not possible to definitively state that results demonstrate general robustness or highlight state-of-the-art performance.

Licence and citation information is available in LICENSE, code/LICENSE and [CITATION.cff](CITATION.cff). Software licenses do not bestow permissions for images and models.
