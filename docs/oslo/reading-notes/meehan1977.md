# TALE-SPIN, An Interactive Program that Writes Stories (James R. Meehan, 1977)

- Source id: `meehan1977`. Read in full by me on 2026-12-08 on the IJCAI proceedings page (IJCAI-77, pages 91 to 97;
  text extracted from the PDF, with OCR errors). This note replaces an earlier draft written from a helper's reading
  (decision 31); I reread the whole text and wrote it again.
- Kind: conference paper. Evidence: the author's own account of his own system (part of his Yale dissertation).

## What it says

- TALE-SPIN writes stories by simulating characters who act rationally. A problem solver turns goals into subgoals and
  events; an assertion mechanism records events in memory; an inference mechanism computes consequences, some of which
  are new goals.
- It is interactive in a limited sense: the user picks the setting and characters and answers questions, or picks a
  moral ("Never trust flatterers") and the program sets up the starting world so that the moral will follow.
- "Mis-spun tales" from its early days show missing knowledge: an ant drowns because no rule lets him call for help;
  "gravity" drowns because a fall was modelled as gravity moving the ant; a crow eats the cheese before the fox can
  trick him; bargaining loops forever. Lesson: do not push a goal that is already on the stack.
- Knowledge: plans (Schank and Abelson) such as getting near, getting control, finding out; "planboxes" with
  preconditions; persuasion (ask, reason, bargain, threaten); bodily needs as top-level goals; relationships
  (competition, dominance, familiarity, affection, trust, deceit, indebtedness) as preconditions and consequences;
  personality traits; maps of regions joined by "doors".
- What is a story? A text that is not rational is not one; a rational text where the problem is too easy is not one
  either. Stories are about problems. Users chose hard "Trials and Tribulations" setups over "Sweetness and Light".

Short quote: "Stories are about problems of one sort or another".

## What it means for the guide

- The classic early case of story from simulated characters. Mateas and Stern (2003) summarise its lesson: a trace of
  problem solving is not always a story.
- Field map: idea `story-as-problem-solving` (confirmed from my reading).

## Questions

- None.
