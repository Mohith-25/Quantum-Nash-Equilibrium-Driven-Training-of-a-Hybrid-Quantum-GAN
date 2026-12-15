"""One end-to-end QNE-GAN run (thin wrapper; same as `qnegan train`).

  python scripts/run_finance.py --set model.generator=classical train.steps=500
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qnegan.pipeline import main  # noqa: E402

if __name__ == "__main__":
    main()
