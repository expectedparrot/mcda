# MCDA: authoring and build contract

The subject is MCDA: its concepts, methods, and practical software workflow.
Lead with the general modeling question; use the fictional office case for
worked calculations and explain how the reader constructs a different model.
Keep optional practice questions and worked answers together in Appendix E.
Develop the mathematical assumptions and derivations in the relevant main
chapters, with notation and supplementary details in Appendix A.

Edit `chapters/*.md`, `listings.md`, `recommendation.md`, and the fixtures here.
These resources ship in wheels and source distributions. The chapter prose is
the shared source for Markdown and PDF; PDF mode converts the expanded Markdown
with Pandoc and the included LaTeX header. Do not independently edit an exported
`manual.md`, generated table, or `manual.tex` to change the published evidence.

The literal `mcda-exec` blocks in `listings.md` are authoritative baseline
commands. Each has a stable ID and one complete command per line. The builder
uses `shlex` tokenization and the real CLI, without shell execution. The example
directory `office_choice` is bound to an isolated study. The sole allowed
directory-change instruction is `cd office_choice`; subsequent commands run
from that directory and exercise normal MCDA project discovery. Ordinary `sh` and `text` fences are illustrative and
are never executed. In particular, the book never executes `ep run`.

The fixture copy validates the inputs; it does not initialize a project behind
the printed commands. All office offers, people, assessments, and preference
judgments are fictional. Preserve that label on every teaching input exhibit.

```sh
mcda docs manual --output-dir build/mcda-manual --pdf --with-edsl
mcda docs manual --output-dir build/mcda-manual-data
mcda docs manual --output-dir build/mcda-manual-sources --sources-only
```

Each output directory must be new. Default execution builds all non-EDSL
scenarios; EDSL 1.0.8.dev1 was verified for the optional native roundtrip. No
credentials, network, publication, recruitment, or inference are needed during
the build. PDF mode needs Pandoc, pdflatex, makeindex, and the TeX packages in
`header.tex` plus Pandoc's standard template dependencies. Source-only mode
requires none of those publication tools and marks numerical exhibits absent.

`{{value:...}}`, `{{table:...}}`, and `{{figure:...}}` bind prose to generated
artifacts. `{{listing:...}}` expands the shared executable listing. Unknown
inserts fail the build. `commands.json`, `results.json`, input snapshots,
figure-data JSON, and the build manifest retain provenance. Unexpected failures
leave a failed manifest and diagnostic artifacts; choose a fresh directory for
the next build.

The current `electre-iii` CLI uses a simplified graph ranking, with identical
ascending/descending arrays. Keep that distinction prominent. The theoretical
distillation pseudocode in Appendix A is not a hidden alternate engine.

Run `pytest -q` and `git diff --check`. For release, build from an installed
wheel outside the checkout, run the optional EDSL tests, compile the PDF, and
inspect representative pages. Record the evidence in a release review file.
