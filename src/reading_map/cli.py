"""Command-line interface for the EUREKA AI reading map.

Subcommands:

* ``readingmap build``  — render READING-MAP.md (to the repo root, or stdout).
* ``readingmap topics`` — list topics with their original counts.
* ``readingmap demo``   — print a short summary of the loaded map.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .model import load_map
from .render import render_markdown

# Repo root: src/reading_map/cli.py -> parents[2].
_REPO_ROOT = Path(__file__).resolve().parents[2]
_DEFAULT_OUTPUT = _REPO_ROOT / "READING-MAP.md"


def _cmd_build(args: argparse.Namespace) -> int:
    rmap = load_map()
    markdown = render_markdown(rmap)
    if args.stdout:
        sys.stdout.write(markdown)
        return 0
    output = Path(args.output) if args.output else _DEFAULT_OUTPUT
    output.write_text(markdown, encoding="utf-8")
    print(f"Wrote {output} ({len(rmap.readings)} originals, "
          f"{rmap.foundation_count} foundations, {len(rmap.topic_counts())} topics).")
    return 0


def _cmd_topics(_args: argparse.Namespace) -> int:
    rmap = load_map()
    counts = rmap.topic_counts()
    width = max((len(t) for t in counts), default=5)
    print(f"Topics ({len(counts)}) — originals per topic:\n")
    for topic, count in counts.items():
        bar = "#" * count
        print(f"  {topic.ljust(width)}  {str(count).rjust(2)}  {bar}")
    print(f"\nTotal originals: {len(rmap.readings)} · "
          f"Foundational references: {rmap.foundation_count}")
    return 0


def _cmd_demo(_args: argparse.Namespace) -> int:
    rmap = load_map()
    print("EUREKA — AI Reading Map (demo)\n")
    print(f"  Originals:    {len(rmap.readings)}")
    print(f"  Foundations:  {rmap.foundation_count} "
          f"across {len(rmap.foundations)} themes")
    print(f"  Topics:       {len(rmap.topic_counts())}\n")
    print("  Top topics:")
    for topic, count in list(rmap.topic_counts().items())[:5]:
        print(f"    - {topic} ({count})")
    print("\n  Run 'readingmap build' to generate READING-MAP.md.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="readingmap",
        description="Curated, topic-organized AI reading map (EUREKA — AI & Tech for Business).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="render READING-MAP.md")
    p_build.add_argument("-o", "--output", help="output path (default: repo root READING-MAP.md)")
    p_build.add_argument("--stdout", action="store_true", help="print Markdown to stdout instead of writing")
    p_build.set_defaults(func=_cmd_build)

    p_topics = sub.add_parser("topics", help="list topics with counts")
    p_topics.set_defaults(func=_cmd_topics)

    p_demo = sub.add_parser("demo", help="print a short summary of the map")
    p_demo.set_defaults(func=_cmd_demo)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
