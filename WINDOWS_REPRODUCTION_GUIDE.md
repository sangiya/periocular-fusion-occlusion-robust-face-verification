# Windows instructions

Follow [RUNNING.md](RUNNING.md) for the complete process, including PowerShell commands, dataset paths, Python setup, crop preparation, CPU training, testing and checkpoint recovery. Download sources are in [DATASETS.md](DATASETS.md).

To check the saved results from this folder:

```powershell
python code/verify_results.py
python -m unittest discover -s code/tests -v
python run_seed_sweep.py --status
```
