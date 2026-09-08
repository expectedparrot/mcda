# Executed command transcript {#appendix-transcript}

The following blocks are the authoritative baseline setup and analysis commands. All values, rubrics, and perspectives are fictional. The builder reads the literal commands from `listings.md`, tokenizes each line without a shell, binds the study directory, and invokes the real CLI implementation from the working directory shown by the listings. These printed blocks are expanded from that same source, so the executable setup is not independently maintained in two places.

`office_choice` is the example directory name. Run `mcda init office_choice`, then `cd office_choice` once before the remaining blocks. In an automated build, this directory is bound to the output's `study/`; scenario projects receive their own bindings. The controlled `cd` step changes the runner's working directory without invoking a shell. Later setup commands use MCDA's normal directory discovery. The complete machine log records actual argv, cwd, project, duration, stdout, stderr, parsed envelope, expected-failure status, artifacts, and analysis input-state hashes. The readable `commands.txt` includes substantive baseline commands with their resolved paths. Agent-control `guide` and `next` checks are in the machine log; they are intentionally omitted from repeated setup listings where they add no teaching content.

Source-only builds print these commands as reading material. They do not claim the commands were executed in that export. Their generated numerical inserts are explicitly absent. External `ep run` examples in Chapter 11 are instructional and are never parsed as executable blocks.

## Decision, participants, and alternatives

{{listing:decision}}

The alternative descriptions carry prompt-visible rubric context for the optional assessment route. They are not model answers or evidence that any real inspection occurred. Participant traits identify perspectives; years of experience or other weighting traits are not fabricated for the baseline.

## Criteria

{{listing:criteria}}

Only leaves receive performance and threshold records. The Financial group has a single child in the baseline. The two-child hierarchy exercise uses a separate project and its own complete realized commands.

## Performance observations

{{listing:performance}}

Repeated records make each participant's perspective complete. The source and comment fields preserve that each repeated value is a common authored input. They must not be counted as independent measurements.

## Raw preference allocations

{{listing:weights}}

The allocations are direct authored inputs. A label documenting an elicitation method is provenance, not an elicitation algorithm. A real swing workflow must retain the reference ranges and the judgments that justify its values.

## Additive comparison

{{listing:weighted}}

The explicit `alternative-method` role is part of the model contract. The saved analysis is not primary merely because it is the first run.

## Thresholds

{{listing:thresholds}}

Each participant receives the same baseline threshold vector. Disabled flexibility veto is explicit rather than encoded as zero or an arbitrary huge number.

## Primary outranking analysis

{{listing:outranking}}

The build follows this with `report guide` and `report template`, saving both returned artifacts. Its author-written memorandum uses those evidence references and generated values.

## Scenario transcript map

Scenario helper loops generate repeated ordinary commands. Their declared grids are fixed before execution and their complete realized argv appear in each scenario's `commands.json`. The root `results.json` indexes every run with a stable key, exact cutoff, aggregation strategies, role, result path, and command index.

| Scenario | Exact change or grid | Result key pattern |
| --- | --- | --- |
| `reference_removed` | Rebuild without Current | `reference_removed.<method>` |
| `status_quo_available` | Tag Current as candidate | `status_quo_available.<method>` |
| `weight_grid` | Cost 0.100–0.600 by 0.025 | `weight_grid.w100` through `w600`, both methods |
| `lambda_grid` | 0.55–1.00 by 0.05 | `lambda_grid.l055` through `l100` |
| `commute_veto` | 12, 20, 30, disabled | `commute_veto.v12`, `v20`, `v30`, `vNone` |
| `joint_grid` | Cost 0.20/0.30/0.40 × veto 12/20/30 | Named weight/veto pairs, both methods |
| `revised_quote` | Downtown 620 → 560 | Original and corrected, both methods |
| `participants` | Three complete perspectives and component-only runs | Participant and component in key |
| `aggregation_scale` | Bob's raw allocations multiplied by ten | Original, rescaled pooled, Bob alone |
| `mixed_veto` | Alice disables commute veto | Both methods; warning retained |
| `missing_evidence` | Omit Alice's Downtown quality | Both methods; report coverage checked |
| `abstention` | Same cell deliberately abstained | Both methods; reason retained |
| `hierarchy` | Rent/services children under Financial | Separate weighted example |

Boundary and cycle exercises are teaching helper calls rather than office CLI projects. They live in `teaching-checks/` and are identified in the scenario index. Optional native EDSL artifacts and rejection commands live in `edsl/`. This separation keeps a deliberately constructed graph or malformed package from masquerading as a normal office observation.
