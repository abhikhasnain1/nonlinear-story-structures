# Façade: An Experiment in Building a Fully-Realized Interactive Drama (Michael Mateas and Andrew Stern, 2003)

- Source id: `mateas2003facade`. Read in full on 2026-12-08 in a course reading copy of the authors' PDF (Georgia
  Tech faculty site). The copy itself names no venue. The authors' 2005 paper cites it as Game Developers Conference
  (GDC '03), San Jose, March 4-8, 2003. The figures are images and are missing from the extracted text.
- Kind: conference paper (mid-project report). Evidence: the authors' own text about their own system.

## What it says

- Games deal mostly with physical action. Players cannot speak natural language to the game, so games have trouble
  with themes of human relationships.
- The authors want a **drama manager**: a system that uses knowledge of story structure to shape the player's
  real-time play into story-like experiences.
- In Façade the player uses her own name and gender and plays a long-time friend of Grace and Trip, a couple whose
  marriage falls apart during one evening. The goal is about **20 minutes** of unified dramatic action, replayable
  **6 or 7 times**.
- Plot change should not come from a few clear branch points. The plot should vary with a global state that
  comes from many small player actions.
- Two older approaches: a **hand-crafted graph of nodes** (hypertext, choose-your-own-adventure books, adventure
  games) and a **procedural simulation** where narrative may appear by chance (called emergent narrative). Graphs give
  unity, efficiency and pacing. Simulations give agency and freedom. Façade tries to sit in the middle.
- Moment to moment, Façade is a simulation. The drama manager adds and removes behaviors. These updates are grouped
  into **story beats** (from McKee: the smallest unit of dramatic action). Beats have preconditions and effects. Their
  sequencing rules define a story graph too complex to draw by hand.
- Beats differ from game levels: they change about every minute, come from a pool of **~200 beats**, can occur in
  many orders, and change how the same action is received.
- Inside a beat there are five kinds of **beat goals**: transition-in, body, mix-in, wait-with-timeout, transition-out.
  The Fix_Drinks beat is the example.
- Player input is turned into **discourse acts** (Table 1, about 40 types: agree, criticize, flirt, hug, and so on).
  Each beat has its own reaction rules (a local context) plus shared global contexts.
- **Local agency** is the clear, immediate reaction inside a beat. **Global agency** is the effect of the whole
  interaction history on later beats, handled by the beat sequencer.
- The story is a bag of beats. A domestic drama was chosen because it can be cut into beats that can be reordered.
  Casablanca is the contrast: its order of events cannot change.
- The beat sequencing language gives each beat a precondition, weight, priority and effects. The sequencer takes the
  beats whose preconditions hold, keeps the highest priority tier, scores them against a target **tension arc**, and
  makes a weighted random choice. Large error or an empty candidate set tells the author that more beats are needed.
- Early numbers: 3 to 10 local responses and at least 30 global responses per input; a pool of ~500 global mix-in
  beat goals; about 25% of all content seen in one session; a story of about 18 beats; thousands of possible beat
  orders (an estimate).
- The system acts as an editor, assembling fragments that a human author wrote. Agency grows with the number of
  coherent orderings, which grows with the amount of content.
- Expected failures: language not understood, false positives, a gap between what the player can say and what the
  system can say back, heavy authoring labor (two man-years for a 20-minute play), and difficult programming. The
  player is not the protagonist; at most she shares an equal role with Grace and Trip.
- Related work covers King of Chicago (270 episodes chosen by matching story values), plot graphs with hints and
  obstacles, Interval Scripts, Dogmatix, Weyhrauch's search-based drama manager, the Erasmatron, DEFACTO, Mimesis,
  and story generators such as Tale-Spin, Universe, Minstrel and Brutus.

Short quote: "The system's role is that of an editor, assembling a story".

## What it means for the guide

- A clear early statement of the beat-based drama manager. A writer can see how authored pieces with preconditions,
  effects and weights are chosen against a tension arc.
- The two older approaches (node graph versus simulation) give the guide a simple frame for the map's regions.
- The five beat-goal types are a usable recipe for one interactive scene: say what the scene is about, pose the
  situation, react to side remarks, wait, then react to what the player did.
- The local/global agency split is practical: a writer can ask, separately, whether the player sees an immediate
  reaction and whether the player changes what comes later.
- The paper chose a story type (a kitchen-sink drama) to fit reordering. That is advice a writer can use: some stories
  survive reordering and some do not.
- Many numbers are plans or estimates made before the work was finished. The 2005 paper gives later numbers.

## Questions

- The figures (tension arc, architecture) are missing from the text copy, so the shape of the arc could not be read.
- The scoring table is garbled in extraction and is labelled Table 1 a second time; its exact formula could not be
  checked beyond the text.
- The paper plans release in 2003; whether this happened is not in the text.
