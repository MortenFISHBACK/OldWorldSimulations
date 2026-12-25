# New opponent (design B) v Baseline, 288 games (same pairs, dice seeds and switches as the four batches before)

Side A plays the new opponent: it works out every choice on the game's own code; what it cannot read is a plain choice with a line that begins
"NEW OPPONENT ERROR", never the old opponent's answer. Side B plays the Baseline of main c153ec46. Both sides play the new turn with the same
simple pricing. Side A is the computer's army in rounds 1-48 and the player's army in rounds 49-96.

New since newopp6 (e2c7686e):
- Shots are aimed by this turn's VP plus what the wounds bring toward a kill, and focus fire (Morten, question 650). Rule rows AIM TOWARD A KILL, FOCUS FIRE.
- A charge into a fight already going on counts what it adds, not the whole fight.
- Skirmishers that lost models are read where their move really puts them.
- A way out of a charge is taken only when it saves whole VP.
- Read now: damaging Vortices, Phantasmagoria, Tree Singing, scattering templates, a spell cast in a challenge, dispels in a fight, a fleeing unit
  met on a chase, a charge where not every charger fits, a charge that may continue into the unit in its way, single shot or Multiple Shots.
- Main's rulebook fixes and the failed march test fix (S-32ad45).

Watch: NEW OPPONENT ERROR lines a game (newopp5 1.8), shots and machines and magic VP (newopp5 -78 a game of its -101), how long its turns take.

newopp8 (Q656): the one change under test is Morten's order for equal spots on for every unit of the new opponent (OWWT_Q625=on:
a spot where the unit can shoot, then the one nearest an objective or an enemy, then stay put). Watch whether its lords close in and fight
by round 2, and rounds 5 and 6.
