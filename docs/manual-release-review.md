# MCDA companion book: edition reviews

Reviewed 7 September 2026 against `BOOK_SPEC.md` and MCDA 0.1.0, baseline
revision `d1aaab5891355a77ee36146401e1b15bbe9c6717`. The generated manifest
records the source hashes of the actual modified package.

The reviewed edition is `build/choosing-an-office-v1/manual.pdf`, with its
Markdown companion and evidence archive in the same directory: 97 pages,
approximately 26,800 words including listings, 12 chapters, five appendices,
15 generated figures, bibliography, notation glossary, index, and worked answers.
The page range in the specification is a planning range; this edition is slightly
shorter while retaining the specified main topics and executable exercise suite.

## Method and software review

The authored office case preserves the specified performance table, allocations,
thresholds, and reference role. Independent arithmetic reconciles the additive
score, asymmetric credibility pair, full veto, degenerate thresholds, constant
criteria, unit conversions, hierarchy, and cycle-with-downstream fallback.

Roy's author-hosted 1978 scan was visually inspected at printed pages 18–21 for
qualification and distillation rules. Figueira, Mousseau, and Roy's 2005 chapter
was inspected at printed pages 145–146 for credibility and exploitation. The
government manual's printed pages 63–64 support the swing-range discussion.
The source map distinguishes inspected full text from publisher metadata and
further reading. No additive representation theorem is asserted from a publisher
summary. The classical illustration is a separately identified hand example;
the analysis engine is not replaced or extended by it.

The current package's simplified graph ranking, identical ascending/descending
arrays, raw-weight aggregation order, reference normalization, cutoff rounding,
missing-evidence behavior, and primary-selection semantics are explained explicitly.

## Executable validation

- `pytest -q`: **47 passed**, including both executed and source-only PDF modes.
  The 15 warnings are dependency deprecations from Matplotlib/pyparsing and EDSL's
  Pydantic models; no manual tests were skipped in this environment.
- `git diff --check`: clean.
- Final optional build: **1,849 logged CLI commands and 115 saved analyses**,
  completed in approximately ten seconds in the authoring environment.
- Native EDSL 1.0.8.dev1: 12 interviews and **24/24 expected selected-criterion
  answers**; missing-cell, duplicate-cell, and unknown-identity packages rejected
  without changing prior performance or the assessment manifest.
- Core builds were reproduced with network socket access blocked and EDSL imports
  prohibited. Meaningful numerical results matched a second deterministic build.
- Existing-output rejection and caller-project preservation were tested.
- Wheel and source distribution built without isolation/downloads. The wheel was
  installed in a fresh virtual environment; source-only and executed builds ran
  as CLI subprocesses outside the checkout, importing the installed package and
  requiring no repository-only examples or sibling projects.
- Final artifact inventory hashes were independently checked against every
  inventoried file. Source-only mode marks generated values absent.

## Publication review

Title and contents, dense tables, long executable listings, hand equations,
credibility and relation matrices, sensitivity figures, the memorandum,
bibliography, and index were visually inspected. Final representative file pages
include 2 (contents), 40 (ordered-pair table), 41 (equation), 43 (relation matrix),
57 (weight sensitivity), 67 (memorandum), 76 (listing), and 96 (bibliography).

All 15 figure captions and labels survive Markdown-to-LaTeX conversion and are
now checked automatically before compilation. References resolve. One remaining
0.21017-point overfull box in the bibliography was inspected and is visually
negligible. Long command strings wrap and use ordinary spaces. Figure encodings
retain numbers, text, symbols, or line styles in grayscale.

The Markdown edition uses standard HTML anchors for chapter navigation; Pandoc
attributes are restored only for PDF generation. The same expanded chapter
sources supply both editions. Build logs, exact versions, source hashes, and
scenario bindings remain in the output manifests rather than being inferred
from a latest-result filename.

## Directory workflow and code highlighting revision

Reviewed `build/choosing-an-office-v2/manual.pdf`: 96 pages, 26,745 words,
15 figures, and 115 analyses. Examples now initialize `office_choice`, enter it
once, and rely on MCDA's existing current-directory and parent-directory
discovery. The executable runner follows the printed directory change and
records both source arguments and working directories in its audit log.
The 1,863 logged steps include controlled directory changes.

PDF listings distinguish commands, options, strings, and comments with color;
shell fences remain in Markdown. Chapter 1 and the full setup transcript were
visually checked for spacing, wrapping, and highlighting. References resolve;
the same negligible bibliography overflow remains. `pytest -q` reports
**48 passed** with 15 dependency warnings, including project discovery from a
subdirectory. `git diff --check` is clean.

## MCDA scope revision

The current edition is **MCDA: Multiple-Criteria Decision Analysis in Practice**,
at `build/mcda-companion-v4/manual.pdf` with its Markdown and evidence archive.
The 101-page book contains 28,209 words and 115 saved analyses. The title,
introduction, chapter plan, authoring specification, and CLI documentation now
center on MCDA concepts and the software workflow. The office case is introduced
as a worked example after the general decision brief and project structure.
Application sections address criteria, weights, method assumptions, thresholds,
participant aggregation, sensitivity, and assessment coverage in other domains.

The cover, contents, project-record table, and application prose were visually
reviewed. References resolve, and the only reported overflow is the previously
reviewed 0.21017-point bibliography box. The final PDF was rebuilt after removing
a duplicate subtitle. All 48 tests passed with 15 dependency warnings; an
installed-wheel build outside the checkout also passed for the scope revision.
Syntax highlighting and automatic project discovery remain in the examples.

## Mathematical development and optional exercises

The current edition is `build/mcda-companion-v5/manual.pdf`: 110 pages,
31,603 words, 15 figures, and 115 saved analyses. All 47 chapter questions
were verified against the previous edition and preserved with their answers
in optional Appendix E. The artifact-review question is collected there too.
Main chapters retain worked examples and no longer end with exercise lists.

The expanded mathematical development covers finite preference relations,
Pareto dominance, measurement transformations, additive separability, marginal
tradeoffs, normalization invariance, changing anchors, credibility bounds,
aggregation identities, analytical weight crossings, convex weight regions,
and the distinction between value under certainty and utility under risk.
Representation assumptions and theoretical extensions are distinguished from
the package's implemented methods. The interaction example explicitly separates
nonadditivity of a specified cardinal function from additive representation of
its ordinal ranking.

The cost-weight crossing is independently derived as `11569/36337`, and the
cost/commute substitution rate as `575/72` thousand USD/year per minute saved.
Exact pairwise gaps agree with every saved weighted-sum cost-grid result to
within `2e-6`. Credibility bounds are checked against the baseline matrices.
The new evidence is saved in `teaching-checks/analytical_derivations.json`.

DCLG's printed p. 36 was visually inspected for the independence discussion;
Appendix 4's printed pp. 121–126 were read for additive-model context and
weight-region analysis. MIT's lecture DA 6, slides 6 and 12, was visually
inspected for preference independence and lottery-based additive independence.
The bibliography and source map record the added reference.

The compiled marginal-tradeoff equations, analytical crossing, and Appendix E
question/answer layout were visually inspected. References resolve and no new
overfull boxes appear. `pytest -q`: **48 passed**, with the same 15 dependency
warnings. Installed-wheel reproduction passed outside the checkout.
