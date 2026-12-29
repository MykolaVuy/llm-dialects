"""Run from the root of the repository:

    python3 -m unittest discover -s tools/tests -t tools
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
