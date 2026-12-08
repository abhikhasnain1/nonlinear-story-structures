# MEXICA: a computer model of a cognitive account of creative writing (Rafael Pérez y Pérez and Mike Sharples, 2001)

- Source id: `perezyperez2001mexica`. Read in full on 2026-12-08 in a course reading copy (University of Kentucky
  faculty site). It is a manuscript version: figures and tables are at the end and the text has placeholders such as an
  instruction to insert figure 1. The copy names no journal, volume or year.
- Kind: scholarly paper (computer model plus a reader study). Evidence: the authors' own text about their own system.

## What it says

- MEXICA produces **story frameworks** (not full prose) about the Mexicas, the old inhabitants of what is now Mexico
  City. The authors say it is not a model of a human writer but a tool for exploring a cognitive account of writing.
- The account is Sharples's cycle of **engagement and reflection**. In engagement a writer produces material guided by
  content and rhetorical constraints, without explicit goals. In reflection the writer reviews the text, breaks
  impasses and sets new constraints.
- Knowledge comes from a set of **previous stories** written by the user in a small language (PSDL). Story actions are
  defined in another language (SADL) with preconditions, post-conditions, tensions and text templates.
- Every action has **tacit post-conditions**: emotional links between characters, tensions, and changes of place.
  Each character has its own **story-world context**, updated only if the character is in the same place. So the
  princess who arrives late only sees the knight beating a farmer, not the attack before it.
- **Engagement**: the current story-world contexts are used to probe memory. Matching schemas give a set of possible
  next actions; one is chosen at random. Three retrieval strategies: exact, inclusive, and dynamic (change the cue
  and search again). If nothing matches, it declares an **impasse**.
- **Tension to the Reader**: tensions (murder, life or health at risk, prisoner, clashing emotions, danger, love
  competition) have values from 0 to 50. Their sum over time draws a curve. Following Bremond, a story is
  interesting when it has **degradation-improvement** processes; figure 6 shows a rise to a climax and a fall.
- **Reflection**: checks preconditions and inserts actions to fix them (for example, the jaguar knight twists his foot
  before the princess cures him); compares novelty with the previous stories (guideline normal, high or strict);
  compares the tension curve with the previous stories (increase, keep or decrease tension); breaks impasses by
  copying what followed the same action in a previous story.
- **Filters** remove candidate actions that break the guidelines or the general constraints. A story must flow: each
  action must change at least one character's context, which also stops loops.
- A **final analysis** inserts explicit goals (for example the princess decides it is her duty to save the knight) to
  make behaviour clearer.
- Four operation modes (E1, E2, ER1, ER2). An internet questionnaire with **50 subjects** from twelve countries rated
  stories on a 5-point scale. The full model (ER2) scored highest in every category, overall 3.8; a human-written
  framework scored 3.6; MINSTREL 3.3; GESTER 2.4. The boring (low-tension) versions scored low on suspense.
- From six previous stories, MEXICA produced stories with new themes (Table 6).

Short quote: "a story is classified as interesting when it includes degradation-improvement processes".

## What it means for the guide

- MEXICA is a story generator, not an interactive work. Its value for the guide is as a clear model of **how a system
  can choose the next event**: match the current state against stored patterns, pick one, then check and repair.
- Per-character knowledge (each character only knows what happened where they were) is a simple idea a writer can
  use in any state-based story.
- The tension curve as a sum of named tensions is a concrete, countable way to talk about rising and falling action.
- Each action must change something: this is a usable writing rule against loops and filler.
- The two-phase pattern (generate freely, then review and repair) may help writers think about their own drafting.

## Questions

- The copy does not say where or when it was published; the year 2001 in the record could not be confirmed from the
  text.
- In Figure 1 the parts produced in reflection were shown in italics; the formatting is lost in the text copy.
- The description of the ER1 mode (filters and guidelines turned off) reads the same as E1 apart from
  reflection; the text does not explain the difference further.
