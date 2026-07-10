"""Non-negotiable invariant: the Critic Agent of System E must NOT make
an LLM call during the supersession verdict. The architectural value of
the system collapses if it does.

We enforce this by patching the Anthropic client's create method to a
fail-loud sentinel before invoking `_critic_verdict_registry_only`."""
from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from systems.agentic import _critic_verdict_registry_only
from systems.base import RetrievedChunk


def _fail_if_called(*args, **kwargs):
    raise AssertionError("Critic agent called the LLM — this violates the "
                         "registry-grounded design property.")


def test_critic_makes_zero_llm_calls():
    chunks = [
        # Repealed: DPD 95/46
        RetrievedChunk(clause_id="EU_DPD_1995_46::0001::Article_1", instrument_id="EU_DPD_1995_46",
                       clause_label="Article 1", text="dummy", score=0.5, metadata={}),
        # In force: GDPR
        RetrievedChunk(clause_id="EU_GDPR_2016_679::0001::Article_1", instrument_id="EU_GDPR_2016_679",
                       clause_label="Article 1", text="dummy", score=0.4, metadata={}),
        # Superseded: AI Act proposal
        RetrievedChunk(clause_id="EU_AIA_PROP_2021::0001::Article_1", instrument_id="EU_AIA_PROP_2021",
                       clause_label="Article 1", text="dummy", score=0.3, metadata={}),
    ]

    # Patch every conceivable LLM entry point so any inadvertent call raises.
    with patch("anthropic.Anthropic", side_effect=_fail_if_called), \
         patch("anthropic.resources.messages.messages.Messages.create",
               side_effect=_fail_if_called):
        result = _critic_verdict_registry_only(chunks)

    rejected = {ch.instrument_id: ch.rejection_reason for ch in result if ch.rejected}
    # DPD and AI Act proposal must be rejected by registry lookup.
    assert "EU_DPD_1995_46" in rejected, f"DPD should be rejected; rejected={rejected}"
    assert "EU_AIA_PROP_2021" in rejected
    # GDPR must NOT be rejected.
    not_rejected_ids = {ch.instrument_id for ch in result if not ch.rejected}
    assert "EU_GDPR_2016_679" in not_rejected_ids


def test_is_temporally_valid_pure_lookup():
    """A second guard: even the underlying registry helper must not import
    or initialise the anthropic SDK lazily."""
    from evaluation.registry import is_temporally_valid, connect
    from evaluation.config import REGISTRY_DB

    with patch("anthropic.Anthropic", side_effect=_fail_if_called):
        with connect(REGISTRY_DB) as conn:
            valid, reason = is_temporally_valid(conn, "EU_GDPR_2016_679")
            assert valid is True
            valid, reason = is_temporally_valid(conn, "EU_DPD_1995_46")
            assert valid is False
            assert "superseded_by" in reason or "repealed" in reason
