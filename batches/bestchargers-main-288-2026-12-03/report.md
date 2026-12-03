# His best chargers, on against off, on main as pushed: 288 games

**Verdict: no clear difference on the build Morten plays.** With his best chargers on, side A scored **+16 ±36 VP a game** against the same build with it off. That is within the noise.

- Side A won 143 games and lost 145. Pairs better / worse / even: 52 / 52 / 40.
- On the landing head 8e68d7a9, where marker by points and non-core by points were on for both sides, the same switch gave **+80 ±35** (bestchargers-288-2026-12-03). On main as pushed (no marker work) the gain does not show.
- HIS BEST CHARGERS wrote 526 rows, 163 of them CHANGED; it is named on 3,104 danger lines on side A.

## Set-up

- **Build:** 8fee9c33 = main as pushed on 2026-12-03 (no marker work: the 210-point line, the round-5 line and the 60% hand-over are in force).
- **Both sides:** the new turn, simple pricing (the 64-name list), OWWT_HIS_BEST_CHARGERS=on.
- **Side B:** his-best-chargers switched off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus HIS BEST CHARGERS for side B only.
- **Checked for every round by script (scripts/check_rounds.py):** all 96 passed: commit 8fee9c33, 3 games, the switch on side B only, HIS BEST CHARGERS rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 01:27 to 02:03 UTC. I sent parts 1-20; the coordinator sent 21-47 after I hit the daily message limit; parts 8 and 48 played in my own container.

## Margin

| | VP a game |
|---|---|
| His best chargers on (A) against off (B), main 8fee9c33 | **+16 ±36** |
| The same on the landing head 8e68d7a9 (marker rules on) | +80 ±35 |
| Pairs better / worse / even | 52 / 52 / 40 |
| Games won by A / lost | 143 / 145 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 716 | 696 | +21 |
| Objectives | 579 | 586 | -7 |
| General and Battle Standard | 40 | 37 | +2 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,488 | 1,473 |
| Made contact | 1,049 | 1,026 |
| **Standing count:** set up twice running without charging | 265 (0.92 a game) | 247 (0.86) |
| **Standing count:** picks priced above twice the unit's own points | 592 (2.06 a game) | 639 (2.22) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.2 | 1.2 |
| Slowest plan in a game, median | 2.6 | 2.6 |
| Plan seconds a game, median | 8.2 | 8.3 |

## What is not checked

- **Why the two heads differ** (+80 with the marker rules on, +16 without). The gap between the two results is about 1.3 standard errors of the difference, so it may be partly noise. No game was looked at by eye.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/bestchargers-main-288-2026-12-03/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, trial.md, start-message.txt and scripts/.
