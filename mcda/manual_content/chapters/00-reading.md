# How to use this book {.unnumbered #reading}

{{status}}

Multiple-criteria decision analysis provides a way to examine choices when several objectives matter and their implications conflict. A recommendation depends on how alternatives perform, which differences matter, and what tradeoffs the decision owner accepts. MCDA makes those ingredients explicit so that a conclusion can be explained, challenged, and revised.

This book teaches the concepts and practical workflow of MCDA. You will learn to frame a decision, build criteria, distinguish evidence from preferences, compare additive and outranking models, investigate disagreement and sensitivity, and preserve the reasoning behind a recommendation. The executable examples use `mcda`. MCDA, without code formatting, means the field of multiple-criteria decision analysis; the software implements the methods covered here.

The chapters follow the construction of a decision model. A small fictional office case supplies a common set of numbers so that calculations can be checked across chapters. You need no interest or expertise in property selection. The learning objective is to construct and question your own model, whether its alternatives are suppliers, equipment, software systems, or other feasible actions. Application sections explain which modeling questions transfer and which inputs must be defined afresh.

The case, people, measurements, scores, and preference judgments are authored teaching inputs. No office search or stakeholder workshop took place. Numbers described as quotes or commute estimates have those *roles within the fictional case*; they are not evidence about actual commercial property or travel. Every generated numerical exhibit belongs to that case.

The mathematical development starts with sets, preference relations, and elementary algebra, then derives the assumptions and consequences of the models. Summations mean adding terms; products mean multiplying them. Derivatives appear only where they clarify marginal tradeoffs, with an equivalent finite-change interpretation. Each object is defined before use. You do not need to write Python to reproduce the book. Commands appear in shell listings; the actual calculation is handled by the package. Appendices provide notation, complete setup listings, an artifact map, reproduction instructions, and an optional appendix of exercises with worked answers.

Create the example project and enter its directory once with `cd office_choice`. Later commands automatically find that project, including when you work from a subdirectory. The PDF highlights shell commands in blue, options in teal, quoted strings in green, and comments in gray. The same examples use shell-tagged code blocks in Markdown.

## The workflow you will learn

Begin with the decision and its owner. Define feasible alternatives and the criteria by which they will be compared. Record performance evidence separately from judgments about tradeoffs. Choose an analysis method whose assumptions you can defend, inspect its result, and test the assumptions that could change the conclusion. A recommendation then connects the analytical evidence to the original decision.

| Stage | Modeling question | Software work |
| --- | --- | --- |
| Frame | Who decides, among which actions, over what horizon? | Initialize a project; record participants and alternatives |
| Define | What does performance mean on each dimension? | Create criteria, directions, units, and groups |
| Supply | What evidence supports each comparison? | Record performance and provenance; inspect coverage |
| Express preferences | Which changes matter, and how? | Record weights and, for outranking, thresholds |
| Analyze | Which comparisons follow from these assumptions? | Run the selected primary method and labeled comparisons |
| Challenge | Which evidence or judgments could change the result? | Preserve perspective and sensitivity analyses |
| Recommend | What action is supported, and what remains unresolved? | Inspect the report guide and author the narrative |

These stages can lead back to earlier work. A sensitivity result may expose a poorly defined criterion; disagreement may reveal that participants were considering different decision horizons. `mcda guide` and `mcda next` help inspect project state as that work proceeds. Their suggested next steps need the analyst's interpretation of the decision.

## Reading routes

Read Chapters 1–5 to understand the decision brief, evidence, weights, and additive recommendation. Read Chapters 6–8 before interpreting an outranking result. Read Chapters 9–12 before presenting a group conclusion. Appendix A collects notation and additional derivations. All optional exercises and their worked answers are together in Appendix E; no chapter ends with assigned problems.

An agent helping a person should read Chapter 1 before proposing alternatives, Chapter 2 before naming criteria, Chapter 4 before requesting weights, Chapter 6 before requesting thresholds, and Chapter 12 before writing a recommendation. Chapter 11 explains how to distinguish human judgment from an assessment generated by a model. An agent can automate arithmetic and record keeping; the user still needs intelligible questions about the substantive decision.

Three recurring callouts separate different kinds of claim. **Method** introduces a modeling idea. **In this implementation** describes behavior checked against the package. **Judgment required** identifies a choice for the analyst or decision owner. A mathematical operation can be completely specified while the justification for using it remains unsettled.

## The edition contract

This edition targets MCDA 0.1.0. The build manifest records the installed version, source hashes, dependency versions, optional Git revision, and exact commands. A version number alone is insufficient when a working checkout contains modifications. Source hashes preserve the inspected implementation even when no Git checkout accompanies an installed wheel.

The command `--method electre-iii` calculates a credibility matrix and then **the package's simplified outranking ranking**. It does not implement independent classical ascending and descending ELECTRE III distillations. Its result contains two arrays named `ascending` and `descending`, but they copy the same graph-layer sequence. Chapter 8 explains the distinction. Throughout this book, the pairwise matrix is essential evidence; a rank-group number cannot replace it.

The baseline declares outranking as primary because the fictional brief gives severe comparative disadvantages special importance. Weighted sum is the alternative-method comparison. This is an authored modeling choice. It is neither evidence of stakeholder consensus nor a universal reason to prefer outranking.

## Reproduce first, then adapt

Install MCDA into your chosen Python environment using the package's installation instructions. From a source checkout, `python -m pip install .` installs the package. Once its dependencies are installed, the core book build needs neither credentials nor network access:

```sh
mcda docs manual --output-dir build/mcda-manual
mcda docs manual --output-dir build/mcda-manual-pdf --pdf
mcda docs manual --output-dir build/mcda-manual-sources --sources-only
```

Choose a different new directory for each invocation. The builder refuses an existing directory. The first command executes the examples and writes a readable Markdown book. The PDF command additionally needs Pandoc, pdflatex, makeindex, and the LaTeX packages documented in Appendix D. Source-only mode exports reading and editing material without running analyses. Its numerical inserts say that they were not executed.

The output includes a baseline `study/`, isolated `scenarios/`, `results.json`, full command logs, figure coordinates, generated tables, and `writeup/report.md`. The latter is the book's authored teaching memorandum. MCDA's application-level report commands supply evidence and a skeleton; they do not write that narrative or compile a user's report.

{{edsl-status}}

## A map from questions to evidence

| Question | Read | Inspect |
| --- | --- | --- |
| What may we choose? | Chapters 1–2 | Alternatives, criteria, case brief |
| Which inputs are supported? | Chapter 3 | Performance records, provenance, coverage |
| What do the weights mean? | Chapter 4 | Raw allocations, hierarchy, resolved weights |
| What does compensation imply? | Chapter 5 | Normalization, contributions, additive scores |
| What defeats an outranking claim? | Chapters 6–7 | Thresholds, concordance, credibility |
| What does a rank group mean? | Chapter 8 | Pairwise relations and graph routine |
| Could a different perspective change it? | Chapters 9–10 | Explicitly labeled scenario results |
| How would real inputs enter? | Chapter 11 | Assessment manifest and native EP packages |
| What can we recommend? | Chapter 12 | Selected primary and authored memorandum |

Use the table to move between explanation and evidence. A successful build shows that the commands produced the exhibits under the recorded inputs. It cannot establish that a real organization should accept those inputs. The remainder of the book teaches how to examine that second question.
