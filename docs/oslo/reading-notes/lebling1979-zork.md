# Zork: A Computerized Fantasy Simulation Game (P. David Lebling, Marc S. Blank, Timothy A. Anderson, 1979)

- Source id: `lebling1979-zork`. Read in full by me on 2026-12-08 in a scanned PDF of IEEE Computer, April 1979,
  pages 51 to 59 (text extracted with OCR; the first page and the flowchart figure are partly unreadable). This note
  replaces an earlier draft written from a helper's reading (decision 31); I reread the whole text and wrote it again.
- Kind: magazine article by the designers. Evidence: the authors' own account of their own game.

## What it says

- Zork is a "Computerized Fantasy Simulation" game: the player converses with an all-knowing "Master of the Dungeon".
  Designing one is as much creative writing as programming.
- Two pleasures: solving problems to collect treasure (more than two dozen problems), and probing responses, "I wonder
  what it will say if I do this?", a kind of informal Turing test.
- The game must seem omniscient, so the player solves the problems, not the program. It need only simulate enough,
  because players are goal-directed and try a small subset of actions.
- Size: 191 rooms, 211 objects, 908 words, 71 actions.
- Method: general verbs (take, drop, attack, burn) work sensibly on every object; special objects and rooms carry their
  own exceptions. The parser fills gaps from verb frames ("Attack troll with what?") and remembers partial commands.
- A command is offered in turn to the actor, the vehicle, the verb (indirect then direct object), the vehicle again,
  and the room; the first one that handles it ends the turn.
- "Demons" run after every input: the fighting demon, the thief (like a hostile second player), the sword that glows
  near enemies, and the clock demon, which schedules future events (a lamp burns out, wounds heal). The clock does not
  tick after unparsable input.
- History: Zork grew from Dungeons and Dragons and Adventure; first version June 1977, built in about two weeks.
  New regions forced new features (a river brought vehicles).
- Future: new settings, wider simulation, magic (many questions; "There is no such thing as a small change!"), and
  multi-player games, which would need problems that need several players.

Short quote: "as much an exercise in creative writing as in programming".

## What it means for the guide

- An early statement of a design rule still used: simulate what players will try, and answer the rest well.
- The clock demon is an early form of scheduled world events.
- Field map: idea `enough-simulation` (confirmed from my reading).

## Questions

- None.
