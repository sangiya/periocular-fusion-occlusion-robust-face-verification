# Datasets

Keep image files outside the repository. The training and testing code expects this layout under a common working directory:

```text
data_plan/
  publication_release/
  data/
    ROF/images/{masked,neutral,sunglasses}/...
    ROF/ROF/<condition>/*.pkl
    mfr2/<identity>/*.png
    mfr2/pairs.txt
    mfr2/mfr2_labels.txt
    RMFRD/AFDB_face_dataset/<identity>/...
    RMFRD/AFDB_masked_face_dataset/<identity>/...
  work/
    periocular_person_disjoint/
    mfr2_periocular/
    rmfrd_periocular/
```

## Download sources

**ROF:** [RealWorldOccludedFaces](https://github.com/ekremerakin/RealWorldOccludedFaces). Follow the repository's acquisition instructions. It provides annotations and download/cropping code, not a complete archive of the JPEG crops used here. Some external URLs may no longer work. A new download cannot be assumed to reproduce the local collection byte for byte.

**MFR2:** [MaskTheFace maintainer page](https://sites.google.com/view/masktheface/mfr2-dataset). Use the dataset download linked on that page. The checked archive contained 269 RGB images, all 160 by 160 pixels, plus `pairs.txt` and `mfr2_labels.txt`. All 271 local files matched the archive by SHA-256. The archive hash was `e99205a612d2a30ad1d7d996182776c3bb204d6cea3b739839ad9f8d8193f2bf`.

**RMFRD copy used here:** [Kaggle masked-facerecognition](https://www.kaggle.com/datasets/muhammeddalkran/masked-facerecognition), version 4. Use the page's Download action. The `/code` address is the notebook tab of the same dataset. Flatten the duplicated outer AFDB folder level when extracting, to obtain the layout above. The checked copy contained 91,867 images: 90,468 in the unmasked folder and 1,399 in the masked folder. Every normalized filename, uncompressed size and ZIP CRC32 matched the archive directory. CRC32 is not a cryptographic SHA-256 comparison. Original dataset attribution is also given in the [RMFRD maintainer repository](https://github.com/X-zhangyang/Real-World-Masked-Face-Dataset).

## Source comparisons

The direct comparison on 29 November 2026 used actual archive entries and repository annotations, rather than counts quoted in papers.

- ROF: all 437 annotation files matched upstream Git blobs. The local collection had 7,751 crop files, including 56 empty files. None of the empty files occurs in the final 6,171-image manifest. Matching annotations does not certify every reconstructed JPEG or source URL.
- MFR2: all 271 files matched by SHA-256, with no missing or extra files.
- RMFRD: all 91,867 files matched names, sizes and CRC32 values, with no missing or extra files after folder normalization.

See [the comparison record](evidence/DIRECT_SOURCE_FILE_COMPARISON.txt) and the accompanying JSON files in `evidence/`. Source-image dimensions vary in ROF and RMFRD. DINOv2 uses 224-by-224 inputs and SFace uses 112-by-112 inputs; these are separate from downloaded image sizes.

## Frozen inputs

Use `manifests/cpu_followup/training_manifest.csv` for the final ROF experiment, the six ROF pair lists in that directory, and the two external protocols in `manifests/cleaned/`: `mfr2_official_complete_pairs.csv` and `rmfrd_pairs.csv`. Earlier manifests explain exclusions; they must not replace the final protocols.

The raw RMFRD inventory has 91,849 rows and is not a complete index of the 91,867 downloaded files. Its condition column is not a validated mask label. The separate crop and pair manifests define the evaluated subset. The final protocol excludes known exact-content conflicts; remaining semantic labels are not independently certified.

Public download availability does not establish consent or redistribution rights. This release does not include face images or grant image rights. No ethics committee reviewed this project. Complete image-use permissions and individual consent could not be established from available records. Obtain any required permissions before acquiring, reusing or sharing the images.
