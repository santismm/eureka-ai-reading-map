"""Tests for the EUREKA AI reading map: data integrity and rendering."""

from __future__ import annotations

import pytest

from reading_map import (
    Reading,
    load_foundations,
    load_map,
    load_readings,
    render_markdown,
    render_topic_svg,
)
from reading_map.model import VALID_KINDS

EXPECTED_ORIGINALS = 11
EXPECTED_FOUNDATIONS = 10


@pytest.fixture(scope="module")
def rmap():
    return load_map()


def test_readings_load_with_expected_count():
    readings = load_readings()
    assert len(readings) == EXPECTED_ORIGINALS
    assert all(isinstance(r, Reading) for r in readings)


def test_every_reading_has_required_fields(rmap):
    for r in rmap.readings:
        assert r.id and r.title and r.date and r.host and r.url
        assert r.kind in VALID_KINDS
        assert len(r.topics) >= 1


def test_no_duplicate_reading_ids(rmap):
    ids = [r.id for r in rmap.readings]
    assert len(ids) == len(set(ids))


def test_all_urls_are_http(rmap):
    for r in rmap.readings:
        assert r.url.startswith("http")


def test_foundations_count_matches(rmap):
    assert rmap.foundation_count == EXPECTED_FOUNDATIONS
    # Spot-check a known, real reference is present and unchanged.
    titles = {item.title for theme in rmap.foundations for item in theme.items}
    assert "Attention Is All You Need" in titles
    assert "ReAct: Synergizing Reasoning and Acting in Language Models" in titles


def test_foundations_load_directly():
    themes = load_foundations()
    assert len(themes) == 4
    assert {t.theme for t in themes} == {
        "Agents",
        "RAG & reasoning",
        "Foundation models",
        "Responsible AI & governance",
    }


def test_topic_grouping_is_correct(rmap):
    grouped = rmap.by_topic()
    counts = rmap.topic_counts()
    # Each group's size equals the count, and members really carry the topic.
    for topic, readings in grouped.items():
        assert len(readings) == counts[topic]
        assert all(topic in r.topics for r in readings)
    # The multi-topic piece appears under each of its topics.
    biz = grouped["Business Strategy"]
    assert any(r.id == "rise-of-agentic-ai" for r in biz)
    agentic = grouped["Agentic AI"]
    assert any(r.id == "rise-of-agentic-ai" for r in agentic)


def test_topic_counts_ordering(rmap):
    values = list(rmap.topic_counts().values())
    assert values == sorted(values, reverse=True)


def test_render_markdown_has_expected_headers(rmap):
    md = render_markdown(rmap)
    assert md.strip()
    assert "# EUREKA — AI Reading Map" in md
    assert "## Originals by topic" in md
    assert "## Foundational references" in md
    # Topic section headers should appear for each topic.
    for topic in rmap.topic_counts():
        assert f"### {topic} (" in md
    # Foundation theme headers should appear.
    assert "### Agents (" in md


def test_render_markdown_links_every_original(rmap):
    md = render_markdown(rmap)
    for r in rmap.readings:
        assert r.url in md


def test_render_topic_svg_is_valid_svg(rmap):
    svg = render_topic_svg(rmap)
    assert svg.startswith("<svg")
    assert svg.rstrip().endswith("</svg>")
    # cairosvg-safe: no unicode arrows.
    for bad in ("→", "✓", "✗"):
        assert bad not in svg


def test_invalid_kind_rejected():
    with pytest.raises(ValueError):
        Reading.from_dict(
            {
                "id": "x",
                "title": "t",
                "date": "2024-01-01",
                "kind": "tweet",
                "topics": ["A"],
                "host": "h",
                "url": "https://example.com",
            }
        )
