# Baggage train guard job, on against off: 288 games

**Verdict: no measurable effect, because the job is rare.** With the guard job on, side A scored **-17 ±26 VP a game** against the same build with it off, which is under one standard error.

- The job was taken **59 times in 288 games**, about once every five games, by 43 different units.
- **Trains lost:** side A (guard on) lost its train 45 times, side B 40 times. That gap is within chance at these numbers.
- Of side A's 45 lost trains, 14 came after a guard row of its own in that turn or the two before; 31 had no guard at all.
- **Thinking time is unchanged:** 8.0 s against 8.0 s for a typical computer turn.

## Set-up

- **Build:** 565fdec8 (branch claude/project-thread-ni8vbk), on main 0bda69e1. Suite 18,453 passed, 0 failed (build thread). The earlier head 8fa907c4 was retired before the run.
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** guard-job off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus GUARD JOB for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 565fdec8, 3 games, the switch on side B only, GUARD JOB rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 20:45 to 22:05 UTC on 12-06. Parts 40-44, 46 and 47 had not started 16 minutes after the go, so I played them in my container.

## Margin

| | VP a game |
|---|---|
| Guard job on (A) against off (B) | **-17 ±26** |
| Pairs better / worse / even | 29 / 33 / 82 |
| Games won by A / lost | 140 / 148 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 736 | 747 | -11 |
| Objectives | 580 | 586 | -6 |
| General and Battle Standard | 41 | 41 | 0 |

## The guard job (side A)

| | Count |
|---|---|
| GUARD JOB rows (all CHANGED the move) | 59 |
| Move lines starting GUARD JOB | 54 |
| NOT AS PRICED on a guard spot | 10 |
| Different units (by name) that took it | 43 |
| VP kept off a guard row, median | 146 |

Most often: Jade Lancers 4, Daemonsmith Sorcerer 3, Archmage 3; the rest once or twice. Wizards, a Gyrocopter and a Sky Lantern took it as well as fighting units.

| Baggage trains | A (on) | B (off) |
|---|---|---|
| Own train lost | 45 | 40 |
| of them, with an own guard row in that turn or the two before | 14 | (no job) |
| Enemy trains destroyed | 40 | 45 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,550 | 1,560 |
| Made contact | 1,124 | 1,113 |
| Hunts on a baggage train | 98 | 111 |
| NOT AS PRICED lines (all) | 538 | 551 |
| **Standing count:** set up twice running without charging | 267 (0.93 a game) | 265 (0.92) |
| **Standing count:** picks priced above twice the unit's own points | 583 (2.02 a game) | 612 (2.12) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.0 | 8.0 |
| A computer turn, 90th of 100 | 16.4 | 16.8 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.9 | 8.8 |

## What is not checked

- **Whether the 14 guarded trains that were still lost were lost to the raider the guard priced**, or to another unit, or because the guard's charge failed. Those 14 games are the place to look.
- **The 31 trains side A lost with no guard row.** Whether a raid was coming that the job did not see (for example a raider more than one turn away, which the job leaves to the next turn) was not looked at.
- **Whether wizards and war machines on the job could really stop a raider.** The job priced their charge; no game was looked at by eye.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/guardjob-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, guard-output.txt, trial.md, start-message.txt and scripts/ (guard.py counts the job).
- **Replays:** branch claude/project-thread-jn1klg commit 5b78b8f29e (gj-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch.
