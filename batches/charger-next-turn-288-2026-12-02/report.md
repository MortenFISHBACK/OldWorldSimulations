# Charger next turn, on against off: 288 games

**Verdict: no difference.** Turning on the charger's next turn in hold or flee scored **-0 ±23 VP a game** against the same opponent with it off. The switch rarely decides anything:

- It wrote 409 rows in 288 games, and only 81 of them CHANGED the choice.
- In 88 of the 144 pairs, both seats came out exactly even.

Where it acts, the unit flees more often: side A fled 91 times, side B 65 times.

## Set-up

- **Build:** b707ea51 (branch claude/project-thread-100s4p). It contains hold or flee by points, the caught fix and the charger's next turn.
- **Both sides:** the new turn, simple pricing, and his answer by points off.
- **Side B:** charger-next-turn off. This is the only difference between the sides.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 17:40 to 18:00 UTC.

### What was checked before the merge

The coordinator asked for this check after part 7 finished early.

- All 96 rounds carry commit b707ea51.
- Each round's rules-off file has 138 names.
- Rounds 1-48 have charger-next-turn@Opponent; rounds 49-96 have @Mine.
- Part 7's two rounds (7 and 55) are separate fresh runs: round 7 played 17:42-17:45, round 55 played 17:46-17:49.
- Rounds 7 and 55 ended with the same scores because none of their CHARGER NEXT TURN rows was CHANGED, so play came out the same whichever side had the switch.

## Margin

| | VP a game |
|---|---|
| Charger next turn on (A) against off (B) | **-0 ±23** |
| Pairs better / worse / even | 31 / 25 / 88 |
| Games won by A / lost | 143 / 145 |

## Hold or flee (charge reactions)

| | A (on) | B (off) |
|---|---|---|
| Holds | 850 | 858 |
| Flees | **91** | **65** |
| Stands and shoots | 182 | 188 |
| Fires and flees | 8 | 8 |
| CHARGER NEXT TURN rows (CHANGED) | 409 (81) | 0 |
| HOLD BY POINTS rows (CHANGED) | 41 (6) | 53 (8) |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,439 | 1,433 |
| Made contact | 1,057 | 1,035 |
| Fell short | 131 | 128 |
| **Standing count:** set up twice running without charging | 269 (0.93 a game) | 281 (0.98) |
| **Standing count:** picks priced above twice the unit's own points | 678 (2.35 a game) | 663 (2.30) |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.2 | 1.2 |
| Slowest plan in a game, median | 2.5 | 2.5 |

## What is not checked

- **I did not price what the extra flees earned or cost.** The VP that fleeing units gave up by the end of the game (whole game, any cause) was 6,713 for side A and 4,064 for side B.
- **"A later job would have paid more"** cannot be counted from the rows.
- **I did not read the sim findings, and no game was looked at by eye.**

## Where things are

- **Folder:** /mnt/project-files/charger-next-turn-288-2026-12-02/. It holds merge-output.txt, extra-output.txt and hold-flee-output.txt.
