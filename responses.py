"""Plain-text response pool loader for Bop bot."""

import random
from pathlib import Path


def load_pool(filepath: str | Path) -> list[str]:
    """Load one response per line. Blank lines and lines starting with '#' are skipped."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Response pool not found: {filepath}")
    text = path.read_text(encoding="utf-8-sig")
    lines = (line.strip() for line in text.splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def get_random(pool: list[str]) -> str | None:
    """Return a random item from a pool, or None if empty."""
    if not pool:
        return None
    return random.choice(pool)


def pick_response(
    pool: list[str], fallback: list[str], rng: random.Random | None = None
) -> str | None:
    """Pick from pool, or from fallback if pool is empty. None if both are empty."""
    source = pool or fallback
    if not source:
        return None
    return (rng or random).choice(source)
