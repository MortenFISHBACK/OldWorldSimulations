# Hold or flee by points, with the "caught" fix: 288 games

**Verdict: no visible change from step 3.**

- **Against simple pricing:** **+161 ±51 VP a game**.
- **Against step 3, game for game:** **+5 ±41**. 133 of the 288 games played out exactly the same.
- **The new rule rarely decides anything.** A HOLD BY POINTS row was written 51 times in 288 games, and only 7 of them changed the choice.
- **Thinking time** is unchanged.

## Set-up

- **Build:** 169d7d13 (branch claude/project-thread-100s4p). It is step 3, plus his answer by points (switched off on both sides here), plus two changes:
  - **Hold or flee by points:** under the new turn, a friend's help no longer holds a unit by a fixed rule. This applies on side A only.
  - **The "caught" bug fix:** the chance of being caught is now read off the game's own flee route. It is always on, for both sides, and has no switch.
- **What the comparison with step 3 measures:** the rule removal and the fix together.
- **Off list:** 137 rules (step 3's 136 plus his-answer-by-points), the same on both sides. Simple pricing on both sides. The new turn on side A only.
- **Games:** the same 144 pairs, seats and seeds as step 3. All 288 games ended at turn 6. Side A won 177 and lost 111.
- **Run time:** 16:18 to 17:39 UTC. Most parts started at 16:42, because of the thread message limit. One part had to be restarted.

## Margin

| | VP a game |
|---|---|
| This build over simple pricing | **+161 ±51** |
| Step 3 over simple pricing (earlier batch) | +156 ±50 |
| This build against step 3, game for game | +5 ±41 (133 of 288 games identical) |

## Hold or flee (charge reactions)

| | A, this batch | B, this batch | A, step 3 | B, step 3 |
|---|---|---|---|---|
| Holds | 635 | 874 | 673 | 863 |
| Flees | 94 | 105 | 83 | 117 |
| Stands and shoots | 136 | 173 | 138 | 167 |
| Fires and flees | 4 | 12 | 6 | 9 |
| HOLD BY POINTS rows (CHANGED) | 51 (7) | 0 | | |

What each choice earned is not measured directly. A rough figure: the VP that the units which reacted gave up by the end of the game, from any cause. For side A in this batch:

| Choice | Unit points | VP given up | Share |
|---|---|---|---|
| Held | 118,484 | 69,900 | 59% |
| Fled | 11,550 | 6,023 | 52% |
| Stood and shot | 18,715 | 13,240 | 71% |

The same shares for side B are held 66%, fled 71%, stood and shot 80%. This is whole-game loss, so it is not a fair price of one choice.

## Counts (whole batch, side A against side B)

| | A | B | Step 3's A |
|---|---|---|---|
| Charges declared | 1,490 | 1,331 | 1,479 |
| Made contact | 1,052 | 915 | 1,045 |
| Fell short | 148 | 108 | 144 |
| Baggage trains destroyed | 29 | 5 | 28 |
| HUNT rows / hunter charged that target next turn | 1,889 / 379 | | 1,887 / 368 |
| **Standing count:** set up twice running without charging | 256 (0.89 a game) | 365 (1.27) | 267 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 709 (2.46 a game) | 670 (2.33) | 767 (2.66) |
| Charges priced above 150 VP: target gone within 3 rounds | 160 of 240 | | 154 of 253 |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.2 | 1.2 |
| Slowest plan in a game, median | 2.5 | 2.5 |
| Slowest plan in the batch | 8.1 | 8.2 |

## What is not checked

- **"Earned" uses VP given up over the whole game, from any cause.** It is not the result of the single reaction.
- **Units that fled and were caught** were not counted on their own.
- **"A later job would have paid more"** cannot be counted from the rows.
- **Sim findings were not read, and no game was looked at by eye.**

## Where things are

- **Folder:** /mnt/project-files/hold-by-points-288-2026-12-02/. It holds merge-output.txt, extra-output.txt, hold-flee-output.txt, fights150-output.txt, plan-times-per-game.tsv and scripts/.
