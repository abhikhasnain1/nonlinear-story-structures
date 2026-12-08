# The Craft of Adventure (Graham Nelson, 1995)

- Source id: `nelson1995-craft`. Read in full by me on 2026-12-08 in the plain-text second edition on the IF Archive,
  signed "Magdalen College, Oxford, January 1995". This note replaces an earlier draft written from a helper's reading
  (decision 31); I reread the whole text and wrote it again.
- Kind: craft essays (five articles) by a designer. Evidence: the author's own opinion, with examples from Infocom games
  and his own Curses.

## What it says

- "An adventure game is a crossword at war with a narrative." Design divides into the global (plot, structure, genre)
  and the local (puzzles, rooms, order of actions). The author must keep asking how the player is getting on.
- In the beginning: the history of Mammoth Cave and of Crowther and Woods's Adventure, which began as a simulation of a
  real cave. Early games share a prologue / middle game / end game form. The test of a world: does the player picture a
  continuous landscape, or "a railway-map on which a counter moves from one node to another"?
- A Bill of Player's Rights, seventeen items (the last seven matters of opinion). Among them: not to be killed without
  warning; to win without experience of past lives; to win without knowledge of future events; not to have the game
  closed off without warning ("an irrevocable act is only fair if the player is given due warning"); reasonable freedom
  of action (not tied to a chair while the plot is shouted at you); to understand a problem once solved; to know how the
  game is getting on.
- A narrative: genre is the only irreversible decision; borrow a setting rather than a plot; magic needs a rationale.
  The opening should say who, where and what. Some games fix the player character (Plundered Hearts); others let anyone
  play as themselves.
- Structure: a prologue (eight to ten rooms at most), a middle game (wide, with many puzzles open, or narrow, one after
  another; a compromise is best), an end game that narrows play and ties up the plot. Phases are closed off from each
  other. Opening and closing scenes should be "book-ends".
- ...At war with a crossword: puzzle pitfalls (Get-X-Use-X, What's-the-Verb, In-Joke); people are the hardest to code;
  reward with new places; exile instead of death; room descriptions; the map should be continuous.
- Looking back at the shape: draw a lattice of which puzzle must be solved before which. It checks the game can be
  solved and shows bottlenecks and width. Bottlenecks should be avoided unless guessable, or meant to divide the game.
- Varnish: scoring, several solutions for one puzzle, about 1000 words of vocabulary, graded hints, UNDO, a winning
  transcript to test against, play-testing (it added about 50% to the code of Curses).

Short quote: "An adventure game is a crossword at war with a narrative."

## What it means for the guide

- A classic craft text for parser IF. The player's rights are a fairness checklist for any work with failure; the
  puzzle lattice is a tool for checking structure.
- Field map: ideas `players-rights`, `puzzle-lattice`, `prologue-middle-end` (all confirmed from my reading).
- Its warning about bottlenecks matches Alexander's warning about chokepoints; neither cites the other.

## Questions

- The first edition's date is not in this copy.
