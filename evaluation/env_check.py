"""Verify the runtime environment before any phase that costs money or
takes wall-clock time. Run via `python -m evaluation.env_check`."""
from __future__ import annotations

import importlib
import os
import sys

# Side-effect import: loads .env at repo root into os.environ.
from evaluation import config  # noqa: F401

REQUIRED = [
    "anthropic",
    "chromadb",
    "sentence_transformers",
    "rank_bm25",
    "langgraph",
    "ragas",
    "sklearn",
    "pydantic",
    "transformers",
    "torch",
    "bs4",
    "tenacity",
]


def main() -> int:
    failures: list[str] = []

    if not os.environ.get("ANTHROPIC_API_KEY"):
        failures.append("ANTHROPIC_API_KEY not set")

    for mod in REQUIRED:
        try:
            importlib.import_module(mod)
        except Exception as e:
            failures.append(f"import {mod}: {e}")

    if failures:
        print("ENV CHECK FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("ENV CHECK OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
