# Facade: An Experiment in Building a Fully-Realized Interactive Drama (Michael Mateas and Andrew Stern, 2003)

- Source id: `mateas2003facade`. Read in full by me on 2026-12-08 in a free PDF on a Georgia Tech course page. The copy
  names no venue; the authors' 2005 paper cites it as GDC 2003. Figures are missing from the text. This note replaces an
  earlier draft written from a helper's reading (decision 31); I reread the whole text and wrote it again.
- Kind: conference paper written mid-project. Evidence: the authors' own account of their own system.

## What it says

- Games deal with physical action. To handle human relationships, a game needs natural language, more expressive
  characters, and a drama manager that shapes play into story.
- Facade: the player, using her own name and gender, is a friend visiting Grace and Trip as their marriage falls apart.
  Goal: about 20 minutes of unified drama, replayable 6 or 7 times. Plot change should not come from a few visible
  branch points but from a global state built by many small actions.
- Two older approaches: hand-made graphs of nodes (hypertext, choose-your-own-adventure, adventure games), which give
  unity and pacing; and procedural simulations, which give agency, and where narrative that appears by chance is called
  "emergent narrative". Facade aims for a middle ground.
- Moment to moment it is a simulation; the drama manager changes the rules by sequencing beats. Beats have preconditions
  and effects; the orders they allow form a graph too complex to draw as one flowchart (they cite Bernstein 1998 and
  Ryan 2001 for such diagrams).
- Beats differ from game levels: they change about every minute, come from a planned pool of about 200, and can occur in
  many orders. Each beat has beat goals of five kinds: transition-in, body, mix-in, wait-with-timeout, transition-out.
- Player input becomes one of about 40 discourse acts (agree, criticize, flirt, hug...), interpreted by local and global
  rules.
- Local agency: immediate reaction inside a beat. Global agency: the whole history of play shaping later beats, handled
  by the beat sequencer.
- The story is a "bag of beats": a domestic drama can be reordered; Casablanca cannot.
- Beat selection: keep beats whose preconditions hold, keep the highest priority tier, score them by how well their
  tension effect fits the target arc, multiply by weight, choose at random by that score.
- The system is an editor assembling authored fragments; agency grows with the number of coherent orderings. Expected
  failures include language understanding and the authoring load.
- Related work includes King of Chicago (episodes chosen by matching story values), plot graphs, Weyhrauch's search,
  and story generators including TALE-SPIN, whose lesson they give: a trace of problem solving is not always a story.

Short quote: "Change in the plot should not be traceable to distinct branch points".

## What it means for the guide

- The plainest description of a drama manager choosing among authored pieces. It also names the two older approaches
  (graphs and simulations) that the map's regions "Shapes of paths" and "Worlds and simulations" now follow.
- Field map: ideas `beat-sequencing`, `local-global-agency` (both confirmed from my reading).

## Questions

- The planned pool of about 200 beats became 27 in the released work (2005 paper).
