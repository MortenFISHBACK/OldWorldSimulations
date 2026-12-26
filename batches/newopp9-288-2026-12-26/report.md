# New opponent v Baseline, ninth time, 288 games: as built on o2wh81 3a051472, no settings (26 December 2026)

**Margin: the new opponent wins by 189 VP a game, give or take 68, on 284 games.** On the same 284 games newopp8 was -13 ±73.
Game by game against newopp8 the change is **+203 ±82**. By army pair (both sides of a pairing) it is +189 ±59 over 142 pairs.

| On the same 284 games | newopp8 (e39e6d88) | **newopp9 (3a051472)** |
| --- | ---: | ---: |
| Margin a game | -13 ±73 | **+189 ±68** |
| Won / drawn / lost (the game's own result) | 107 / 65 / 112 | **128 / 58 / 98** |
| Moving first / second | +151 / -178 | +300 / +73 |

**Crashes: 2 of the 288 games crash the new opponent on every run**, both with a stack overflow. They are round 25 L0210 and round 45 L1819
(RoundOdds.WorthAsync / WorthAtAsync / AheadAsync calling each other under FightDice.ReadAsync while charges are staged; log in crashes/).
Both games and their mirror games (rounds 73 and 93) are left out, so 284 games count. All 96 rounds ran commit 3a051472
(commit.txt in every round). The round check passes 93 of 96. Rounds 25 and 45 are the crashes. Round 94 L2021 (a Skaven mirror game,
1,285-150 to the Baseline) fails only because the Baseline wrote none of the five new-turn tags the check looks for. Its other rule rows
are there (317), and the new opponent's lines are on its own side only.

## Where the VP come from (vp-by-cause.txt; a game, by how the enemy unit went; net = new less old)

| How won | newopp8 net | **newopp9 net** | Change |
| --- | ---: | ---: | ---: |
| Fights (killed in combat) | -11 ±29 | **+34 ±27** | +45 ±33 |
| Run down after a fight | -10 ±17 | **+42 ±18** | +52 ±21 |
| Fled off the table | +23 ±19 | +38 ±18 | +15 ±21 |
| Shots | -39 ±9 | **-13 ±11** | +26 ±12 |
| War machines | -22 ±11 | -5 ±11 | +17 ±11 |
| Magic | -23 ±11 | -20 ±10 | +3 ±12 |
| Objectives and the rest (game VP less units' VP) | +63 ±34 | **+122 ±34** | +58 ±38 |

The gain comes from fights and running down (+97 together), objectives (+58) and shots (+26). Magic is unchanged. By round
(rounds-split.txt), newopp9 is ahead from round 1 to round 5 (+19, +41, +47, +31, +13) and loses only round 6 (-32) and the end (-10).

## War machines (war-machines.txt; Morten's yardstick: an effective machine fires about 70% of its turns, 4-5 times a game; counted, nothing changed)

A turn has no target when its only "shot not taken" reasons are: no target in range, no line of sight, only targets in combat, the
machine in combat, or fleeing. "Shots" means turns it fired, one a turn at most.

| | Machines | Shots a game | Turns on the table | With a target | Fired, of those |
| --- | ---: | ---: | ---: | ---: | ---: |
| **New opponent, newopp9** | 286 | **3.3** | 4.9 | 4.6 | **72%** |
| New opponent, newopp8 | 286 | 2.4 | 4.8 | 4.4 | 54% |
| Old opponent, newopp9 | 284 | 3.9 | 5.1 | 4.4 | 89% |

New opponent's machines, by kind (shots a game, share fired with a target): Great Cannon 3.3, 70%; Cathayan Grand Cannon 3.2, 70%;
Cannon 3.7, 88%; Deathshrieker Rocket Launcher 2.6, 59%; Eagle-Claw Bolt Thrower 3.8, 78%; Organ Gun 4.3, 90%; Grudge Thrower 3.8,
80%; Border Princes Bombard 3.1, 63%; Cannon (Stalwart Rune) 5.0, 90%; **Helblaster Volley Gun 1.4, 32%**; Bolt Thrower 4.0, 78%;
Dreadquake Mortar 3.0, 66%. The main reason a new-opponent machine with a target did not fire is that **it moved (253 turns)**; the
old opponent's machines moved 3 times. Flame Cannon shows 0 on both sides. No war machine or shooting row names it, so this count may miss its shot (not traced).

## Error rows, short moves, waits

- **NEW OPPONENT ERROR lines: 2,332 in 240 of 286 games (8.2 a game; newopp8: 249, 0.9 a game).** By kind (error-kinds.txt):
  - its own shot from a spot (a move's read): 1,910 in all. The causes are a skirmish unit's models not placed at the spot (712 lines,
    116 games), wounds in more than one batch (489), wounds not resolved as one batch (265), the shot count not noted (67), volley gun
    Artillery dice (63), rolled number of shots (36), and D3/2D3 hits a hit (Bursting Flame 32, Light Cannon 23, Rivet Gun 9).
  - combat, "no fight found after the charge": pursue/overrun/follow-up 145, plus 66 in a free reform.
  - the rest: spells 32, charges 32, reactions 28, a loser given ground off the table 16.
  - This is new with the move's own-shot read, which newopp8 did not have.
- **Moves that end short of their spot** (short-moves.txt, MOVE SHORT WHY rows): **69 for the new opponent, 0.2 a game (newopp8 652,
  2.3 a game).** The skirmishers' model-by-model short moves (368 in newopp8) are gone. What is left: the wheel cost 29, something in its
  way 21, a plain move instead of a march 16, wood 2. The game's own "stops short" rows: 90 against the old opponent's 93 (newopp8 47 v 78).
- **Waits over 5 s (turn-times.txt): 559 single waits for the new opponent (newopp8 295). The longest was 154 s**, in round 61 L0106,
  turn 3 Movement, charges. Game rounds averaged 10.4 s (median 7.1 s, slowest 264 s) against the Baseline's 10.7 s (median 9.1 s).
  newopp8 was 7.9 s. Time limits are lifted in sims.

## Files

merge-output.txt, margin-284.txt, game-by-game.txt (on all 286 games ended in both: +205 ±81), vp-by-cause.txt, rounds-split.txt,
war-machines.txt and war-machines-newopp8.txt, errors.txt, error-kinds.txt, short-moves.txt, turn-times.txt, check-output.txt,
crashes/r45-L1819-1.log. Scripts in scripts/ (new: war_machines.py, vp_by_cause.py, short_moves.py).

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit f63d9d69f1.
- **Archive:** OldWorldSimulations, the same branch, commit (see INDEX.md).
