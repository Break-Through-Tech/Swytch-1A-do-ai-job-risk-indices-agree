"""Run the documented raw-to-final sequence. Outputs are overwritten in this checkout."""
from pathlib import Path
import subprocess
import sys

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

ROOT = Path(__file__).resolve().parents[1]
STEPS = [
    'cleaning_crosswalk.ipynb', 'task2.ipynb', 'task4.ipynb',
    'task5_onet_prep.ipynb', 'task6_1.ipynb', 'task6_5.ipynb', 'task7.ipynb',
    'task8_eda_ranks.py', 'task9.ipynb', 'task10.ipynb', 'task11.ipynb',
    'task12.ipynb', 'task13_consensus_tiers.py', 'task14_agreement_confidence.py',
    'task15.ipynb', 'task16.ipynb', 'task16_divergence_target.py',
    'task17_grouped_onet_features.py', 'task18_modeling_baseline.py',
    'task19_random_forest.py', 'task20_validation.py',
]


def main():
    (ROOT / 'data/datasets/processed').mkdir(parents=True, exist_ok=True)
    (ROOT / 'figures').mkdir(exist_ok=True)
    for name in STEPS:
        print(f'RUN {name}', flush=True)
        path = ROOT / 'notebooks' / name
        if path.suffix == '.py':
            subprocess.run([sys.executable, str(path)], cwd=ROOT, check=True)
        else:
            notebook = nbformat.read(path, as_version=4)
            # Bind each clean kernel to the invoking Python environment.
            notebook.metadata.kernelspec = {
                'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
            manager = KernelManager(kernel_name='python3')
            manager.kernel_spec.argv = [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}']
            client = NotebookClient(notebook, km=manager, timeout=1800,
                                    resources={'metadata': {'path': str(path.parent)}})
            try:
                client.execute()
            finally:
                manager.shutdown_kernel(now=True)
        print(f'PASS {name}', flush=True)


if __name__ == '__main__':
    main()
