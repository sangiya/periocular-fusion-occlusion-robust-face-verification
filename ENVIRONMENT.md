# Recorded execution environment

The experiment completed on CPU on 15 November 2026. This involved Windows, Python 3.11, PyTorch 2.14.0+cpu (with 8 torch threads), determinism and offline ‘DINOv2-base’ caching. Original configuration information is preserved in configs/. Executed code and execution metadata can be found in reproduction/research_completion_2026-11-02/.

All 15 models were trained for 5 epochs. They had a batch size of 16 and were optimised using AdamW (learning rate 1e-4, weight decay 1e-4). Sampling was random with replacement. There were 4,405 samples and 276 batches per epoch. LoRA uses rank 8, alpha 16 and dropout 0.1, applied to the query, key and value projections. The constant auxiliary input vector is always [1,0,0,1]. Training comprises a 128 class classification head of 98,432 parameters – this is not included in the model parameters summary.

There are 4,405, 844 and 922 training, validation and test items. Known duplicate and conflicting items have been removed. Both occurrences of a previously identified cross-split approximate duplicate image have also been removed. Results are associated with checkpoint, executed-source and protocol hashes. Neither data-sets nor checkpoints are saved in Git. 

