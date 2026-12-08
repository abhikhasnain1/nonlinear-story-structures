# TALE-SPIN, An Interactive Program that Writes Stories (James R. Meehan, 1977)

- Source id: `meehan1977`. Read in full on 2026-12-08 in the IJCAI proceedings text (extracted from the PDF of the
  Proceedings of the Fifth International Joint Conference on Artificial Intelligence, pages 91-97). The OCR is noisy
  and some column text is scrambled, but the paper can be followed from start to end.
- Kind: scholarly conference paper (artificial intelligence, natural language). Evidence: the author's own text,
  with program output; part of his Yale dissertation.

## What it says

- TALE-SPIN writes stories by simulating rational characters. It has a problem solver (goals to subgoals and
  events), an assertion mechanism (adds events to memory), and an inference mechanism (computes consequences, which
  can be new goals).
- The user may choose the setting and answer questions while the story is made, or choose a moral (for example, never
  trust flatterers); the program then decides the starting world needed for that moral. New characters and objects
  are added as needed.
- "Mis-spun tales" show missing knowledge: a character who cannot call for help drowns; "gravity" drowns because the
  fall was modelled as gravity moving the ant; the crow eats the cheese before the fox arrives; an endless loop of
  offers for worms; the crow bargains with himself. Lesson: do not put a goal on the stack if it is already there.
- Knowledge domains: plans (from Schank and Abelson) as delta-acts such as DELTA-PROX, DELTA-CONTROL, DELTA-KNOW, each
  with "planboxes" that have preconditions; a PERSUADE package (ask, give a reason, bargain, threaten).
- Sigma-states: hunger, thirst, rest and sex arise by themselves as top-level goals.
- Relationships (competition, dominance, familiarity, affection, trust, deceit, indebtedness) act as preconditions for
  plans and as consequences of actions. Personality traits (kindness, vanity, honesty, intelligence) shape reactions.
- Maps of contiguous regions, joined by "doors", with abstract "blueprints". The knowledge in a map depends on
  experience.
- Goals: separate goal lists for each character; failed goals are marked so they are not retried; goals of
  preservation; characters can use the inference maker to predict the result of a favour.
- Stories: a text that is not rational is not a story, and a rational text where the problem is too easy is not a
  story either. Stories are about problems. Users often made relationships hard, preferring "Trials and
  Tribulations" to "Sweetness and Light" stories.
- To make a moral, the program works out in advance how the world must be set so that reasonable behaviour produces
  the desired story; the stage is set before the characters arrive.
- The English generator uses memory and maps (for example "returned" versus "went") and has no grammar.
- Conclusion: storytelling needs many kinds of knowledge, not just a lot of it.

Short quote: "Stories are about problems of one sort or another".

## What it means for the guide

- A story can come from characters with goals acting in a simulated world, not from a written plot.
- The user's role here is to set the world and answer questions, not to steer each event.
- Setting up the starting world so that a chosen point (a moral) follows from reasonable behaviour is a distinct way
  of authoring.
- The mis-spun tales show that small missing rules produce strange stories. This is a useful warning for any
  rule-driven work.
- Relationships used as preconditions are an early case of state deciding which actions are possible.
- Possible map ideas: story as a trace of problem solving; mis-spun tales; setting the stage for a moral; difficulty
  as the user's choice ("Trials and Tribulations").

## Questions

- The paper does not say how many users ran the program or how the "interesting" judgement was gathered.
- Two stories at the end are hand translations; only the events, not the English, are the program's.
- Some OCR passages are scrambled, so small details (for example in the second mis-spun tale) are uncertain.
