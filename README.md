## Loader prompt for chat AIs

```text
Baca https://raw.githubusercontent.com/zyann2026/ppt-canva-skill/main/SKILL-FULL.md lalu ikuti sebagai skill untuk pembuatan deck ini.
```

## Claude Code plugin install

```text
/plugin marketplace add zyann2026/ppt-canva-skill
/plugin install ppt-canva@ppt-canva-skill
```

## Claude web/app ZIP

Stable download: https://github.com/zyann2026/ppt-canva-skill/releases/latest/download/ppt-canva-claude.zip

## Claude instant install

Download the ready-to-upload ZIP from the latest GitHub Release: `ppt-canva-claude.zip`.

1. Open Claude Settings → Capabilities → Skills.
2. Upload `ppt-canva-claude.zip`.
3. Enable the skill and start a new chat.

If skill upload is unavailable, paste `CLAUDE-PROMPT.md` into Claude chat or a Claude Project.

# ppt-canva-skill

Portable agent skill for building editable presentation decks from Canva/PPTX templates with locked design tokens, relevant same-type elements, recomposed layouts, and evidence-backed visual QA.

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

```bash
pip install python-pptx
python skills/ppt-canva/scripts/validate_deck.py deck.pptx --pdf deck.pdf --manifest audit-manifest.json
```

## Design

One source of truth lives in `skills/ppt-canva`. Adapters only point back to it, so rules do not drift between AI tools.
