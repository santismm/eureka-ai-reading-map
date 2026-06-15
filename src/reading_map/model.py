"""Data model and loaders for the EUREKA AI reading map.

The map has two layers:

* **Originals** — Santiago Santa María Morales's own published pieces
  (``data/readings.yaml``), each modelled as a :class:`Reading`.
* **Foundations** — a small, curated set of foundational references
  (``data/foundations.yaml``), grouped by theme.

Everything is loaded from YAML with :func:`yaml.safe_load`; nothing here
reaches out to the network.
"""

from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

# Repository layout: src/reading_map/model.py -> repo root is parents[2].
_REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = _REPO_ROOT / "data"

VALID_KINDS = ("article", "video", "podcast")


@dataclass(frozen=True)
class Reading:
    """A single original piece authored by Santiago."""

    id: str
    title: str
    date: str
    kind: str
    topics: tuple[str, ...]
    host: str
    url: str

    @classmethod
    def from_dict(cls, raw: dict) -> "Reading":
        missing = [k for k in ("id", "title", "date", "kind", "topics", "host", "url") if k not in raw]
        if missing:
            raise ValueError(f"reading is missing required field(s): {', '.join(missing)}")
        if raw["kind"] not in VALID_KINDS:
            raise ValueError(f"reading {raw['id']!r} has invalid kind {raw['kind']!r}; expected one of {VALID_KINDS}")
        topics = tuple(raw["topics"])
        if not topics:
            raise ValueError(f"reading {raw['id']!r} must declare at least one topic")
        return cls(
            id=str(raw["id"]),
            title=str(raw["title"]),
            date=str(raw["date"]),
            kind=str(raw["kind"]),
            topics=topics,
            host=str(raw["host"]),
            url=str(raw["url"]),
        )


@dataclass(frozen=True)
class Foundation:
    """A single foundational reference (paper, framework or regulation)."""

    title: str
    source: str
    url: str

    @classmethod
    def from_dict(cls, raw: dict) -> "Foundation":
        missing = [k for k in ("title", "source", "url") if k not in raw]
        if missing:
            raise ValueError(f"foundation is missing required field(s): {', '.join(missing)}")
        return cls(title=str(raw["title"]), source=str(raw["source"]), url=str(raw["url"]))


@dataclass(frozen=True)
class FoundationTheme:
    """A named group of foundational references."""

    theme: str
    items: tuple[Foundation, ...]


@dataclass
class ReadingMap:
    """The full curated map: originals plus foundations."""

    readings: list[Reading] = field(default_factory=list)
    foundations: list[FoundationTheme] = field(default_factory=list)

    # -- aggregates -------------------------------------------------------

    @property
    def foundation_count(self) -> int:
        """Total number of foundational references across all themes."""
        return sum(len(theme.items) for theme in self.foundations)

    def topic_counts(self) -> "OrderedDict[str, int]":
        """Map each topic to the number of originals tagged with it.

        Ordered by count (descending), then alphabetically for ties.
        """
        counts: dict[str, int] = {}
        for reading in self.readings:
            for topic in reading.topics:
                counts[topic] = counts.get(topic, 0) + 1
        ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        return OrderedDict(ordered)

    def by_topic(self) -> "OrderedDict[str, list[Reading]]":
        """Group originals by topic, preserving the topic ordering above."""
        grouped: OrderedDict[str, list[Reading]] = OrderedDict()
        for topic in self.topic_counts():
            grouped[topic] = [r for r in self.readings if topic in r.topics]
        return grouped


def load_readings(path: Path | None = None) -> list[Reading]:
    """Load and validate originals from ``data/readings.yaml``."""
    path = path or (DATA_DIR / "readings.yaml")
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or []
    readings = [Reading.from_dict(item) for item in raw]
    seen: set[str] = set()
    for reading in readings:
        if reading.id in seen:
            raise ValueError(f"duplicate reading id: {reading.id!r}")
        seen.add(reading.id)
    return readings


def load_foundations(path: Path | None = None) -> list[FoundationTheme]:
    """Load and validate foundational references from ``data/foundations.yaml``."""
    path = path or (DATA_DIR / "foundations.yaml")
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or []
    themes: list[FoundationTheme] = []
    for group in raw:
        if "theme" not in group or "items" not in group:
            raise ValueError("each foundation group needs 'theme' and 'items'")
        items = tuple(Foundation.from_dict(it) for it in group["items"])
        themes.append(FoundationTheme(theme=str(group["theme"]), items=items))
    return themes


def load_map(
    readings_path: Path | None = None,
    foundations_path: Path | None = None,
) -> ReadingMap:
    """Load the full reading map from the YAML data files."""
    return ReadingMap(
        readings=load_readings(readings_path),
        foundations=load_foundations(foundations_path),
    )
