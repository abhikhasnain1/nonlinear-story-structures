# Sketching a Map of the Storylets Design Space (Max Kreminski and Noah Wardrip-Fruin, ICIDS 2018)

- Source id: `kreminski2018`. Read in full on 2026-12-08 (author's PDF; ICIDS 2018, LNCS 11318, pp. 160-164,
  DOI 10.1007/978-3-030-04028-4_14).
- Kind: short conference paper. Evidence: academic, peer-reviewed.

## What it says

A storylet is a discrete, self-contained, reorderable piece of narrative content, gated by preconditions. The term
started in Fallen London (first called Echo Bazaar). The paper maps four independent dimensions:

1. **Precondition type**: quality checks; location (nearly all StoryNexus storylets are location-bound); dynamic
   queries that bind characters or items to parameters (Starfreighter's parametrized storylets).
2. **Repeatability**: never (King of Chicago), usually, or chosen per storylet.
3. **Internal structure**: static text, templates, replacement grammars (Epitaph), internal branching (StoryNexus,
   Reigns), or a mix (Starfreighter).
4. **Content selection architecture** (Mateas's term): player choice from a list (StoryNexus); random; weighted random
   (Reigns, framed as a deck of cards); salience (King of Chicago); pathfinding toward story goals (StoryAssembler;
   Short's waypoint narrative in Glass); a full drama manager (Facade's beats).

A table classifies Epitaph, Facade, Ice-Bound, Reigns, Starfreighter, StoryAssembler, StoryNexus and King of Chicago.

Short quote: "discrete, self-contained, and reorderable modules of narrative content".

## What it means for the guide

- The four dimensions explain why the guide has several storylet cards rather than one: `quality-based-narrative`,
  `salience-based`, `weighted-deck`, `random-selection-pool`, `goal-pathfinding-selection`, `waypoint-narrative`,
  `drama-manager-beats` and `parametrized-storylets` are mostly different selection architectures over the same unit.
- Facade appears here as a storylet system (beats are storylets chosen by a drama manager). This links the storylet
  area to the interactive drama area.
- The paper is short (five pages). It is a map, not an evaluation; it says the trade-offs are future work.
