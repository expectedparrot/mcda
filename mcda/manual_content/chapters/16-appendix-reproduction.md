# Reproduction and troubleshooting {#appendix-reproduction}

The book is designed to build from installed resources into a new directory. It never uses the caller's existing MCDA project as an output workspace. A local project argument on the outer CLI does not redirect the study: the manual builder constructs its own explicit paths for every command.

## Build modes and prerequisites

| Mode | Executes analysis? | Needs TeX/Pandoc? | Needs EDSL? |
| --- | --- | --- | --- |
| Default | Complete non-EDSL suite | No | No |
| `--pdf` | Complete non-EDSL suite | Yes | No |
| `--sources-only` | No | No | No |
| `--sources-only --pdf` | No | Yes | No |
| `--with-edsl` | Core plus native EP exercises | Only if `--pdf` also selected | Yes |

`--sources-only --with-edsl` is rejected because one option requests no execution and the other requests an executable serialization and ingestion branch. Install optional EDSL support before selecting that mode. The release environment used EDSL 1.0.8.dev1; every executed build records its actual installed version. Compatibility should be verified with the optional tests when the dependency changes.

PDF mode uses Pandoc for controlled Markdown-to-LaTeX conversion, pdflatex with shell escape disabled, and makeindex. Required LaTeX packages include Latin Modern, amsmath, booktabs, longtable, listings, hyperref, xurl, makeidx, and the standard packages used by Pandoc's book template. The body is 11 point with one-inch margins. Plots are vector PDFs with archived numeric coordinates; the text companion links PNG equivalents of those same renders.

The builder sets writable Matplotlib and font caches within its output area. Once software dependencies and publication tools are installed, building needs no credentials or network access. Ordinary installation can of course require access to a package source; that is separate from the documented offline build contract.

## A fresh-directory workflow

Choose a descriptive path such as `build/mcda-manual-review-1`. Run the build and inspect its single JSON envelope. If status is complete, open the manifest and reading artifact. If a later change is needed, edit the packaged source and build into another new directory. Do not edit a generated table to change the recommendation; change the appropriate authored input or prose source and regenerate.

The fresh-directory rule prevents an example script from erasing work that happens to occupy the output path. It also makes comparisons between editions easier. You can retain two builds and compare their meaningful numerical outputs after removing documented nondeterminism.

Timestamps, generated IDs, absolute paths, command durations, Git package metadata, and PDF metadata may differ between runs. Scores, matrices, relation categories, rank-group membership, declared grids, and authored source content should remain stable under the same implementation and dependencies. The deterministic-build tests compare those meaningful outputs rather than demanding identical UUIDs.

## Diagnose the right layer

If a CLI invocation fails, inspect `commands.jsonl` or `commands.json` for its scenario, argv, envelope, and stderr. An expected teaching failure has `expected_failure: true`; its nonzero exit is part of the exercise. An unexpected failure marks the overall build failed and should not be hidden by continuing to a report.

If an independent numerical check fails, inspect its ID and evidence in `checks.json`, then inspect the bound analysis. A changed baseline anchor may indicate a software revision, a source-listing change, or a numerical regression. Investigate before updating the expected value. Reference checks are edition guardrails, not numbers to be mechanically rewritten until a test passes.

If PDF compilation fails, inspect the named `build-logs/` file. Missing executable errors identify publication dependencies; LaTeX errors identify the source line in `manual.tex`. Unresolved citations, references, or missing figures fail publication. Overfull boxes are recorded for layout review because they may indicate clipped text, an unreadable wide table, or an unbreakable label.

If the optional EDSL route fails, first verify the dependency version and the native artifact path returned by serialization. The manifest resolves actual paths rather than assuming the display layout. Then inspect coverage errors. Missing answers, duplicates, and unknown identities have different remedies; accepting an incomplete import is not a generic repair.

## Numerical tolerances

Baseline saved scores are checked within $10^{-7}$ of the edition anchors. The unrounded hand calculation is compared within $10^{-6}$ because the implementation rounds normalized values, contributions, and totals separately. Discrete relation labels and candidate-group membership are checked exactly for the baseline and declared examples. Unit invariance is tested away from ambiguous rounding boundaries.

These tolerances are computational acceptance criteria, not uncertainty estimates about the office. A six-decimal score is more precise than the substantive teaching judgments warrant. Displaying that precision helps audit arithmetic; it does not claim a decision maker can discriminate preferences to one millionth of the score scale.

## Installed-package reproduction

The release check builds a wheel, installs it in an isolated environment, leaves the repository directory, and invokes the CLI as a subprocess. This tests resource inclusion and path independence. It also guards against a builder that accidentally imports the repository's `examples/office_lease_demo.py` or reaches into a sibling Green project.

The core offline test blocks network sockets and rejects attempts to import EDSL while constructing the default book. Source-only tests verify that no study, numerical result index, or generated figure artifacts are invented. The optional test loads real native Jobs and Results packages and checks rejection atomicity.

Run the repository's required development checks after changes:

```sh
pytest -q
git diff --check
```

The manual-specific tests supplement the existing application tests. They should protect the build and its substantive claims without treating a diagram renderer as a source of truth for the engine.

## Publication review

Inspect the title and contents, a dense table, the longest executable listing, the hand equations, the credibility and relation matrices, a sensitivity figure, the bibliography and index, and the final memorandum at ordinary reading size. A clean LaTeX exit does not establish readability. Long artifact IDs should wrap; table text should remain legible; grayscale should retain the intended encodings.

For Markdown, follow chapter links, inspect code blocks and equations, and verify that figures link to files present in the export. The companion text comes from the same expanded chapter sources as the PDF. It is not a separately maintained summary whose method distinctions might drift.

When the engine changes, record a new edition review. Recheck aggregation order, thresholds, cutoff precision, ranking behavior, primary selection, and assessment semantics against source. A newly implemented classical distillation would require substantial revision of Chapters 7–8 and the memorandum, not merely changing a caption.
