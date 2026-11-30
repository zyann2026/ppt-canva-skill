---
name: ppt-canva
description: Build editable presentation decks from Canva/PPTX templates with locked tokens, relevant same-type elements, recomposed layouts, and evidence-backed visual QA. Use for PPT, slides, Canva template decks, presentation redesign, and deck audits.
---

# PPT Canva Skill

Build presentation decks from an existing template without letting template leftovers, irrelevant icons, clipped elements, tiny fonts, or cloned layouts slip through.

## Template input

- A Canva account connection is optional. Prefer a local exported template PPTX plus PDF or thumbnails.
- If the user gives only a Canva link and no Canva connector or signed-in session is available, do not block on connecting Canva. Ask for the exported PPTX/PDF, or use a public export when available, then continue from local files.
- Never ask for Canva credentials in chat.

## Template reference search

When no template is supplied, or the current design taste is too flat, search for Canva template references before building. Use `references/template_search.json` for query templates, connector limits, search steps, and scoring criteria. Search the user's Canva designs and brand templates when a Canva connector is available; otherwise search Canva's own template pages through the browser; articles are fallback clues only. Derive the first keyword from the primary subject or audience, not a secondary modifier; time-box the search to one Canva pass, shortlist 3-5 references, then build or ask for a choice without wandering.

## Required workflow

Work in stages. Stop at each approval gate and wait for the user before creative execution continues. The agent may prepare analysis and recommendations, but must not decide creative direction alone.

1. **Template analysis gate:** Analyze the template page by page: tokens, components, layout families, placement patterns, fonts, panels, photo layers, and decorative elements. Report the template style and problematic built-in elements before building.
2. **Topic and content-draft gate:** If no topic is known, ask for the topic with material recommendations. If a topic is known but no complete outline exists, present a content draft (draf materi): slide titles plus core material. Wait for approval or edits.
3. **Element-mode gate:** Ask whether to keep relevant template icons/elements or create new contextual elements. Recommend new contextual elements when template art is generic or off-topic.
4. **Layout-mode gate:** Ask whether the layout should stay close to the template, use light recomposition, or use total recomposition from locked tokens.
5. **Placement and context-element plan:** After the choices above, create the placement map and context-element plan. Extract gates into a per-deck audit manifest with IDs and evidence. Required items include `STAGED-APPROVALS`, `FONT-LOCK`, `RULE-COVERAGE`, `SHAPE-MAP`, `VISUAL-RELEVANCE`, `CONTEXT-ELEMENTS`, `ELEMENT-COMPLETENESS`, `RESIDUAL-TEXT`, `TEXT-FIT`, `FONT-SCALE`, `COLLISION`, and `VISUAL-AUDIT`.
6. **Test-slide gate:** Build and render the riskiest slide first at full size. Show it for approval before building the full deck. Stop and fix on any collision, clipped element, split word, irrelevant visual, or unreadable font.
7. **Full build and audit:** After test-slide approval, build the remaining slides, render the final PDF/PPTX, audit the exact delivered files, and report the audit result before calling the deck final.

Skip a gate only when the user already supplied that decision explicitly or says to build now without staged approvals.

## Layout selection

Use `references/layout_catalog.json` as the layout library index. Choose layouts by content intent, text capacity, and visual evidence type. Never force content into a layout whose slots do not match the content structure. If no catalog layout fits, recompose from locked template tokens and record the new layout candidate.

## Component library

Use `references/component_catalog.json` as the visual component index. Extract backgrounds, panels, photo frames, icons, illustrations, decorations, data displays, and typography pairs from the actual template before inventing replacements. Record source slide, bounding box, style class, and keep/replace/remove decision for every visual component. Replacement quality must match the old element type; flat native shapes fail on illustrated or textured templates.

## Hard gates

- Read `references/tokens_and_gates.json` for machine-readable gates and `references/style_guide.md` for visual QA rules.
- Every icon, photo, chart, logo, background photo layer, freeform image layer, and specific decoration must be inventoried with a keep/replace/remove decision. Specific decorations and photo layers on overlays/backgrounds are not exempt because they match the template style class. Generic building/architecture photos fail unless the topic is architecture or that exact place.
- Replacement elements must match the old element type: illustrated templates need illustrated textured elements, 3D templates need 3D elements, photo templates need photos. Flat native shapes fail on illustrated templates.
- A deck fails `CONTEXT-ELEMENTS` when it only swaps text into generic template art. The cover needs a topic hero element, and content slides need contextual icons/illustrations/photos tied to their concepts, rendered in the template style and fully visible.
- Template-file builds must inventory grouped shapes recursively; residual labels inside groups, placeholder blocks, and text replacements that lose run color/font fail the audit.
- Every visual element must be fully visible: its bounding box stays inside the slide and is not partially covered by panels, text, or shapes above it. Background bleed is the only exception.
- Font lock is mandatory: inventory every template font, extract embedded PPTX fonts when present, install the exact fonts on the render machine, and verify the final PDF font list uses the template fonts. A substitute font render fails unless the user explicitly approves the substitution.
- Body font size must scale to the panel. Wide panels with short text need larger, phone-readable type; inherited template sizes are not automatically correct.
- Manual tables are limited to 4 columns and 5 rows including the header. Split larger tables across slides or convert them to cards/points.
- No deck is final while any manifest item lacks PASS evidence on the final render.
- Body text line spacing below 1.15 fails TEXT-FIT; validator output is mechanical only and never replaces full-size visual audit.
- PASS evidence must be specific, not generic. Slide-related gates must cite slide numbers and concrete observations, such as the longest text checked, a shape ID, a bounding-box result, or the exact element inspected. Generic evidence such as “checked carefully” fails.
- If full-size rendering is unavailable, run geometric checks as an interim audit, but do not mark `TEXT-FIT` or `VISUAL-AUDIT` as PASS. Report the render blocker and request rendered slides/PDF or install a renderer such as LibreOffice plus Poppler.

## Validation

Run the validator when Python is available:

```bash
python skills/ppt-canva/scripts/validate_deck.py deck.pptx --pdf deck.pdf --manifest audit-manifest.json
```

The validator checks out-of-bounds shapes, residual template text in extracted PDF text, and manifest PASS coverage. Visual relevance and same-type element quality still require full-size slide inspection.
