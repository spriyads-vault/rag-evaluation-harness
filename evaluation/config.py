"""Central configuration for the harness. Values here are read by every
phase; they are not user-facing knobs — change them deliberately."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_dotenv() -> None:
    """Load `.env` at repo root into os.environ if present. Minimal parser —
    no quoting tricks, no interpolation."""
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv()

# Paths
CORPUS_DIR = ROOT / "corpus"
REGULATORY_DIR = CORPUS_DIR / "regulatory"
REGULATORY_RAW_DIR = REGULATORY_DIR / "raw"
SOFTWARE_ARTEFACTS_DIR = CORPUS_DIR / "software_artefacts"
CHROMA_DIR = ROOT / "chroma_db"
REGISTRY_DB = ROOT / "corpus_metadata.sqlite"
PROBES_PATH = ROOT / "probes.jsonl"
CRITIC_EVAL_PATH = ROOT / "critic_eval_chunks.jsonl"
RUNS_DIR = ROOT / "runs"
RESULTS_DIR = ROOT / "results"
HUMAN_REVIEW_DIR = ROOT / "human_review"

# Models
EMBED_MODEL = "BAAI/bge-large-en-v1.5"
NLI_MODEL = "cross-encoder/nli-deberta-v3-base"

# Claude model IDs (per the master prompt)
GENERATOR_HEAVY = "claude-opus-4-7"        # System E formatting agent
GENERATOR_LIGHT = "claude-haiku-4-5"       # Baselines + RAGAS judge + synthetic artefact gen

# Retrieval
TOP_K = 5
CHROMA_COLLECTION = "regulatory"

# System E loop bounds
LOOP_BOUNDS = (1, 3)

# Cost cap (USD)
HARD_COST_CAP_USD = 75.0

# Concurrency in Phase 4.
# 10 was hitting persistent 429s at the start of the run on a fresh
# account. We drop to 4 which keeps wall-clock reasonable while leaving
# headroom for the SDK's own retry/backoff.
PHASE4_CONCURRENCY = 4

# Randomness
SEED = 20260512


def require_api_key() -> str:
    """Resolve the Anthropic API key from the env. Raises if missing."""
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Export it before running this script:\n"
            "  export ANTHROPIC_API_KEY=sk-ant-..."
        )
    return key
