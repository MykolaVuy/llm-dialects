#!/usr/bin/env python3
"""Entry point. All the work is done by the package in tools/src/app.

    python3 tools/build.py --help
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from app.cli.main import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
