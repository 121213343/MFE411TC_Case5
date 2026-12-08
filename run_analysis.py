#!/usr/bin/env python3
"""Command-line entry point for the MFE411TC Case 5 cleaning workflow.

Example:
    python run_analysis.py --data-dir /path/to/data --output-dir ./outputs
"""

from __future__ import annotations

import json

from src.config import Config
from src.pipeline import run


def main() -> None:
    cfg = Config.from_args()
    summary = run(cfg)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
