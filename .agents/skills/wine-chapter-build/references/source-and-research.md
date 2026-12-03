# Source review and external research

## Keep three evidence layers separate

1. **Raw book extraction:** immutable source files, printed-page markers, captions, figures, and table structure. Keep locally under `work/`.
2. **Verified teaching ledger:** corrected readings, authoring interpretations, causal relationships, source locations, unresolved questions, and planned coverage.
3. **External supporting material:** attributed practice prompts, publisher answers when supplied, photos/maps, reuse evidence, and the exact teaching role of each item.

The EPUB helper deliberately preserves OCR. In the supplied edition, obvious examples included merged words and doubled letters. Less obvious errors can affect chemical notation, numbers, and cause/effect. Check those against the source image/PDF if available. If no original page image exists, use internal corroboration and an authoritative external source to identify uncertainty; do not claim to have visually checked a missing PDF.

## Audit the extraction

- Read the chapter's first and final file and the heading at the next boundary.
- Check explicit printed-page markers. In this EPUB, filenames and printed pages differ, and that offset must not be assumed constant throughout the book.
- Preserve running text around images: a paragraph can stop before a figure and continue after it. A figure caption may have been flattened into an ordinary paragraph or interleaved with body text.
- Review continued tables, row/column headings, footnotes, superscripts, and span attributes. A sentence list is not a substitute for a table whose meaning depends on columns.
- Inspect each meaningful figure. Generic alt text such as “Figure from printed page 24” does not reveal its instructional content.
- Check source names, unit symbols, temperatures, percentages, minimum waits, hemispheres/aspects, and comparisons carefully.
- Repeated document titles and running-page text should not become duplicated lesson content. Preserve them in raw evidence, omit them from authored teaching.

The helper groups paragraphs, lists, definitions, tables, and figures without duplicating their descendants. A figure can contain its own table. Nested page breaks are recorded within a block; inspect these when assigning exact page citations. Unsupported navigation formats or fragment boundaries require manual handling rather than modifying the book to fit the script.

## Coverage ledger

Use a simple local table or structured data, for example:

| Unit ID | Source | Required understanding | Teaching location | Practice coverage | Status / limitations |
| --- | --- | --- | --- | --- | --- |
| C5-heat-aspect | Printed page and XHTML anchor | Explain how slope orientation changes solar exposure in the stated hemisphere | Planned lesson/card | Scenario MCQ and written explanation | Verify source wording; do not generalize across hemispheres |

Each cell must refer to actual work once authored. Do not mark everything taught by default. Exact chapter units should come from the requested source, not from this illustrative row.

## Practice-question research

Search with the actual topic, level, and target concept. Start with official sample/specification material and identifiable teaching providers. Open the source and inspect the question's context, date/edition, provenance, and any answer key.

For each candidate record:

```json
{
  "id": "stable-local-id",
  "kind": "practice-question",
  "title": "Source title",
  "url": "actual-source-url",
  "publisher": "verified-publisher",
  "classification": "official-sample | educator-written | other",
  "location": "PDF page / question number / heading",
  "concept_ids": ["coverage-unit-id"],
  "prompt_status": "linked | quoted-with-permission | paraphrased | original-inspired-by",
  "answer_key": "publisher-supplied | not-supplied",
  "answer_basis": "publisher answer, or separately identified book-checked reasoning",
  "book_support": "printed page(s) and limits",
  "reuse_basis": "actual permission, licence, applicable short excerpt, or source-link-only",
  "decision": "use | link | reject",
  "notes": "material scope or edition conflicts"
}
```

Use this structure flexibly; do not fill placeholder values into a finished manifest. Search results are discovery leads, not verified sources. If the question is visible but no answer key is supplied, say so and explain any independently developed answer separately. Check that a proposed correct answer is uniquely defensible under the question's actual assumptions.

Do not copy a full question bank or market generated items as past-exam questions. Where reuse is unclear, use a source link and create a fresh question based on verified chapter concepts. Preserve the distinction between the published prompt and an original model response.

## Photo, map, and diagram research

Begin with the images in the extracted chapter, then search for external material that adds explanatory value. Choose candidates by teaching role, not aesthetic resemblance alone.

Useful candidates include:

- An authoritative map that locates the places or geographical relationships actually taught.
- An educational/research photo that shows a visible contrast the learner must notice.
- A process diagram that helps verify an original schematic.
- An equipment photo showing a real construction or arrangement that a simplified drawing could obscure.

Record creator/publisher, exact image or page URL, title/caption, source location, reuse conditions, credit, target lesson, alt text, and limitations. Follow image links to the owning source; an image-search thumbnail is not provenance. Check map labels, legend, scale, orientation, and publication context. Match administrative/appellation boundaries to the source edition or label a newer map as supporting context.

Use an asset only when reuse is appropriate for the requested destination. Publicly accessible does not mean freely reusable. Otherwise link to the source or create an original schematic without tracing copyrighted artwork. Do not upload the complete book to a search or image service to find related images.

The design handoff should specify which items are optional photo/map references and which facts should be explained by an original illustration. Photo modals retain the lesson-specific caption, source credit, and limits, even when the same asset is reused in another lesson.

## Teaching verification

Ask whether a learner can answer “why?” from the lesson itself. Check both directions of common confusions: perceptual effects versus changed composition; hue versus intensity; a tendency versus a guarantee; sensory strength versus liking; a conditional process advantage versus certainty.

For written exercises, model responses should demonstrate the causal chain and necessary qualification. Self-checks should be observable claims the learner can compare with their response, not vague “I understood” checkboxes. Mixed review should require transferring the concept rather than remembering an identical answer position.
