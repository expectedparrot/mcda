# Collect human and model-assisted assessments {#assessments}

How could a real study obtain the inputs that the teaching example authors directly? The first route is a human workshop with reviewed data entry. The second is a model-assisted performance assessment whose questions, context, results, and provenance are inspected before use. Neither route removes the need to define the decision or defend the meaning of its scores.

The current assessment builder elicits *performance*. It does not elicit weights, thresholds, or acceptance of the final recommendation. Those remain distinct inputs and judgments. A complete set of numerical answers cannot be presented as agreement about the decision model.

{{edsl-status}}

## A human workshop route

Begin with the brief and criteria dictionary. Review shared facts such as comparable cost quotes and commute estimates before asking people to assess judgment criteria. Show rubric anchors and ask assessors to record the features supporting their score. Permit a missing assessment or abstention when evidence is insufficient. Do not pressure participants to invent a number merely to complete a grid.

Next elicit preferences with the method-specific questions from Chapters 4 and 6. A participant can accept a performance estimate while disagreeing with its importance or with the opposition it should create in a comparison. Preserve those as separate records. Revisit any group aggregation rule before describing its output as the group's adopted parameters.

Direct entry through `perf set`, `weights set`, and `thresholds set` produces an auditable record of supplied judgments. It does not authenticate the identity of a real participant or document informed agreement by itself. In a real workflow, retain the appropriate supporting evidence and review process alongside the software project. This book does not claim that a fictional name in the participant table constitutes consent.

## What MCDA builds for EDSL

The assessment command turns participants into EDSL Agents, alternatives into Scenarios, and selected leaf criteria into numerical questions. A participant ID is carried in agent traits, and an alternative ID is carried in the scenario. These fields allow ingestion to attribute answers to the expected grid.

The book selects only `space_quality` and `lease_flexibility`. Annual cost and commute are already directly supplied shared inputs in the optional project's setup. Selecting the two judgment criteria prevents a model-assisted route from unnecessarily replacing those factual-role entries.

```sh
mcda assessment build --id authored --criteria space_quality,lease_flexibility
mcda assessment show authored
```

The returned manifest describes 12 expected interviews: three participants times four alternatives. With two questions per interview, it expects 24 answers. Inspect both counts and the actual Jobs path before any external execution. A change in selected criteria or registered entities should change the manifest in an explainable way.

## Inspect what the question actually says

The current prompt includes the criterion's name and unit, the alternative's name, and its description. It does not automatically incorporate every authored criterion description or rubric field. A score range written in the unit label also does not necessarily establish an enforced numerical bound.

The book puts the shared teaching rubrics in the alternative description, a field supported by the generated prompt. The optional build loads the actual Jobs package and archives its survey and scenarios in `edsl/jobs-inspection.json`. It checks that the rubric text reached the prompt-visible scenario description. The inspection is about the actual serialized artifact, not an imagined question reconstructed from the intended inputs.

An analyst should examine whether the prompt supplies enough evidence to apply the rubric. The baseline office table contains authored final scores, but a real model-assisted assessment would need factual descriptions of features and contract provisions. Without them, asking for a number may elicit an unsupported impression. Completing the job cannot validate the rubric, the sufficiency of context, or representativeness of simulated perspectives.

**Judgment required.** Decide which tasks a model can usefully assist and which require verified human or documentary evidence. Preserve model-generated judgment as such; do not relabel it as a measured fact.

## The external execution boundary

In an authorized real workflow, the returned handoff has this form:

```sh
ep run '<jobs.ep path returned by assessment build>' --output '<results.ep path>'
mcda assessment ingest authored --results '<results.ep path>'
```

These are external-execution instructions, not executable blocks in the book build. MCDA constructs durable Jobs and ingests durable Results. EDSL manages credentials and model execution. The companion book never runs inference, publishes a survey, recruits participants, or sends a model request while building.

The optional branch instead constructs native EDSL Results locally from authored answers. It uses actual `Result` and `Results` objects and native Git-package serialization. No fake `.ep` extension is placed on JSON. A nonexecuting test model object supplies required serialization metadata; no model is called. The provenance file explicitly identifies the answers as authored fictional teaching values.

## Complete-by-default ingestion

The optional valid package covers every expected participant-alternative-criterion cell. Ingestion validates the grid before appending performance observations. It reports observed and expected interview and answer counts, missing cells, provenance problems, and whether coverage is complete.

The build verifies 24 observed answers out of 24 expected. Cost and commute remain separate direct entries. The resulting optional project can then run the same analyses, while the source Results package and assessment manifest remain audit evidence. A source package should not be discarded simply because its values now appear in performance records.

The current ingestion supports nested and flattened Results representations. Attribution depends on the expected participant and alternative identities. The mere presence of a numeric answer is insufficient: it must belong to a recognized cell, occur once, and satisfy the complete expected grid under the default route.

## Three rejected packages

The first invalid package omits one answer while retaining the surrounding interview. That is a missing cell even though the interview count can remain complete. The second duplicates an interview, creating duplicate criterion cells. The third changes one participant ID to an unknown identity. Each is saved as a separate native Results artifact and ingested under a declared expected-failure test.

The builder checks that each command fails and that both the prior performance files and assessment manifest remain byte-for-byte unchanged. It archives the structured errors, coverage details, and invalid packages. These are actual rejection examples, not prose claims that validation probably would occur.

No `--allow-partial` flag is used. That option is reserved for an explicitly intended incomplete import. It would change the acceptance contract and must not be used to make a failing demonstration appear complete. If the user intends to preserve an incomplete set, the report should retain the resulting warning and exact coverage.

## What this route does not establish

A successful native roundtrip demonstrates packaging, attribution, coverage validation, and local ingestion for the recorded EDSL version. It does not verify model quality, recruitment, a hosted human survey, automatic weight elicitation, automatic threshold elicitation, or stakeholder agreement. Those would require their own workflow and evidence.

A range label such as score 0–100 can guide a prompt while still requiring postresponse review. The book's teaching-input validator protects its fixtures, but those protections must not be attributed to every production ingestion path. If a real study needs stronger bounded-answer validation, test that requirement against the actual software and specify any extension separately.

## Plan assessment coverage before execution

For a new project, identify which criteria already have evidence and which need assessment. If a software benchmark supplies measured latency, record that evidence directly. A structured review of usability may need a separate rubric and participant-specific answers. Build an assessment for the criteria that require it, then inspect the generated questions and expected participant-by-alternative coverage.

The names and descriptions in the project become context for the assessment, so review whether they provide enough information to apply the rubric. After receiving answers, check identity, completeness, and substantive support. Successful ingestion establishes that the package accepted the submitted grid; the analyst still has to decide whether its contents are usable evidence.
