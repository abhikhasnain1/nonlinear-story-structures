# The Craft of Adventure (Graham Nelson, 1995)

- Source id: `nelson1995-craft`. Read in full on 2026-12-08 in the IF Archive plain-text copy (second edition, dated
  Magdalen College, Oxford, January 1995).
- Kind: craft essay (five short articles on adventure game design). Evidence: the author's own text, with examples
  from Adventure, Infocom games and his own game Curses.

## What it says

- Introduction. Design is an art and a craft; only craft can be handed down. The game author must keep checking how
  the player is getting on (lost, bored, too much or too little choice). The player may get the chapters out of
  order, but should leave feeling it was a well-made story. Design divides into the global (plot, structure, genre)
  and the local (puzzles, rooms, order of actions).
- In The Beginning. A history of the Mammoth Cave, Stephen Bishop, and Willie and Patricia Crowther. Crowther's
  Adventure began as a simulation of a real cave; Don Woods added magic items and puzzles. Early games share a
  prologue / middle game / end game form. The test of a game's world: does the player picture a continuous landscape,
  or a railway map with a counter moving between nodes?
- Bill of Player's Rights. Seventeen rights, the last seven called matters of opinion. Examples: not to be killed
  without warning; to win without experience of past lives; to win without knowledge of future events; not to have
  the game closed off without warning (an irrevocable act is fair only with warning); not to need to do unlikely or
  boring things; not to have to type exactly the right verb; to have reasonable freedom of action (not be held in a chain of
  prisons while the plot is told at him); not to depend much on luck; to understand a problem once solved; not too
  many red herrings; to know how the game is getting on.
- A Narrative... Genre is the first and only irreversible decision. A direct linear plot from a book is hard to adapt;
  it is better to borrow a setting than a plot. Magic needs a coherent rationale; each spell should be used at least twice;
  most puzzles should still be solved by hand. Research gives ideas but must be condensed (Trinity's map went from
  over 100 rooms to about 40).
- The opening message should tell the player who they are, where they are, and what is going on (Trinity is the
  example). Some games fix the player character (Plundered Hearts); others let anyone play as themselves.
- The player needs an initial task. Saving a few people is more dramatic than saving the whole world. Aim for a
  one-page synopsis.
- Size and density: something unusual in every room. An object limit (255 in early Infocom) forced density.
- Structure: prologue (at most eight to ten rooms, simple map), middle game (about 50 locations; "wide" games have
  many puzzles open at once, "narrow" games one after another; a compromise is best), end game (narrows the game,
  culminates the plot, ties up ends; open and close like "book-ends").
- ...At War With a Crossword. Puzzles should need several ideas. Three pitfalls: "Get-X-Use-X", "What's-The-Verb",
  "In-Joke". Notes on machinery, keys and doors, the elements, animals, people (the hardest to code; up to five times
  the code of a room), mazes and old cliches. Reward the player with new rooms, not only points. Use exile instead of
  death. Room descriptions: one to three essentials, more senses than sight.
- The map should be continuous and grow with the puzzles. Draw a tree, or lattice, of puzzle dependencies to check
  the game can be solved, find bottlenecks, and see how wide the game is at each point.
- Varnish and Veneer. Scoring; coding more than one solution and replying to good wrong guesses; about a
  1000-word vocabulary; graded hints; UNDO; debugging commands; a winning transcript to test against; play-testing.
  Play-testing added about 50% to the code size of Curses.

Short quote: "An adventure game is a crossword at war with a narrative".

## What it means for the guide

- The "crossword at war with a narrative" tension names the pull between puzzles and story in a single phrase.
- The Bill of Player's Rights is a checklist of fairness. Several rights concern choices whose cost appears only
  later (irrevocable acts, knowledge of past lives or future events).
- Wide versus narrow middle games is a clear vocabulary for how many problems are open at once.
- The puzzle dependency lattice is a practical tool for seeing the shape of a work.
- The prologue / middle / end game form, with the end game narrowing toward a decisive finish, is a common structure.
- Who the player is (a fixed character or "play as yourself") is treated as a design decision.
- Possible map ideas: crossword versus narrative; player's rights; wide versus narrow; puzzle dependency lattice;
  prologue / middle game / end game; continuous world versus railway map.

## Questions

- Nelson says some rights are matters of opinion. The text does not say how widely other designers agreed.
- The essay is about parser adventure games. It does not discuss choice-based works.
- The year of the first edition is not stated in this copy; only the second edition date (January 1995) is given.
