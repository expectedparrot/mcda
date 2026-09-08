# Executable source listings

These authored commands are the baseline definition. Create `office_choice`, then enter it once with `cd office_choice`. Subsequent commands use MCDA project discovery. The builder binds this directory name to its isolated study and never executes a shell. All values and perspectives are fictional.

## decision

```mcda-exec id=decision
mcda init office_choice --description 'Fictional office choice for a three-year occupancy. Renewal unavailable; current office is a reference.'
cd office_choice
mcda participant add alice 'Alice Rivera'
mcda participant add bob 'Bob Chen'
mcda participant add carol 'Carol Singh'
mcda participant set-trait alice role '"operations"'
mcda participant set-trait bob role '"engineering"'
mcda participant set-trait carol role '"finance"'
mcda alt add downtown_loft 'Downtown Loft' --type candidate --description 'Fictional teaching rubric. Quality: 0 unusable, 25 major defects, 50 basic usable rooms, 75 good daylight/acoustics/accessibility, 100 excellent across all dimensions. Flexibility: 0 no break/sublet/resize rights, 25 narrow rights with high penalties, 50 one usable right, 75 multiple usable rights with moderate notice, 100 broad rights with low penalties. Interpolate only after reviewing interval judgments; verify actual lease terms separately.'
mcda alt add midtown_suite 'Midtown Suite' --type candidate --description 'Fictional teaching rubric. Quality: 0 unusable, 25 major defects, 50 basic usable rooms, 75 good daylight/acoustics/accessibility, 100 excellent across all dimensions. Flexibility: 0 no break/sublet/resize rights, 25 narrow rights with high penalties, 50 one usable right, 75 multiple usable rights with moderate notice, 100 broad rights with low penalties. Interpolate only after reviewing interval judgments; verify actual lease terms separately.'
mcda alt add suburban_campus 'Suburban Campus' --type candidate --description 'Fictional teaching rubric. Quality: 0 unusable, 25 major defects, 50 basic usable rooms, 75 good daylight/acoustics/accessibility, 100 excellent across all dimensions. Flexibility: 0 no break/sublet/resize rights, 25 narrow rights with high penalties, 50 one usable right, 75 multiple usable rights with moderate notice, 100 broad rights with low penalties. Interpolate only after reviewing interval judgments; verify actual lease terms separately.'
mcda alt add current_office 'Current Office' --type reference --description 'Fictional teaching rubric. Quality: 0 unusable, 25 major defects, 50 basic usable rooms, 75 good daylight/acoustics/accessibility, 100 excellent across all dimensions. Flexibility: 0 no break/sublet/resize rights, 25 narrow rights with high penalties, 50 one usable right, 75 multiple usable rights with moderate notice, 100 broad rights with low penalties. Interpolate only after reviewing interval judgments; verify actual lease terms separately.'
```

## criteria

```mcda-exec id=criteria
mcda crit add-group financial Financial
mcda crit add annual_cost 'Annual cost' --direction min --unit 'thousands USD per year' --parent financial
mcda crit add commute_time 'Commute time' --direction min --unit 'average minutes'
mcda crit add space_quality 'Space quality' --direction max --unit 'score 0-100'
mcda crit add lease_flexibility 'Lease flexibility' --direction max --unit 'score 0-100'
```

## performance

```mcda-exec id=performance
mcda perf set alice downtown_loft annual_cost 620 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice downtown_loft commute_time 28 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice downtown_loft space_quality 92 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice downtown_loft lease_flexibility 55 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice midtown_suite annual_cost 500 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice midtown_suite commute_time 35 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice midtown_suite space_quality 80 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice midtown_suite lease_flexibility 70 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice suburban_campus annual_cost 390 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice suburban_campus commute_time 52 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice suburban_campus space_quality 72 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice suburban_campus lease_flexibility 88 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice current_office annual_cost 540 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice current_office commute_time 38 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice current_office space_quality 68 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set alice current_office lease_flexibility 45 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob downtown_loft annual_cost 620 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob downtown_loft commute_time 28 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob downtown_loft space_quality 92 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob downtown_loft lease_flexibility 55 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob midtown_suite annual_cost 500 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob midtown_suite commute_time 35 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob midtown_suite space_quality 80 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob midtown_suite lease_flexibility 70 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob suburban_campus annual_cost 390 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob suburban_campus commute_time 52 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob suburban_campus space_quality 72 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob suburban_campus lease_flexibility 88 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob current_office annual_cost 540 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob current_office commute_time 38 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob current_office space_quality 68 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set bob current_office lease_flexibility 45 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol downtown_loft annual_cost 620 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol downtown_loft commute_time 28 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol downtown_loft space_quality 92 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol downtown_loft lease_flexibility 55 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol midtown_suite annual_cost 500 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol midtown_suite commute_time 35 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol midtown_suite space_quality 80 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol midtown_suite lease_flexibility 70 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol suburban_campus annual_cost 390 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol suburban_campus commute_time 52 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol suburban_campus space_quality 72 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol suburban_campus lease_flexibility 88 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol current_office annual_cost 540 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol current_office commute_time 38 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol current_office space_quality 68 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
mcda perf set carol current_office lease_flexibility 45 --confidence 1 --source fictional-authored --comment 'One shared teaching value, repeated across perspectives; no independent measurement.'
```

## weights

```mcda-exec id=weights
mcda weights set alice financial 30 --confidence 1 --method direct
mcda weights set alice commute_time 25 --confidence 1 --method direct
mcda weights set alice space_quality 30 --confidence 1 --method direct
mcda weights set alice lease_flexibility 15 --confidence 1 --method direct
mcda weights set alice annual_cost 1 --confidence 1 --method direct
mcda weights set bob financial 20 --confidence 1 --method direct
mcda weights set bob commute_time 35 --confidence 1 --method direct
mcda weights set bob space_quality 30 --confidence 1 --method direct
mcda weights set bob lease_flexibility 15 --confidence 1 --method direct
mcda weights set bob annual_cost 1 --confidence 1 --method direct
mcda weights set carol financial 40 --confidence 1 --method direct
mcda weights set carol commute_time 20 --confidence 1 --method direct
mcda weights set carol space_quality 25 --confidence 1 --method direct
mcda weights set carol lease_flexibility 15 --confidence 1 --method direct
mcda weights set carol annual_cost 1 --confidence 1 --method direct
```

## weighted

```mcda-exec id=weighted
mcda analyze run --method weighted-sum --role alternative-method --weights-from median --perf-from confidence-weighted-mean --thresholds-from median --lambda 0.75
```

## thresholds

```mcda-exec id=thresholds
mcda thresholds set alice annual_cost --q 25 --p 75 --v 175
mcda thresholds set alice commute_time --q 3 --p 8 --v 20
mcda thresholds set alice space_quality --q 5 --p 15 --v 35
mcda thresholds set alice lease_flexibility --q 5 --p 15 --no-veto
mcda thresholds set bob annual_cost --q 25 --p 75 --v 175
mcda thresholds set bob commute_time --q 3 --p 8 --v 20
mcda thresholds set bob space_quality --q 5 --p 15 --v 35
mcda thresholds set bob lease_flexibility --q 5 --p 15 --no-veto
mcda thresholds set carol annual_cost --q 25 --p 75 --v 175
mcda thresholds set carol commute_time --q 3 --p 8 --v 20
mcda thresholds set carol space_quality --q 5 --p 15 --v 35
mcda thresholds set carol lease_flexibility --q 5 --p 15 --no-veto
```

## outranking

```mcda-exec id=outranking
mcda analyze run --method electre-iii --role primary --weights-from median --perf-from confidence-weighted-mean --thresholds-from median --lambda 0.75
```
