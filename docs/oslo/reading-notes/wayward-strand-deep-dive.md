# Deep Dive: Narrative mapping and simultaneous storytelling in Wayward Strand (Jason Bakker, 2022)

- Source id: `wayward-strand-deep-dive`. Read in full on 2026-12-08 on Game Developer (15 September 2022).
- Kind: developer's design essay (Melbourne, Australia). Evidence: a writer of the game on his own team's work.

## What it says

- Wayward Strand tells several stories at once on an airborne hospital over three in-game days. Influences named: the
  theatre production Sleep No More and the game The Last Express.
- The key constraint was to limit player agency: the player character, Casey, cannot make sweeping changes to the
  stories. This made the overlapping stories achievable without huge branching.
- Each character has a schedule. The team mapped each character's storylines across the three days, then layered
  interactions with other characters and daily routine.
- Tools: ink for the logic of each scene (many ink runtimes run at once, one per scene), Unity Timeline for staging
  (over 20,000 timeline assets), and a custom scheduling tool for when scenes play. "Dynamic" scenes with Casey play in
  time windows when conditions hold.
- All scheduled scenes play whether or not the player is there. The player may arrive late, miss key information, or
  follow one character and then another on a replay (3 to 4 hours per play).
- Early scenes were linear, like theatre. Conversations with Casey felt one-sided, so they rewrote them so the player
  can co-direct where a conversation goes.
- A "core arc" between Casey and her mother plays in "bookend" scenes at the start and end of each day.

Short quote: "play out regardless of where the player is".

## What it means for the guide

- A clear structure for a writer: characters on schedules, the player as a visitor, meaning from scenes placed next to
  each other in time. Small agency is a deliberate choice, not a lack.
- Field map: idea `scheduled-world`.

## Questions

- How did they test that every play still gives enough of each story? The essay does not say.
