"""EUREKA — AI Reading Map.

A curated, topic-organized reading map: Santiago Santa María Morales's own
published pieces plus foundational papers, frameworks and regulations,
generated from structured YAML data.
"""

from __future__ import annotations

from .model import (
    Foundation,
    FoundationTheme,
    Reading,
    ReadingMap,
    load_foundations,
    load_map,
    load_readings,
)
from .render import PALETTE, render_markdown, render_topic_svg

__version__ = "0.1.0"

__all__ = [
    "Foundation",
    "FoundationTheme",
    "Reading",
    "ReadingMap",
    "load_foundations",
    "load_map",
    "load_readings",
    "render_markdown",
    "render_topic_svg",
    "PALETTE",
    "__version__",
]
