# All marker work, on against off: 288 games

**Verdict: the marker work loses.** With all of it on, side A scored **-109 ±46 VP a game** against the same head with all of it off. That is about 2.4 standard errors: not noise.

- Side A won 127 games and lost 161. Pairs better / worse / even: 63 / 75 / 6. The work changes almost every game.
- The loss is in kills (-60 a game) and objectives (-46 a game). Marker holds are almost the same on both sides, so the objective gap is not from holding markers less.
- The biggest losses are in Upon the Field of Glory (-250 a game) and Encirclement (-168).

## Set-up

- **Build:** 5fd14071 (branch claude/project-thread-goduf0) = tonight's landing head 8e68d7a9b8 plus the marker head cfc09d2a (st9mez), merged by the landing worker.
- **Both sides:** the new turn, simple pricing (the 64-name list, as the test site).
- **Side A:** all marker work on (HOLDERS BY POINTS, MARKER BY POINTS, NON-CORE BY POINTS).
- **Side B:** all three off, so it keeps the old 210-point line, the round-5 line and the 60% hand-over. This is NOT the safe landing head 5a173634, which already has marker by points and non-core by points on.
- **Rules off:** 132 a round: 129 for both sides plus the three marker rules for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 23:30 to 23:45 UTC for 47 parts. Part 47 could not start (too many sessions at once); I played its rounds 47 and 95 myself from 00:35 to 00:44 UTC on the same build and script.

### Checked for every round, by script (scripts/check_rounds.py, check-rounds-output.txt)

**All 96 rounds passed:**
- the round carries commit 5fd14071 and has 3 games;
- its rules-off file has exactly the three marker rules @ side B;
- HOLDERS BY POINTS rows come from side A only;
- both sides wrote new-turn rows in every game.

Three games had no HOLDERS BY POINTS row on side A at all (rounds 16, 55, 81), which is allowed. Parts 14 and 18 had described their sides wrongly in their replies; the files and logs show the right set-up.

## Margin

| | VP a game |
|---|---|
| All marker work on (A) against off (B) | **-109 ±46** |
| Pairs better / worse / even | 63 / 75 / 6 |
| Games won by A / lost | 127 / 161 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 675 | 735 | -60 |
| Objectives | 563 | 608 | -46 |
| General and Battle Standard | 38 | 41 | -3 |

| Scenario | Games | Margin A - B a game | of it, objectives |
|---|---|---|---|
| Upon the Field of Glory | 58 | **-250** | -129 |
| Encirclement | 46 | **-168** | -30 |
| Drawn Battlelines | 58 | -86 | -63 |
| King of the Hill | 40 | -55 | +64 |
| Close Quarters | 32 | -31 | -9 |
| A Chance Encounter | 54 | -17 | -53 |

## Markers

| | A (on) | B (off) |
|---|---|---|
| Marker holds (a unit scoring a marker at a turn end) | 1,796 | 1,820 |
| Points those holds name | 70,940 | 70,160 |
| HOLDERS BY POINTS rows (CHANGED) | 2,093 (1,439) | 0 |
| Dear units (210+ points) that held a marker | 110 | 105 |
| of them gave up VP by game end / VP given up | 34 / 9,708 | 22 / 6,384 |

Marker turn ends held by nobody (both sides together): 4,000 of 7,584.

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,482 | 1,502 |
| Made contact | 1,039 | 1,040 |
| **Standing count:** set up twice running without charging | 247 (0.86 a game) | 288 (1.00) |
| **Standing count:** picks priced above twice the unit's own points | 492 (1.71 a game) | 609 (2.11) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.3 | 1.2 |
| Slowest plan in a game, median | 2.7 | 2.6 |
| Plan seconds a game, median | 8.9 | 8.4 |

## What is not checked

- **Why** the kills and objectives are lost. The marker holds are level, so the loss is likely in what the units given a marker stop doing, or where they stand, but no game was looked at by eye.
- **"Dear units lost while on a marker"** is counted as: a 210+ point unit that held a marker at least once and gave up VP by the end of the game, from any cause. It is not "lost while standing on it".
- **"Marker holds" counts every objective record with a marker number;** King of the Hill's hill and other scenario objectives may be in it.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/markers-288-2026-12-02/. It holds merge-output.txt, markers-output.txt, extra-output.txt, check-rounds-output.txt, trial.md and scripts/ (markers.py, check_rounds.py, extra.py).
- **Replays:** branch claude/project-thread-jn1klg, commit 556fd9b17e (mk-* folders, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch (commit in INDEX.md, batches/markers-288-2026-12-02).
