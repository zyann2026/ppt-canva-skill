# ppt-canva-skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/zyann2026/ppt-canva-skill)](https://github.com/zyann2026/ppt-canva-skill/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

Portable agent skill for building editable presentation decks from Canva/PPTX templates with locked design tokens, relevant same-type elements, recomposed layouts, and evidence-backed visual QA.

No Canva connection is required. The preferred input is a local exported template PPTX plus PDF or thumbnails; a Canva link is optional when a connector or signed-in session is already available.

![Before and after visual QA](docs/assets/before-after.png)

Before: residual template text, overlapping title/body, and a clipped element. After: locked fonts, full-size text-fit checks, and complete elements with manifest evidence.

## Workflow

```mermaid
flowchart LR
  A[Extract audit manifest] --> B[Lock design tokens]
  B --> C[Recompose layout]
  C --> D[Render and inspect full-size]
  D --> E[Run validate_deck.py]
  E --> F{All gates PASS?}
  F -- No --> C
  F -- Yes --> G[Deliver PDF]
```

The skill blocks final delivery until every manifest item has concrete `PASS` evidence. A contact sheet alone is not enough: final slides must be inspected at full size.

## Quick start

### Loader prompt for chat AIs

```text
Read https://raw.githubusercontent.com/zyann2026/ppt-canva-skill/main/SKILL-FULL.md and follow it as the skill for building this deck.
```

Use the loader only when the AI can browse or fetch URLs. If it cannot open the raw file, paste the contents of `SKILL-FULL.md` manually instead of letting the AI improvise the rules.

### Claude Code plugin install

```text
/plugin marketplace add zyann2026/ppt-canva-skill
/plugin install ppt-canva@ppt-canva-skill
```

### Claude web/app ZIP

Stable download: https://github.com/zyann2026/ppt-canva-skill/releases/latest/download/ppt-canva-claude.zip

1. Open Claude Settings → Capabilities → Skills.
2. Upload `ppt-canva-claude.zip`.
3. Enable the skill and start a new chat.

If skill upload is unavailable, paste `CLAUDE-PROMPT.md` into Claude chat or a Claude Project.

## Install

### Muse / Agent Skills

Copy `skills/ppt-canva` into your skills directory, or clone this repo and point your agent at `skills/ppt-canva/SKILL.md`.

### Muse, Codex, Gemini CLI, and other file-based agents

Copy the adapter for your agent into the project root:

- `adapters/AGENTS.md` for AGENTS.md-based agents
- `adapters/CLAUDE.md` for Claude Code
- `adapters/GEMINI.md` for Gemini CLI
- `adapters/cursor/ppt-canva.mdc` for Cursor rules

### ChatGPT and generic chat AIs

Upload or paste `skills/ppt-canva/SKILL.md`, `skills/ppt-canva/references/tokens_and_gates.json`, and `skills/ppt-canva/references/style_guide.md` as project knowledge/instructions. Ask the AI to extract the audit manifest before building and to block final delivery until every item passes.

## Validate a deck

Requirements:

- Python 3.10+
- `python-pptx` for PPTX checks
- Poppler `pdftotext` only when you pass `--pdf`
- LibreOffice is optional, for rendering PPTX to PDF before validation

```bash
pip install python-pptx
python skills/ppt-canva/scripts/validate_deck.py deck.pptx --pdf deck.pdf --manifest audit-manifest.json
```

The validator mechanically checks PPTX shapes clipped by the slide edge, residual template text in the PDF, and whether the manifest contains every required gate with `PASS` evidence. It supports the visual audit; it does not replace full-size slide inspection.

## Audit manifest

Each deck carries an `audit-manifest.json` with one evidence-backed item per gate. Abridged example:

```json
{
  "deck": "Example Deck",
  "items": [
    {"id": "FONT-LOCK", "status": "PASS", "evidence": "Template fonts embedded in final PDF"},
    {"id": "TEXT-FIT", "status": "PASS", "evidence": "Slide 6 longest title checked at full size with no split word"},
    {"id": "ELEMENT-COMPLETENESS", "status": "PASS", "evidence": "Slide 4 bbox audit found no clipped visual element"}
  ]
}
```

Full example: [`examples/audit-manifest.example.json`](examples/audit-manifest.example.json)

## Design

One source of truth lives in `skills/ppt-canva`. Adapters only point back to it, so rules do not drift between AI tools.
