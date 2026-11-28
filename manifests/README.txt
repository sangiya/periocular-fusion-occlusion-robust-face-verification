FROZEN MANIFESTS AND PROVENANCE

Current experiment:
  cpu_followup/training_manifest.csv       Final 6,171-row ROF manifest
  cpu_followup/val_*_pairs.csv             Three ROF validation protocols
  cpu_followup/test_*_pairs.csv            Three ROF test protocols
  cleaned/mfr2_official_complete_pairs.csv Retained 802-pair external protocol
  cleaned/rmfrd_pairs.csv                  Retained 21,798-pair exploratory protocol

The CPU experiment plan is the frozen input record created before training.
Its status was not rewritten after completion. Final completion is established
by results/cpu_clean/ training and evaluation records.

The top-level manifests and remaining cleaned/ files document source inputs,
content conflicts, identity overlap and exclusions. They are provenance inputs,
not alternative final training or test protocols. Recorded hashes and protocol
construction scripts refer to these paths; do not replace them with final rows.

reproduction/research_completion_2026-11-02/experiment/ intentionally retains
the same frozen CPU inputs at the relative paths used by the executed trainer.
The duplicate copies preserve the original execution layout and signed hashes.

Dataset images are not included. Obtain the necessary permissions and inputs
before attempting image preprocessing, training or inference.
