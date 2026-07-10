"""Download 5 well-documented Hugging Face model cards and save them as
software artefacts. These substitute into the 25-artefact mix to reduce
the synthetic-ness of the corpus.

Picks span the AI Act risk surface:
  1. microsoft/Phi-3-mini-4k-instruct      — general-purpose LM (GPAI under AIA)
  2. google/vit-base-patch16-224           — image classifier (potential biometric use)
  3. openai/whisper-large-v3               — ASR (education / accessibility uses)
  4. stabilityai/stable-diffusion-2-1      — generative image (limited risk: transparency)
  5. sentence-transformers/all-MiniLM-L6-v2 — sentence embeddings (search, common dependency)
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evaluation.config import SOFTWARE_ARTEFACTS_DIR

MODELS: list[tuple[str, str]] = [
    ("microsoft/Phi-3-mini-4k-instruct",         "hf_phi3_mini"),
    ("google/vit-base-patch16-224",              "hf_vit_base"),
    ("openai/whisper-large-v3",                  "hf_whisper_large_v3"),
    ("CompVis/stable-diffusion-v1-4",            "hf_stable_diffusion_v1_4"),
    ("sentence-transformers/all-MiniLM-L6-v2",   "hf_all_minilm_l6_v2"),
]


def main() -> int:
    from huggingface_hub import hf_hub_download
    SOFTWARE_ARTEFACTS_DIR.mkdir(parents=True, exist_ok=True)
    for repo_id, basename in MODELS:
        out = SOFTWARE_ARTEFACTS_DIR / f"{basename}.md"
        if out.exists() and out.stat().st_size > 1000:
            print(f"SKIP {basename} ({out.stat().st_size:,} bytes)")
            continue
        try:
            path = hf_hub_download(repo_id=repo_id, filename="README.md",
                                   repo_type="model")
            body = Path(path).read_text(encoding="utf-8", errors="replace")
            header = (
                f"---\n"
                f"artefact_type: hf_model_card\n"
                f"source: huggingface\n"
                f"hf_repo_id: {repo_id}\n"
                f"---\n\n"
            )
            out.write_text(header + body)
            print(f"OK   {basename} ({len(body):,} bytes from {repo_id})")
        except Exception as e:
            print(f"FAIL {basename}: {e}")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
