# New opponent (design B) v Baseline, 288 games, newopp9 (same pairs, dice seeds and switches as newopp5-8)

Side A plays the new opponent as built on o2wh81 3a051472, with no settings: everything that is on in the build is on. That includes
Morten's order for equal spots (Q660) and his two units charging together read together
(Q685); the ways out of his charge are taken out (Q665). Side B plays the Baseline. Side A is the computer's army in rounds 1-48 and the player's army in rounds 49-96.

New since newopp8 (e39e6d88), 132 commits: fight reads made faster (Q662, same answers), a warm-up during deployment (Q681), deployment by
points (Q678), war machines reading their own shot and standing still to fire it, a move's end worked out in one place, the board asking the
game what stands in a move's way, and no charge pushed sideways into its target.

Watch: war machines firing (Morten's yardstick: about 70% of their turns, 4-5 shots a game), moves that end short of their spot,
NEW OPPONENT ERROR lines, and single waits over 5 s.
