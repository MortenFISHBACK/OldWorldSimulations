# Approach under fire, on against off: 288 games

**Verdict: no measurable effect on the score, and the turn is slower.** With approach under fire on, side A scored **+5 ±47 VP a game** against the same build with it off. Hunt after his step was on for both sides, so only the approach is measured. Total thinking time rose by **9%**.

- **It prices most approaches:** APPROACH UNDER FIRE wrote 9,923 rows on side A (about 34 a game) and changed the pick in 1,354 (about 5 a game).
- **Fewer charges:** 1,466 declared against 1,533, contacts 1,082 against 1,100.
- **Moves not made as priced rose:** NOT AS PRICED 588 against 354.
- **Units that set up twice running without charging rose:** 324 against 271.
- **Thinking time:** a typical computer turn 8.7 s against 8.3 s (+0.4 s); the slowest tenth 18.9 s against 16.9 s (+1.9 s); the slowest turn 93.5 s against 50.5 s.

## Set-up

- **Build:** fbf55242 (branch claude/project-thread-ryatqu), on top of hunt after his step (wa18z9 d96dfd73), on main 0bda69e1.
- **Both sides:** the new turn, simple pricing (the 64-name list), and **hunt after his step ON** (on in simulations by default; not in the off list for either side).
- **Side B:** approach-under-fire off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus APPROACH UNDER FIRE for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit fbf55242, 3 games, the switch on side B only, APPROACH UNDER FIRE rows from side A only, new-turn rows from both sides in every game. HUNT AFTER HIS STEP rows came from both sides (1,581 and 1,615).
  - Rounds 14 and 62, which part 14 named "new turn mine" and "opponent", were checked by name: both sides wrote CHARGE NOW JOB, HUNT and SET UP rows in all six games.
  - Parts 11, 13, 14, 17, 23, 24 and 44 reported failed pushes to simulation-data. That does not touch the results, which come from each round's batch.tgz on the mount; all 288 games are in the merge and on the replay page.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 06:08 to 06:26 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Approach under fire on (A) against off (B) | **+5 ±47** |
| Pairs better / worse / even | 74 / 70 / 0 |
| Games won by A / lost | 152 / 136 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 719 | 709 | +10 |
| Objectives | 568 | 575 | -7 |
| General and Battle Standard | 43 | 41 | +2 |

## The rows

| | A (on) | B (off) |
|---|---|---|
| APPROACH UNDER FIRE rows | 9,923 | 0 |
| of them CHANGED | 1,354 | |
| HUNT AFTER HIS STEP rows (CHANGED) | 1,581 (1,287) | 1,615 (1,297) |

Examples: "marches off, then marches off to charge Razorgor 3 the turn after next (75%): the fight adds ~26.5 VP ... out of his shots at the first stop, CHANGED: +26.5 VP v +0.0 VP instead of wait"; "Gors: no hunt or set-up (its approach is priced as a line); without the shots counted it would hunt Gnoblar Fighters 1 (31%, ~12 VP)".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,466 | 1,533 |
| Made contact | 1,082 | 1,100 |
| Hunts | 1,527 | 1,549 |
| Hunts that came off (charged that target the next turn) | 372 | 365 |
| NOT AS PRICED lines | 588 | 354 |
| **Standing count:** set up twice running without charging | 324 (1.12 a game) | 271 (0.94) |
| **Standing count:** picks priced above twice the unit's own points | 651 (2.26 a game) | 601 (2.09) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

The build thread measured about 1 to 1.7 s more a turn on game 514, so this is counted in detail. Each side played 2,016 computer turns.

| | A (on) | B (off) |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.7 | 8.3 |
| A computer turn, mean | 9.8 | 9.0 |
| A computer turn, 90th of 100 | 18.9 | 16.9 |
| A computer turn, 99th of 100 | 33.0 | 28.9 |
| Slowest turn | 93.5 | 50.5 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.9 | 8.6 |
| Total thinking time, all turns | 5.51 h | 5.05 h |

So the cost is about 0.8 s a turn on average and lands mostly on the slow turns, close to what the build thread measured.

## What is not checked

- **Why NOT AS PRICED rose by 234** with approach under fire on. Its multi-stop approach (march, then wheel and march) may be priced as a line the move list cannot make in one go; not traced.
- **Why units that set up twice without charging rose by 53.**
- **Units lost to shooting while approaching** were not counted; the logs would need each loss tied to a unit on an approach.
- **The 93.5 s turn.**
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/approach-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, approach-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit f65d1efa4f (af-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit ae7bfdf.
