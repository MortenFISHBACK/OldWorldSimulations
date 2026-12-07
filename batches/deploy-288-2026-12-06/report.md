# Deployment from the plan (deploy together), on against off: 287 games

**Verdict: no measurable effect.** With deploy together on, side A scored **+4 ±50 VP a game** against the same build with it off, which is well under one standard error. Objectives rose by 27 a game and kills fell by 26, which cancel out.

- **It changes many placements:** FIGHTERS TOGETHER wrote 850 rows (519 CHANGED), RISK BY REACH 1,191 (253 CHANGED), FAST LANE 116, WAR MACHINE SIGHT 246 (30 CHANGED) and MARKER WAY 12 (6).
- **The fighters do not end up closer together.** Measured from where units were placed, the outermost fighters stood a median **20.9"** apart on side A against **20.6"** on side B.
- **Lords with their fighters:** in 80 of 268 armies every lord started with its fighters on side A, against 73 of 269 on side B.
- **Thinking time:** 7.8 s against 8.0 s for a typical computer turn. The slowest tenth were 16.2 against 15.6.
- **One game stalled and was left out:** round 54, L1021, in side B's turn. The batch has 287 games and 143 whole pairs.

## Set-up

- **Build:** ce587664 (branch claude/project-thread-rrkigd), on main 0bda69e1. Suite 18,444 passed and 2 failed: both failures are tests whose play the change alters, held for Morten's yes (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** deploy-together off. The switch is written as its five tags (WAR MACHINE SIGHT, MARKER WAY, FIGHTERS TOGETHER, RISK BY REACH, FAST LANE). This is the only difference between the sides.
- **Rules off:** 134 a round: 129 for both sides plus the five tags for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit ce587664, 3 games, the five tags on side B only, RISK BY REACH rows from side A only, new-turn rows from both sides in every game. Round 55 was also checked by hand after part 7 reported its tags as @Opponent: all five are @Mine.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. 287 ended at turn 6.
- **Run time:** 00:13 to 00:31 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Deploy together on (A) against off (B) | **+4 ±50** |
| Pairs better / worse / even | 70 / 73 / 0 |
| Games won by A / even / lost | 141 / 1 / 145 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 702 | 728 | -26 |
| Objectives | 592 | 565 | +27 |
| General and Battle Standard | 46 | 41 | +5 |

## The rows (side A)

| Row | Rows | CHANGED |
|---|---|---|
| FIGHTERS TOGETHER | 850 | 519 |
| RISK BY REACH | 1,191 | 253 |
| WAR MACHINE SIGHT | 246 | 30 |
| FAST LANE | 116 | 116 |
| MARKER WAY | 12 | 6 |

Example: FIGHTERS TOGETHER "+140.0 VP v +34.4 VP instead of the right end of your main body". FAST LANE and MARKER WAY rows priced both spots at +0.0 VP.

## Where the fighters and lords started (Morten's ask)

The logs give each unit's centre where it was placed, so this could be counted. Fighters are units the game marks Hammer or Fast Hammer (not characters); lords are characters that are not wizards.

| | A (on) | B (off) |
|---|---|---|
| Armies with two or more fighters | 249 | 251 |
| Width between the outermost fighters, median | 20.9" | 20.6" |
| the middle half of armies | 10.4" to 31.7" | 10.7" to 32.4" |
| Lords | 588 | 595 |
| of them, joined to a fighter | 154 | 145 |
| of them, placed within 6" of a fighter | 145 | 146 |
| Armies where every lord started with the fighters | 80 of 268 | 73 of 269 |

47 placements (about 0.2 a game) could not be matched to a unit, mostly Hounds of Orion and Peasant Levies, and are left out of this table.

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,536 | 1,525 |
| Made contact | 1,102 | 1,091 |
| Hunts that came off (charged that target the next turn) | 445 | 418 |
| NOT AS PRICED lines | 556 | 559 |
| **Standing count:** set up twice running without charging | 293 (1.02 a game) | 301 (1.05) |
| **Standing count:** picks priced above twice the unit's own points | 574 (1.99 a game) | 683 (2.37) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 7.8 | 8.0 |
| A computer turn, 90th of 100 | 16.2 | 15.6 |
| Median plan | 1.3 | 1.2 |
| Plan seconds a game, median | 8.3 | 8.3 |

## The stalled game

Round 54, L1021, turn 2, Mine (side B, deploy together off) Movement: "The computer could not go on (turn:12137)". Sim bug S-fc1f59, the same as the stall in the hunt-on-the-list batch.

## What is not checked

- **Why 519 FIGHTERS TOGETHER changes did not narrow the fighters' width.** One possibility is that the "around the middle, opposite the unit they beat" spot often lies where the old main body already stood, or that the width measure (outermost centres) hides groups that moved together; no game was looked at by eye.
- **Why kills fell while objectives rose.**
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/deploy-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, deploy-output.txt, deploywidth-output.txt, trial.md, start-message.txt and scripts/ (deploywidth.py counts the width and the lords).
- **Replays:** branch claude/project-thread-jn1klg commit f22046722e (dp-* folders, all 288 games including the stalled one, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch.
