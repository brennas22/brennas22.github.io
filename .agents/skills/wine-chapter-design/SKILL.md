---
name: wine-chapter-design
description: Design or extend chapters in the user's Wine Study learning site with Wine Simple-inspired editorial layouts, explanatory illustrations, responsive comparisons, and optional photo modals. Use for new wine chapters or layout and illustration improvements to this lesson system.
---

# Wine Chapter Design

Make each lesson easy to understand and enjoyable to explore. Use the visual language established with the user: cream paper, geometric sans-serif type, ink rules, bright highlights, line illustrations, and occasional tabbed or offset panels. Choose the composition from the teaching task; do not give every page the same paragraph-and-box treatment.

## Establish the source and scope

Inspect the current implementation and chapter content before editing. Existing interactions, source citations, assessment logic, saved progress, and lesson order are functional requirements to preserve unless the request changes them.

Repository entry points:

- Lesson application: `wine-lesson.html` at the repository root. Inspect the current branch and actual file before editing.
- This skill: `.agents/skills/wine-chapter-design/`, including its portable visual examples.
- The application includes the editorial layouts, SVG illustrations and photo modals developed with the user. Extend those components; do not assume every existing page has already received a content-specific composition.

Work in the destination authorized by the current request. A sample request calls for a separate reviewable sample. A chapter request does not itself authorize publishing the entire site. Do not impose an additional approval gate on work the user has already authorized.

## Decide what the page teaches

Before arranging elements, identify the principal learning task and the evidence needed to complete it. Typical tasks are noticing a hue, comparing effects, following a mechanism, choosing equipment, or recalling a sequence.

Choose a small set of compositions across the chapter. Vary them because the content needs different relationships, not to supply novelty. Read [layout-recipes.md](references/layout-recipes.md) for composition choices and illustration criteria. Use the visual examples linked there for the established tone; screenshots demonstrate treatments, not fixed dimensions or final navigation behavior.

Keep the lesson H1 as the clear entry point. Avoid repeating the H1 as another large heading immediately below it. Use concise labels such as “Key facts,” “Look for,” or “Why” only when they add orientation. Preserve substantive explanations, exceptions, uncertainty, and source distinctions when turning prose into visuals. Do not summarize away what a learner needs to reason correctly.

## Preserve the agreed visual language

| Role | Starting value or treatment |
| --- | --- |
| Paper | `#fcf1df` |
| Ink | `#252120` |
| Secondary text | `#61574e` |
| Rules / neutral scrollbar | `#b8a88f` |
| Yellow highlight / selected sublesson | `#ffe800` |
| Peach example / essentials panel | `#f99f7e` |
| Cyan key-fact label | `#00b6df` |
| Magenta accent / primary hover | `#a12f84` |
| Neutral warm panel | `#e6ddce` |

Use Jost, a free geometric sans-serif, throughout body text, scale labels, tables, assessments, captions, reference panels, and navigation. Reuse the project's embedded fonts where available. Do not rely on an externally loaded font for an otherwise offline lesson.

The user disliked whole italic paragraphs and italic headings inside callout boxes. Reserve any optional serif italic accent for a short phrase within an actual H1; the default is upright sans-serif. Do not let legacy Georgia or Libre Baskerville rules survive in definitions or table labels.

Use crisp 1–2 px ink borders, square corners, and selective offset outlines. Offset panels and cyan/yellow tabs are expressive accents, not a treatment for every element. Keep body copy generally 17–18 px and captions readable. Highlight selected phrases that carry a distinction; avoid turning a paragraph yellow.

Navigation preferences:

- Boxed contents panel on the left on desktop; existing mobile contents control remains usable.
- Current category: bold, no filled background.
- Selected sublesson: yellow fill and ink text, upright.
- Category and sublesson text share the same left alignment. No nested indent, vertical guide lines, dots, or status bullets.
- Dropdown chevron sits comfortably inside the right edge with dedicated text padding.
- Hover and focus states use this palette. Audit hardcoded green states, including primary buttons, answers, feedback, and scrollbars.

## Illustrate the explanation

Prefer editable inline SVG or HTML/CSS for simple glasses, bottles, equipment cutaways, arrows, process steps, and comparison diagrams. Use a coherent line weight and flat accent fills. Use a generative image tool only if the requested illustration actually needs raster artwork; follow its skill when doing so.

A visual must clarify a relationship that words alone make harder to see. Keep labels as real text whenever practical. For detailed annotated illustrations, place text around the drawing on a wide screen, then turn it into ordered readable notes on a narrow screen. Do not shrink annotation text until it fits.

For colour comparisons, hold glass shape, size, fill level, background, and viewpoint constant. Hue and intensity are separate judgments. Mark colours as illustrative and screen-dependent; do not present a digital swatch as a calibrated sensory standard. Do not infer age, quality, variety, or faults from a colour alone. A diagram of a mechanism must show a plausible physical relationship. Decorative accuracy is insufficient if the drawing teaches the wrong thing.

User-supplied book screenshots are visual references, not authority to import every scientific claim or copy lengthy passages. Use the actual chapter's supported content and preserve its caveats.

## Keep photos available behind a click

The lesson page should show the illustrations, with existing photographs available through descriptive **View photo: …** buttons. Keep original photos; do not discard them because their style differs.

Open the image in a modal with its alt text, lesson-specific guidance, credit, source link, and any relevant limitations. The same photograph may have different teaching notes in different lessons; retain those associations. Keep book diagrams accessible too, using their existing descriptive button where appropriate.

The modal must fit the viewport, scroll when needed, support Close and Escape, contain keyboard focus, and return focus to its trigger. Prevent background scrolling while open. Test mobile as well as desktop. Do not place the entire caption beneath the trigger on the page; it belongs with the photo.

## Make the composition responsive

Fill the available desktop content area. Remove obsolete caps on the page, article, chapter-location rule, practice content, and pagination where they create unused space. Keep paragraph measures comfortable within that wider composition; filling space does not mean stretching every sentence across an ultrawide screen.

Use the lesson's available width, preferably container queries, to determine when content stacks. A desktop window with a sidebar can leave less usable room than a tablet without it. Useful starting points, adjusted to content:

- Under roughly 850 px of lesson width: simplify complex illustration-plus-annotation layouts or four/five-column matrices.
- Under roughly 640 px: stack paired comparison panels and narrow side rails; turn prose tables into labelled rows.
- Under roughly 480 px: stack “More / Less” chart columns and pair each compact illustration with its own text.

These are starting thresholds, not fixed requirements. Stack before text becomes cramped. Never keep five narrow columns merely because the viewport is called desktop. Keep each label and its description together; preserve comparison meaning and reading order. Numeric tables that need column relationships can use a genuinely readable alternative rather than blindly stacking cells.

## Verify the whole experience

Inspect a representative wide desktop, an intermediate window, and a phone. Confirm actual rendered widths and absence of horizontal overflow. Review at least one stacked comparison, one illustration, and an actual photo modal. Verify Continue/Back, category navigation, and any affected assessment states.

Look beyond the first lesson: inherited serif definitions, hardcoded green hover/selection/feedback, small labels, and old table widths can survive a stylesheet change. Prefer coherent component rules over an accumulating stack of competing overrides. New chapters should reuse the settled visual system rather than copy every historical override from the prototype.

Check that the original instructional meaning, photographs, citations, quiz answers, progress keys, and navigation still work. Keep the learner's current location when refreshing a preview where feasible. Show the user a screenshot of the changed composition and a usable preview or saved artifact; report what changed and any real verification limits concisely.
