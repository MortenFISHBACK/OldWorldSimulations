# His best chargers, on against off: 288 games (landing head 8e68d7a9)

**Setting first: this batch ran on the landing head 8e68d7a9, where MARKER BY POINTS and NON-CORE BY POINTS are ON for both sides.** That is not what was pushed to main tonight (8fee9c33 has no marker work). The same 288 on main as pushed follows in its own report (bestchargers-main-288-2026-12-03).

**Verdict: a gain.** With his best chargers on, side A scored **+80 ±35 VP a game** against the same head with it off. That is about 2.3 standard errors.

- Side A won 153 games and lost 135. Pairs better / worse / even: 57 / 43 / 44.
- The gain is in objectives (+50 a game) and kills (+27 a game).
- HIS BEST CHARGERS wrote 556 rows, 183 of them CHANGED; it is named on 3,079 danger lines on side A.

## Set-up

- **Build:** 8e68d7a9 (branch claude/project-thread-goduf0): main 1e06711 + tonight's bug and opponent branches + struck first + st9mez 5a173634 (marker by points and non-core by points on, hand-over off) + 7zo1x3 (joint fight fix, his best chargers) + qik8iq.
- **Both sides:** the new turn, simple pricing (the 64-name list), OWWT_HIS_BEST_CHARGERS=on.
- **Side B:** his-best-chargers switched off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus HIS BEST CHARGERS for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (scripts/check_rounds.py):** all 96 passed: commit 8e68d7a9, 3 games, the switch on side B only, HIS BEST CHARGERS rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 00:59 to 01:25 UTC. Part 48 could not start (too many sessions at once); I played its rounds 48 and 96 myself on the same build and script.

## Margin

| | VP a game |
|---|---|
| His best chargers on (A) against off (B) | **+80 ±35** |
| Pairs better / worse / even | 57 / 43 / 44 |
| Games won by A / lost | 153 / 135 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 702 | 675 | +27 |
| Objectives | 612 | 562 | +50 |
| General and Battle Standard | 38 | 35 | +3 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,491 | 1,478 |
| Made contact | 1,074 | 1,053 |
| **Standing count:** set up twice running without charging | 276 (0.96 a game) | 266 (0.92) |
| **Standing count:** picks priced above twice the unit's own points | 610 (2.12 a game) | 605 (2.10) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.3 | 1.3 |
| Slowest plan in a game, median | 2.6 | 2.7 |
| Plan seconds a game, median | 8.8 | 8.6 |

## What is not checked

- **Why objectives gain most.** No game was looked at by eye.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/bestchargers-288-2026-12-03/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, trial.md and scripts/.
