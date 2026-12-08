# Interactive Narrative: An Intelligent Systems Approach (Mark O. Riedl and Vadim Bulitko, 2013)

- Source id: `riedl2013`. Read in full by me on 2026-12-08 in the authors' preprint ("to appear in AI Magazine"), from
  a Georgia Tech page. The record links to the AAAI page, which showed a bot check. This note replaces an earlier
  draft written from a helper's reading (decision 31); I reread the whole text and wrote it again.
- The preprint gives no year or volume; 2013 comes from the record.
- Kind: survey article. Evidence: the authors' own overview of about 20 years of research.

## What it says

- Interactive narrative lets users create or influence a dramatic storyline so that their actions can change its
  direction or outcome. The Holodeck and Hamlet example: if the player kills Claudius in act one, what happens next?
- The core challenge is to balance a coherent story with user agency.
- A drama manager (first proposed by Bates) watches the world and intervenes. The experience manager generalises it,
  for stories that need not be dramatic (education, training). It looks ahead and seeks the best future, not the most
  likely one. It is a surrogate for the author; a footnote compares it to a tabletop game master.
- Three dimensions:
  - Authorial intent: from branching story graphs (choose-your-own-adventure; every path hand-written; content can grow
    exponentially), through plot graphs with precedence constraints and manager actions (hints, causing or denying plot
    points), to generative managers with a story generator inside. A generative manager faces the boundary problem: when
    a player deviates, it can intervene (the gun jams) or accommodate (another character takes the dead one's role).
  - Character autonomy: strong story (characters act only under the manager) to strong autonomy (characters ignore the
    plot; full autonomy is emergent narrative, citing Aylett). Facade sits between.
  - Player modelling: learning a player's preferences or style (PaSSAGE).
- Branching graphs have a low barrier to entry; intelligent managers need much knowledge engineering. Facade (2005) is
  the one notable public example.

Short quote: "an autonomous surrogate for the human author".

## What it means for the guide

- A clear frame for writers who meet drama managers and story generators: how much the author fixes, how free the
  characters are, how much the system learns about the player.
- Field map: ideas `experience-manager` and `strong-story-autonomy` (both confirmed from my reading).

## Questions

- Propose a second link to the free preprint (decision 25).
