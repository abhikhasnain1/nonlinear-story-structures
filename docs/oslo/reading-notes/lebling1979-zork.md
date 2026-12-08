# Zork: A Computerized Fantasy Simulation Game (P. David Lebling, Marc S. Blank, Timothy A. Anderson, 1979)

- Source id: `lebling1979-zork`. Read in full on 2026-12-08 in an OCR text of a scanned PDF of the article (IEEE
  Computer, April 1979, pages 51-59). Some words on the first page are garbled by OCR, and Figure 1 (a flowchart) is
  not in the text.
- Kind: magazine article by the game's designers (MIT Laboratory for Computer Science). Evidence: the authors' own
  text, with sample game transcripts.

## What it says

- Zork is one example of a new type of game, the "Computerized Fantasy Simulation" (CFS) game. The player talks with
  an all-knowing "Master of the Dungeon". Designing such games is said to be as much creative writing as
  programming.
- Two sources of interest: collecting treasure by solving problems (Zork has more than two dozen), and probing the
  game's responses as a kind of informal Turing test, enjoying clever replies to useless actions.
- The game must seem to know everything: simulate the world well enough that the player solves the problems, not the
  program. A small vocabulary or an ignored good solution breaks this.
- It only needs to simulate enough, because players are goal-directed and try a small subset of actions.
- Size: 191 rooms, 211 objects, 908 words, 71 distinct actions.
- Method: general methods changed for particular situations. General verbs (take, drop, throw, attack, burn,
  break) do reasonable things to every object; special objects or rooms carry their own exceptions.
- The parser uses verb frames and memory: it fills missing parts ("Attack" becomes "attack troll with sword") or asks
  ("Attack troll with what?") and remembers the partial command for several turns.
- Data: four types, rooms, objects, actions and actors, each able to hold its own function.
- Order of handling a command: the actor, the vehicle, the verb (indirect then direct object), the vehicle again,
  then the room. The first function that handles the command ends processing. A default reply exists, but most
  commands get a reasonable reply.
- Background "demons" run after each input: a fighting demon, the thief (who acts like a hostile, powerful other
  player), the sword that glows near enemies, and a clock demon that schedules events at future times (a lamp burns
  out, wounds heal). The clock does not tick after unparsable input.
- History: Zork came from Dungeons and Dragons and Adventure. The first version appeared in June 1977 and was built in
  about two weeks in MDL. New areas forced new features (a river brought vehicles; a robot brought other actors).
  Fighting was added for randomness in a deterministic game.
- Future: new puzzles in the same substrate; new settings such as science fiction; a wider simulation (wearing
  things, body wounds); magic spells, which raise many questions (the authors' lesson: no change is small); and
  multi-player games, which would need different problems (cooperative puzzles) and raise questions about players who
  are not present.

Short quote: "as much an exercise in creative writing as in programming".

## What it means for the guide

- A world can feel complete if it answers the actions players are likely to try, not all actions.
- General rules plus local exceptions is a clear way to organise a world's responses.
- The fixed order (actor, vehicle, verb, objects, room) is an early example of the system deciding which piece of
  content answers the player.
- Players enjoy testing a world with odd actions; replies to "useless" actions are part of the work.
- Scheduled future events (the clock demon) let the world change without the player.
- Possible map ideas: simulate only what goal-directed players will try; universal rules with local exceptions;
  the informal Turing test as play; background demons and scheduled events.

## Questions

- OCR noise on the first page hides part of one sentence about the dungeon master.
- Figure 1 (the program flowchart) is missing, so the full loop is known only from the prose.
- The article does not say how the transcripts were chosen.
