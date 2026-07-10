"""Headless-Chromium fetcher for EUR-Lex / Cellar documents that are
blocked by the CloudFront WAF challenge. Outputs XHTML per CELEX to
corpus/regulatory/raw/{celex}.html.

Run with: uv run python scripts/fetch_eurlex.py
"""
from __future__ import annotations

import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evaluation.config import REGULATORY_RAW_DIR
from evaluation.regulatory_manifest import MANIFEST

# Use the Cellar content-negotiation pattern that worked once outside the
# WAF. The browser tab loads the HTML rendition directly.
def cellar_url(celex: str) -> str:
    return f"http://publications.europa.eu/resource/celex/{celex}"


async def fetch_one(page, celex: str, out: Path) -> tuple[str, int]:
    # Cellar serves the XHTML rendition when we send Accept: application/xhtml+xml,
    # but Playwright drives a real browser, so it negotiates HTML naturally.
    # We instead use the eur-lex HTML page which the browser can render after
    # solving the WAF challenge.
    url = f"https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:{celex}"
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=60_000)
        # The WAF challenge auto-redirects to the real page when JS executes.
        # Wait for the actual content (article markup or document title).
        try:
            await page.wait_for_selector("p.oj-ti-art, p.oj-doc-ti, div.eli-subdivision", timeout=30_000)
        except Exception:
            # ISO/non-EUR-Lex case or atypical docs — fall through with whatever loaded.
            pass
        html = await page.content()
    except Exception as e:
        return f"FAIL {celex}: {e}", 0
    out.write_text(html, encoding="utf-8")
    return f"OK   {celex}", len(html)


async def main() -> int:
    from playwright.async_api import async_playwright

    REGULATORY_RAW_DIR.mkdir(parents=True, exist_ok=True)

    # Determine which CELEX codes still need fetching.
    targets: list[tuple[str, Path]] = []
    for doc in MANIFEST:
        if doc.eur_lex_celex is None:
            continue
        out = REGULATORY_RAW_DIR / f"{doc.eur_lex_celex}.html"
        if out.exists() and out.stat().st_size > 50_000:
            print(f"SKIP {doc.eur_lex_celex} (already have {out.stat().st_size:,} bytes)")
            continue
        targets.append((doc.eur_lex_celex, out))

    if not targets:
        print("Nothing to fetch.")
        return 0

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="en-GB",
        )
        page = await context.new_page()

        for celex, out in targets:
            msg, n = await fetch_one(page, celex, out)
            print(f"{msg}  ({n:,} bytes)")
            await asyncio.sleep(3)

        await browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
