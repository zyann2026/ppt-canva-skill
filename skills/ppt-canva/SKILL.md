---
name: ppt-canva
description: Build editable presentation decks from Canva/PPTX templates with locked tokens, relevant same-type elements, recomposed layouts, and evidence-backed visual QA. Use for PPT, slides, Canva template decks, presentation redesign, and deck audits.
---

# PPT Canva Skill

Build presentation decks from an existing template without letting template leftovers, irrelevant icons, clipped elements, tiny fonts, or cloned layouts slip through.

## Required workflow

1. Analyze the template page by page: tokens, components, layout families, placement patterns, fonts, panels, and decorative elements.
2. If a topic is known but the user has not supplied a complete outline, present a content draft (draf materi) before building: a slide-by-slide list with each slide title and its core material in short bullets. Ask for approval or edits before building, and include the icon/element mode choice in that same confirmation: keep relevant template icons/elements, or create new contextual elements. Recommend new contextual elements when template art is generic or off-topic. Skip the choice only when the user already supplied a complete outline plus an element mode, or explicitly says to build now. Then analyze the approved content per slide: content type, text volume, tables, visuals, and reading order.
3. Create a placement map and a context-element plan before building. For every slide, name the topic-specific visual anchor that makes the content recognizable: cover hero element, concept icon/illustration, photo, chart, or symbol. If the template only has generic stock art, generate or source same-type contextual elements (transparent raster for illustrated templates, photos for photo templates, 3D renders for 3D templates) and place them in safe zones. Deleting irrelevant art is not enough when the slide still lacks a topic element. One layout family may appear at most twice in a deck and never back-to-back. Numbered lists are only for real sequences.
4. Extract every relevant gate into a per-deck audit manifest with IDs and concrete evidence. Required items include `RULE-COVERAGE`, `SHAPE-MAP`, `VISUAL-RELEVANCE`, `CONTEXT-ELEMENTS`, `ELEMENT-COMPLETENESS`, `RESIDUAL-TEXT`, `TEXT-FIT`, `FONT-SCALE`, `COLLISION`, and `VISUAL-AUDIT`.
5. Build and render the riskiest slide first at full size. Stop and fix on any collision, clipped element, split word, irrelevant visual, or unreadable font.
6. Build the remaining slides from locked tokens and whole component groups. Content slides must be recomposed, not cloned by text replacement, unless recomposition would violate safe-zone or collision gates.
7. Render the final PDF/PPTX and audit the exact files that will be delivered.

## Hard gates

- Read `references/tokens_and_gates.json` for machine-readable gates and `references/style_guide.md` for visual QA rules.
- Every icon, photo, chart, logo, background photo layer, freeform image layer, and specific decoration must be inventoried with a keep/replace/remove decision. Specific decorations and photo layers on overlays/backgrounds are not exempt because they match the template style class. Generic building/architecture photos fail unless the topic is architecture or that exact place.
- Replacement elements must match the old element type: illustrated templates need illustrated textured elements, 3D templates need 3D elements, photo templates need photos. Flat native shapes fail on illustrated templates.
- A deck fails `CONTEXT-ELEMENTS` when it only swaps text into generic template art. The cover needs a topic hero element, and content slides need contextual icons/illustrations/photos tied to their concepts, rendered in the template style and fully visible.
- Every visual element must be fully visible: its bounding box stays inside the slide and is not partially covered by panels, text, or shapes above it. Background bleed is the only exception.
- Body font size must scale to the panel. Wide panels with short text need larger, phone-readable type; inherited template sizes are not automatically correct.
- Manual tables are limited to 4 columns and 5 rows including the header. Split larger tables across slides or convert them to cards/points.
- No deck is final while any manifest item lacks PASS evidence on the final render.

## Validation

Run the validator when Python is available:

```bash
python skills/ppt-canva/scripts/validate_deck.py deck.pptx --pdf deck.pdf --manifest audit-manifest.json
```

The validator checks out-of-bounds shapes, residual template text in extracted PDF text, and manifest PASS coverage. Visual relevance and same-type element quality still require full-size slide inspection.
