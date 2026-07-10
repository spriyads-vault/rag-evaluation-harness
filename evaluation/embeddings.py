"""Singleton wrapper for the BGE embedding model. First call downloads
weights to the local HuggingFace cache (~1.3 GB)."""
from __future__ import annotations

import threading
from functools import lru_cache

import numpy as np

from evaluation.config import EMBED_MODEL

_lock = threading.Lock()
_model = None


def get_model():
    global _model
    if _model is None:
        with _lock:
            if _model is None:
                # Import lazily so that other modules can import this without
                # paying the cold-start cost.
                from sentence_transformers import SentenceTransformer

                _model = SentenceTransformer(EMBED_MODEL)
    return _model


def embed_texts(texts: list[str], batch_size: int = 32) -> np.ndarray:
    """Return an (N, 1024) float32 array. BGE recommends no special prefix
    for *passages* and the prefix "Represent this sentence for searching
    relevant passages: " for *queries*. We follow that convention; pass
    queries through `embed_query` instead of this function."""
    if not texts:
        return np.zeros((0, 1024), dtype=np.float32)
    model = get_model()
    vec = model.encode(texts, batch_size=batch_size, normalize_embeddings=True,
                       convert_to_numpy=True, show_progress_bar=False)
    return vec.astype(np.float32)


def embed_query(query: str) -> np.ndarray:
    """Embed a single query with the BGE search prefix."""
    model = get_model()
    prefixed = "Represent this sentence for searching relevant passages: " + query
    vec = model.encode([prefixed], normalize_embeddings=True, convert_to_numpy=True,
                       show_progress_bar=False)
    return vec[0].astype(np.float32)
