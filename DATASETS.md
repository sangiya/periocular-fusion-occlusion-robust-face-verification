# Data

Original and generated data should not be stored in the code area. Training and test code is structured as follows:

```text
data_plan/
  publication_release/
  data/
    ROF/images/{masked,neutral,sunglasses}/...
    ROF/ROF/.pkl
    mfr2/.png
    mfr2/pairs.txt
    mfr2/mfr2_labels.txt
    RMFRD/AFDB_face_dataset//...
    RMFRD/AFDB_masked_face_dataset//...
  work/
    periocular_person_disjoint/
    mfr2_periocular/
    rmfrd_periocular/
```

## Sources

### ROF

See the data collection guidance in the source area. Alongside code for retrieving and cutting, source metadata is also provided. Unfortunately neither retrieved nor cut JPEGs are saved. External links may no longer be active. It can therefore not always be assumed that re-retrieval will yield a byte-wise identical source data set to the current one.

### MFR2

Information about the data is on the MaskTheFace source page. Data can then be retrieved using the data set link. Inside the data .ZIP file there were 269 160x160 RGB images, plus the pairs.txt and mfr2_labels.txt files. All 271 local files were verified to correspond to those in the .ZIP file using SHA-256. The .ZIP file hash was e99205a612d2a30ad1d7d996182776c3bb204d6cea3b739839ad9f8d8193f2bf.

### RMFRD

On Kaggle, visit the masked-facerecognition source (version 4). Click on ‘Download’. Note that /code points to the notebook tab for this data set. Post-decompression, merge the duplicate top-level AFDB folder, ensuring all sub-folders containing images are retained so that the above data structure is achieved. The .ZIP file included 91,867 images: 90,468 non-masked and 1,399 masked. Standardised names, decompressed file sizes and CRC32 checksums for all local files corresponded to those of the .ZIP file. Unlike SHA-256, the CRC32 checksum is a .ZIP specific verification mechanism. Further original source information relating to RMFRD can be viewed on the source page of the data set’s maintainer.

## Comparison

Comparisons were conducted on 29th November 2026. Real archive and source metadata was analysed, not statistical information from literature.

### ROF

Whilst all 437 source metadata files were verified to correspond to upstream Git blob hashes, there were 7,751 local cut images. Of these, 56 were blank. None of the blank files are listed in the final manifest which includes 6,171 images. Even where source metadata is verified, this does not guarantee that all locally regenerated JPEGs are of authentic and accurate origin.

### MFR2

All 271 files were verified to correspond to each other using SHA-256. No surplus or absent files existed.

### RMFRD

As with MFR2, all 91,867 files were verified to correspond to those in the .ZIP file, again using name, decompressed file size and CRC32 checksum. Again, there were no surplus or absent files post-data structure standardisation.

See [this comparison log]\(evidence/DIRECT_SOURCE_FILE_COMPARISON.txt) along with pertinent JSON files in evidence/. Furthermore, there are differing image resolutions for ROF and RMFRD. Both DINOv2 and SFace take 224x224 and 112x112 inputs respectively. These are distinct from the original source image resolutions.

## Frozen inputs

Final experimental data for ROF is specified in manifests/cpu_followup/training_manifest.csv and six ROF pair verification files, also located in this directory. Two more pair verification files, mfr2_official_complete_pairs.csv and rmfrd_pairs.csv, exist in manifests/cleaned/. Historic manifests provide information as to why certain sources have been omitted. Nonetheless, these must never be used in place of final protocol files.

Whilst the raw RMFRD source list has 91,849 lines, it does not fully list the 91,867 retrieved files. Moreover, the ‘condition’ column does not accurately depict actual source masking metadata. The cut and pair manifests specify which data is analysed. The final pair protocol does not analyse pairs where there is known identical content across different identities. Further semantic identity metadata has not been independently validated.

Although sources may be freely downloadable, this does not necessarily permit or allow their use or re-distribution. Neither are facial images provided and no image use licence is given. Furthermore, this project was not assessed by an ethics committee. Full image use licences and personal consents could not be determined from the available information. Always check and acquire appropriate permissions for image retrieval, use and/or re-distribution.
