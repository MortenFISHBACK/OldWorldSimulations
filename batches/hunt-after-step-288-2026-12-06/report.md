# Hunt spot priced after the target's step, on against off: 288 games

**Verdict: a likely gain, about 1.7 standard errors.** With hunt after his step on, side A scored **+76 ±44 VP a game** against the same build with it off. Most of it is kills (+48 a game).

- **It drops hunts the target can step out of.** HUNT AFTER HIS STEP wrote 1,613 rows on side A and changed the pick in 1,296. In 798 rows the unit gave up its hunt or set-up and made the old list's move; in the rest it kept a hunt or set-up priced from where the target will be.
- **Fewer hunts and charges, more kills:** hunts 1,546 against 2,184, set-ups 142 against 274, charges declared 1,545 against 1,571, contacts 1,090 against 1,142. Kills still rose by 48 VP a game.
- **Not as priced** fell from 555 to 343.
- **Thinking time:** 8.1 s against 7.7 s for a typical computer turn (+0.3 s). The slowest tenth were 16.2 against 16.1.

## Set-up

- **Build:** d96dfd73 (branch claude/project-thread-wa18z9), on main 0bda69e1. Suite 18,444 passed, 0 failed (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** hunt-after-his-step off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus HUNT AFTER HIS STEP for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit d96dfd73, 3 games, the switch on side B only, HUNT AFTER HIS STEP rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 23:08 to 23:24 UTC on 12-06. Every part started.

## Margin

| | VP a game |
|---|---|
| Hunt after his step on (A) against off (B) | **+76 ±44** |
| Pairs better / worse / even | 81 / 59 / 4 |
| Games won by A / lost | 148 / 140 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 739 | 691 | +48 |
| Objectives | 579 | 557 | +22 |
| General and Battle Standard | 45 | 38 | +7 |

## The rows (side A)

| | Count |
|---|---|
| HUNT AFTER HIS STEP rows | 1,613 |
| CHANGED | 1,296 |
| gave up its hunt or set-up, made the old list's move | 798 |
| kept a hunt, priced after the step | 720 |
| kept a set-up, priced after the step | 95 |

Example: "Primal Warherd: no hunt or set-up: the old list's move; with the target taken to stand it would hunt Thundertusk (97%, ~34.3 VP); from that spot Thundertusk's own best step (turns and moves off to a side) leaves 0%".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,545 | 1,571 |
| Made contact | 1,090 | 1,142 |
| Hunts | 1,546 | 2,184 |
| Hunts that came off (charged that target the next turn) | 354 | 483 |
| Set-ups | 142 | 274 |
| NOT AS PRICED lines | 343 | 555 |
| **Standing count:** set up twice running without charging | 280 (0.97 a game) | 267 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 620 (2.15 a game) | 596 (2.07) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.1 | 7.7 |
| A computer turn, 90th of 100 | 16.2 | 16.1 |
| Median plan | 1.3 | 1.2 |
| Plan seconds a game, median | 8.4 | 8.3 |

## What is not checked

- **Where the extra kills come from.** Side A charged less and still killed more. One possibility is that units no longer walk into spots the target simply steps away from and then gets charged from; that was not looked at game by game.
- **The open points from the build thread:** the target always takes its least-reach step even when that gives up a shot; the fast move list lacks turn-and-move-part-way spots; his units' reach still assumes ours stand still.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/hunt-after-step-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, hunt-after-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit 5622ff5f29 (hs-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch.
