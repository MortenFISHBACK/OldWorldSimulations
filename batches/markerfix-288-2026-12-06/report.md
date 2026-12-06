# Marker work with the three traced fixes, on against off: 287 games

**Verdict: the loss is gone, and the result is now within the noise on the plus side.** With all marker work and the three fixes on, side A scored **+46 ±48 VP a game** against all marker work off. The 12-02 batch had all marker work on at **-109 ±46**. The difference between the two batches is about 2.3 standard errors of the difference.

- **What it gained:** objectives +32 a game and kills +16.
- **The fixes did what the finding asked:**
  - "Later" objective pulls on units with another job fell from 464 to 1.
  - Special features won at the end are now level or better.
  - Dear units lost while holding are almost gone: 9 units, about 8 VP a game.
- **One game stalled and was left out:** round 81, L1633 (The Green Knight came back, then "no move it may make with Hounds of Orion after the combat"). The batch has 287 games and 143 whole pairs.

## Set-up

- **Build:** b9a2b756 (branch claude/project-thread-7zikfu) = main f474be06 + marker work brought back (marker by points, non-core by points, holders by points) + END OBJECTIVES ADD, HOLD ADDS ONLY and WALK IS THE JOB. Suite 18,400 passed, 0 failed (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list).
- **Side B:** holders-by-points, marker-by-points and non-core-by-points off. The three fixes need holders by points, so they are off with it. Side B keeps the 210-point line, the round-5 line and the 60% hand-over.
- **Rules off:** 132 a round: 129 for both sides plus the three for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit b9a2b756, 3 games, the three switches on side B only, HOLDERS BY POINTS rows from side A only, new-turn rows from both sides in every game. (One game, L0616 round 16, had no HOLDERS BY POINTS row on side A, which is allowed.)
  - The three new rows came from side A only (B: 0).
  - Rounds 14 and 62, which part 14 named wrongly, were checked by hand as well: both sides played the new turn.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. 287 ended at turn 6.
- **Run time:** about 12:25 to 13:12 UTC on 12-06. Parts 1-47 ran in their own threads, and part 48 played in my container.

## Margin

| | VP a game |
|---|---|
| Marker work + three fixes on (A) against off (B) | **+46 ±48** |
| The same without the fixes (markers-288-2026-12-02) | -109 ±46 |
| Pairs better / worse / even | 70 / 73 / 0 |
| Games won by A / even / lost | 148 / 1 / 138 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 752 | 736 | +16 |
| Objectives | 609 | 578 | +32 |
| General and Battle Standard | 42 | 43 | -1 |

## The counts the finding asked for

**Special features and hills won at the end, by our units on a "hold the special feature" job in turn 6** (armies; 288 a side):

| Units on it in turn 6 | A won / not | B won / not |
|---|---|---|
| none | 31 / 155 | 15 / 148 |
| one | 39 / 34 | 52 / 46 |
| two or more | 17 / 12 | 17 / 10 |
| **Won in all** | **87** | **84** |

In turn 5, armies with two or more units on it: A 31, B 38. On 12-02 the count of features won was 101 on against 131 off, and two or more units in turn 6 were 11 on against 27 off. Hills scored at turn ends: A 123, B 126.

**Hold jobs against objective scores:**

| | A | B |
|---|---|---|
| Hold jobs (unit-turns) | 2,004 | 1,606 |
| Objective scores (a unit scoring at a turn end) | 1,807 | 1,816 |
| Points those scores name | 75,140 | 72,540 |
| Advance jobs | 4,214 | 4,645 |
| Charge jobs (old list) | 3,052 | 3,185 |

On 12-02 it was 2,329 hold jobs on against 1,688 off. There are still about 400 more hold jobs, with the same number of scores.

**Moves pulled by an objective "later" on a unit with another job:** **A 1, B 464**. On 12-02 the counts were 195 on and 14 off. WALK IS THE JOB took this out.

**Units lost while holding (charged on a hold job):**

| | A | B |
|---|---|---|
| Dear units (210+) | 9 units, 2,240 VP | 0 |
| Cheaper units | 75 units, 6,792 VP | 103 units, 9,094 VP |

On 12-02, dear units lost while holding were 16 units and 4,809 VP on side A against 0 off.

## The new rows (side A only)

| Row | Rows | CHANGED |
|---|---|---|
| END OBJECTIVES ADD | 38 | 2 |
| HOLD ADDS ONLY | 753 | 445 |
| WALK IS THE JOB | 1,221 | 55 |
| HOLDERS BY POINTS | 1,788 | 1,209 |

NOT AS PRICED lines: A 539, B 547.

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,588 | 1,478 |
| Made contact | 1,155 | 1,059 |
| **Standing count:** set up twice running without charging | 255 (0.89 a game) | 300 (1.04) |
| **Standing count:** picks priced above twice the unit's own points | 508 (1.76 a game) | 569 (1.98) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.4 | 1.3 |
| Slowest plan in a game, median | 2.9 | 2.8 |
| Plan seconds a game, median | 9.4 | 9.1 |

## What is not checked

- **The stalled game (L1633, round 81, turn 2):** The Green Knight came back (Guardian of the Sacred Sites) and the computer then found no move for Hounds of Orion after the combat. Whether this comes from marker work was not looked at. It goes in the bug list through the findings.
- **Why the result swung by about 155 VP a game** against 12-02 when the traced part was about 30 VP. The batch-to-batch gap is about 2.3 standard errors, so some of it may be chance. No game was looked at by eye.
- **END OBJECTIVES ADD changed only 2 picks.** Whether it should fire more was not looked at.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/markerfix-288-2026-12-06/.
  - Outputs: merge-output.txt, extra-output.txt, check-rounds-output.txt, markers-output.txt and newrows-output.txt.
  - The finding's counts: finding-sf, finding-later, finding-dh and finding-obj output files.
  - Also trial.md, start-message.txt, and the scripts/ folder (the finding's scripts are in scripts/finding).
- **Replays:** branch claude/project-thread-jn1klg (mf-* folders), commit to follow.
- **Archive:** OldWorldSimulations, the same branch, commit to follow.
