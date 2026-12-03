# Integrating a chapter into Wine Study

Inspect the actual application before using this guide. It describes the single-file `wine-lesson.html` architecture checked in December 2026. It is a map of dependencies, not a script to apply blindly.

## Current chapter data

`chapterRegistry` combines chapter 1's original data with `addedChapters`. A chapter exposes:

- `title`, `pages`, `description`.
- `course`: ordered topic modules.
- `finalBank`: mixed chapter MCQs.
- `topicApplications`: one aligned written application for each topic module.
- `integratedApplications`: additional chapter-level written cases.
- Derived/explicit `allApplications`, `writtenPractice`, `explain`, and `chapterAudit`.
- `reference`: chapter-specific reference HTML for added chapters.

A topic module currently contains:

```javascript
{
  id: 'stable-topic-id',
  short: 'Navigation label',
  title: 'Topic title',
  pages: 'Verified printed pages',
  goal: 'What the learner can explain or apply',
  cards: [
    ['Lesson title', '<p>Verified teaching, later designed.</p>']
  ],
  questions: [
    ['Question', ['Option A', 'Option B', 'Option C'], 1, 'Explanation']
  ],
  coverage: [
    ['Specific source unit', 0, [0]]
  ]
}
```

The example demonstrates structure only; it is not usable teaching content. The `coverage` tuple points to a card index and zero or more question indices within that topic. Empty question indices mean no direct MCQ coverage; do not imply complete assessment coverage.

Topic MCQs use `[prompt, options, correctIndex, explanation, optionalSourceMetadata]`. Mixed MCQs use `[topicIndex, prompt, options, correctIndex, explanation, ...]`. Verify any optional metadata handling against the current renderer.

The helper `writtenCase(id, title, context, prompt, model, checks, trap, pages)` returns the written-case object used by the application. Preserve globally unique IDs and topic alignment. A module's written application must not silently refer to a neighboring topic.

## Initialization order matters

The current code has a loop over `Object.entries(addedChapters)` that:

1. Deterministically repositions correct options in topic and mixed banks.
2. Recomputes each correct answer index.
3. Builds `allApplications`, `writtenPractice`, `explain`, and `chapterAudit`.

A chapter defined before that loop can use its normal initialization. A chapter added after it needs equivalent finalization before `chapterRegistry` is constructed and rendered. Do not shuffle already-initialized banks twice. Do not add the chapter only to a menu label while leaving its registry record incomplete.

Design adaptations run in scoped blocks after the registry and core functions exist, before preferred-chapter restoration. Chapter-specific adaptations must access the intended registry record rather than whichever global `course` happens to be active. Reuse existing components or extend them coherently; do not introduce an ever-growing set of one-off styles for each chapter.

## Progress and identity

`useChapterData(n)` switches the active data references and storage key. Chapter 1 historically uses `wine-chapter-one-menu-preview-v2`; subsequent chapters use `wine-study-chapter-${n}-v1`. The active chapter is stored under `wine-study-active-chapter`.

Inspect `fresh()`, `validate()`, `switchChapter()`, `progressBundle()`, `validateImport()`, and export/import functions when changing the data contract. Adding a new chapter should not rename existing keys, reset previous scores, or force a demo lesson on every load.

Old answer records are indexed by topic and question position. Reordering or replacing existing banks can invalidate saved answers. Prefer leaving old chapters intact; if a content migration is required, design and verify it explicitly rather than silently interpreting old indices as new questions. Do not claim progress compatibility based solely on matching question counts.

## Technical and content checks

Check the completed chapter's observable behavior and data relationships:

- Chapter number is unique and appears in the selector; the chapter title and printed-page references are correct.
- Every module has actual teaching cards, a goal, and appropriate practice.
- Every MCQ correct index is an integer within its option bounds, including after answer-order changes.
- All mixed-bank topic references, coverage mappings, written IDs, and topic applications resolve.
- Derived application and audit data are populated after initialization.
- References and optional photo/map triggers work; modal images load, credits are present, and Close/Escape restore focus.
- Chapter switching, last-lesson restoration, Continue/Back, practice checking, written self-checks, and mixed review work.
- Progress remains separate by chapter; export/import retains the new chapter without losing old ones.
- Desktop uses the available content width, intermediate layouts remain readable, and narrow comparisons stack without horizontal overflow.

Use a separate browser origin/profile or temporary progress namespace for destructive QA of scores or imports. Static JavaScript syntax checks and relationship checks are useful but do not replace reading the book against the authored lessons.

## Companion design skill

Load `.agents/skills/wine-chapter-design/SKILL.md` from the current repository, or the installed `wine-chapter-design` equivalent. It owns the settled typography, palette, navigation, illustration style, photo-modal presentation, and responsive layout decisions. The content package should be ready before this handoff, then rechecked after design.

Do not embed the EPUB or the full raw source bundle into the repository as a convenience. Include only the authored chapter and assets suitable for the requested destination, with appropriate credits. Commit or publish only within the user's authorized scope.
