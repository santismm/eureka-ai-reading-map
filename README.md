# EUREKA — AI Reading Map

[![CI](https://github.com/santismm/eureka-ai-reading-map/actions/workflows/ci.yml/badge.svg)](https://github.com/santismm/eureka-ai-reading-map/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)

> A curated, topic-organized AI reading map — my own published pieces plus the foundational papers and frameworks worth reading alongside them.

![Architecture](docs/architecture.png)

## What this is

A single, browsable **reading map** for applied AI, generated from structured data.
It has two layers:

- **Originals** — my own published articles, talks and podcasts under the
  brand **EUREKA — AI & Tech for Business** (`data/readings.yaml`).
- **Foundations** — a small, curated set of foundational papers, frameworks and
  regulations worth reading alongside them, grouped by theme (`data/foundations.yaml`).

A small generator (`reading_map`) turns that data into
[`READING-MAP.md`](READING-MAP.md) — organized **by topic** — and a compact
SVG topic graph. It is intentionally a *curated-knowledge* repo: the value is
in the curation and the structure, not in heavy runtime code.

## Why it matters

The hard part of staying current in AI is not finding content — it is
**organizing** it so a team can navigate it. A reading list in a doc rots; a map
generated from structured data stays consistent, is diffable in pull requests,
and renders the same way every time. This repo treats a reading list as a
build artifact: edit the YAML, run one command, commit the rendered map.

## Architecture

```
data/readings.yaml      \
                          ->  reading_map  ->  READING-MAP.md  +  topic map (SVG)
data/foundations.yaml   /     (model · render · cli)
```

- **`model.py`** — dataclasses (`Reading`, `Foundation`, `ReadingMap`) and
  loaders that validate the YAML with `yaml.safe_load`.
- **`render.py`** — renders the full map to Markdown (grouped by topic, with
  originals and foundations in clearly separated sections) and a compact SVG
  topic graph (topics as nodes sized by count).
- **`cli.py`** — `readingmap build | topics | demo`.

## Demo / screenshots

![Demo](docs/demo.png)

The generated, browsable map lives at **[READING-MAP.md](READING-MAP.md)**.

Real output of `readingmap topics`:

```text
Topics (13) — originals per topic:

  Generative AI            5  #####
  Business Strategy        4  ####
  Foundation Models        4  ####
  Conversational AI        3  ###
  Agentic AI               2  ##
  Research                 2  ##
  AI Strategy              1  #
  Cognitive Architecture   1  #
  Customer Experience      1  #
  Engineering              1  #
  Policy                   1  #
  Productivity             1  #
  Vibe Coding              1  #

Total originals: 11 · Foundational references: 10
```

## How to run

```bash
git clone https://github.com/santismm/eureka-ai-reading-map.git
cd eureka-ai-reading-map

python3 -m venv .venv
source .venv/bin/activate

pip install -e ".[dev]"

readingmap build      # writes READING-MAP.md to the repo root
readingmap topics     # list topics with counts
readingmap demo       # short summary

pytest                # run the test suite
```

## Business use case

Leaders and teams use a curated map to **onboard and align** on AI quickly:

- A new joiner gets a single, ordered entry point instead of a scattered
  bookmark folder.
- A team aligns on shared vocabulary by browsing the same topic structure
  (Agentic AI, RAG, Foundation Models, Responsible AI, and so on).
- A leader pairs an opinionated take (an *original*) with the *foundation* it
  rests on, so a recommendation comes with its evidence.
- Because it is generated from data, the map can be reviewed and updated in a
  pull request like any other artifact.

## Responsible AI considerations

- **Curation bias.** This is a curated, opinionated selection — not an
  exhaustive or neutral survey. Inclusion reflects one practitioner's judgment.
- **Recency.** AI moves fast; entries carry dates so readers can weigh how
  current a piece is. The map is a snapshot, not a live feed.
- **Point to original sources.** Foundational references link to the canonical
  source (arXiv abstract, NIST, EUR-Lex). Always read the primary source rather
  than relying on a summary.
- **No fabrication.** Every entry is a real, verifiable item; nothing here is
  generated or invented.

## Limitations

- The selection is small and personal by design — coverage is deliberately not
  comprehensive.
- Topics are assigned by hand in the YAML, so grouping reflects the author's
  taxonomy.
- The generator validates structure (required fields, unique ids, valid kinds)
  but does not check that external links are live.

## Roadmap

- [ ] Add a "last reviewed" date per entry to surface staleness.
- [ ] Optional link-liveness check in CI.
- [ ] Per-topic short blurbs explaining why each topic matters.
- [ ] Export the topic graph as an interactive HTML page.
- [ ] Group originals by year as an alternate view.

## License

Apache-2.0 — see [LICENSE](LICENSE).

## Disclaimer

Opinions are my own. No confidential client or employer information is shared here.
