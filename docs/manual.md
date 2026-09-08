# MCDA: Multiple-Criteria Decision Analysis in Practice

The companion book teaches MCDA concepts and the software workflow: framing a
decision, defining criteria, recording evidence and preferences, comparing
methods, investigating sensitivity, and writing a recommendation. A fictional
office case supplies reproducible worked calculations; application sections
show how to construct a model for other decisions. The mathematical treatment
covers preference relations, dominance, additive separability, marginal tradeoffs,
scale invariance, credibility bounds, aggregation, and analytical sensitivity.
All practice questions and worked answers are collected in optional Appendix E.
It explains the package's simplified outranking ranking and distinguishes it
from classical ELECTRE III distillation.

The examples create `office_choice` and enter it once with `cd office_choice`.
Subsequent commands discover the project from the current directory or its
parents; `-C` is available when working elsewhere. PDF code examples highlight
commands, options, strings, and comments, and Markdown uses shell code fences.

Build from an installed MCDA package into a **new** directory:

```sh
mcda docs manual --output-dir build/mcda-manual --pdf
mcda docs manual --output-dir build/mcda-manual-data
mcda docs manual --output-dir build/mcda-manual-sources --sources-only
mcda docs manual --output-dir build/mcda-manual-edsl --pdf --with-edsl
```

Default mode executes the full non-EDSL exercise suite and exports Markdown,
editable sources, saved projects, transcripts, input snapshots, checks, and
figures with archived coordinates. PDF mode also needs Pandoc, pdflatex, makeindex,
and the LaTeX packages documented in the packaged source README. Source-only
mode runs no analyses and marks numerical exhibits absent. It can be combined
with `--pdf`, but not with `--with-edsl`.

The optional EDSL branch uses real native Jobs and authored Results packages,
checks 24 expected answers, and demonstrates three rejected imports. EDSL
1.0.8.dev1 was used for compatibility verification. The build never runs model
inference or needs credentials/network after dependencies are installed.

Read `manual.md` or `manual.pdf` in the output directory. Start with
`build-manifest.json` for provenance, `results.json` for explicit analysis IDs,
and `writeup/report.md` for the authored teaching memorandum. A failed build is
retained for diagnosis and must be retried in a new directory.

Authoring sources: [packaged README](../mcda/manual_content/README.md),
[chapters](../mcda/manual_content/chapters), and
[executable listings](../mcda/manual_content/listings.md).
