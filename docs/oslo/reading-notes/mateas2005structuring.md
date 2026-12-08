# Structuring Content in the Façade Interactive Drama Architecture (Michael Mateas and Andrew Stern, 2005)

- Source id: `mateas2005structuring`. Read in full on 2026-12-08 in the authors' PDF (UC Santa Cruz faculty site).
  The page footer gives a 2005 copyright of the American Association for Artificial Intelligence; the copy does not name
  the conference. The two-column layout is interleaved in the text copy but readable.
- Kind: conference paper (post-release design report). Evidence: the authors' own text about their own finished work.

## What it says

- Stories range from tightly plotted causal chains to sparse event structures. Agency is the hardest pleasure to
  build. So **looser, sparser plots** are easier to make interactive and a good starting point; they can be as
  pleasurable in different ways.
- Game versus story: games give agency through simple numeric state. The authors recast story interaction as
  **social games** with a hidden score: the **affinity game** (whose side the player is on, zero-sum), the
  **hot-button game** (topics such as sex or divorce, in tiers), and the **therapy game** (each character's
  self-realization, as counters). Overall story tension is also tracked. The score is shown through performance, not
  numbers.
- To avoid combinatorial explosion they divide the narrative into **multiple fronts of progression**, mostly causally
  independent, each run by its own **narrative sequencer**, and the sequencers can intermix.
- The atomic unit is the **joint dialog behavior** (jdb): 1 to 5 lines between Grace and Trip, a few seconds long,
  40 to 200 lines of code. A beat has 10 to 100 jdbs. Façade beats became larger than the beats of dramatic writing.
- A beat has a canonical sequence of **beat goals** (transition-in, body goals, wait goal, default transition-out) and
  **beat mix-ins** that react to the player and lead back to the sequence.
- Numbers: ~20 minutes per play; ~2500 jdbs in total; **27 beats**, of which ~15 are seen in one play; at most 25% of
  content seen in one play. About 66% of jdbs are in beats, about 33% in ~20 **global mix-in** progressions (each with
  three tiers on topics or objects such as the wedding photo or the brass bull). Long-term autonomous behaviors (fixing
  drinks, playing with a toy) are about 1%.
- The **drama manager** (beat sequencer) chooses the unused beat whose preconditions hold and whose tension effects
  best match an Aristotelian tension arc; weights and priorities also count. Table 1 lists all 27 beat names, including
  five endings.
- **Coherent intermixing**: mix-ins are written as side topics; an interrupted beat goal is repeated if it had not
  reached its **gist point**; a reestablish line returns to the old topic (about Italy, in the example).
  Affinity beats are mostly causally independent, so order does not matter.
- Tone matching: most jdbs have 3 to 5 versions for different affinity and tension levels, and 2 to 4 dialog
  alternates. Because tone matches, players often see unrelated pieces as causally related.
- **Local agency** (immediate, meaningful reactions): the ideal is reached ~25% of the time, partly ~40%, shallow ~25%,
  little or none ~10%. Reasons: the need to funnel the story at times, and mostly limited authored content.
- **Global agency** (the ending and arc shaped by the player, and understood by her): thousands of beat orders are
  possible, but because beats are causally independent, few of these sequences are meaningfully different.
  More important is variation in how things happen. Final social game scores choose one of five endings.
- Failures: about 3 person-years of authoring; local agency came at the expense of global agency; only 27 beats;
  the system generates sequences but not sentences; the state of the social games, mainly
  the therapy game, was hard to show; language understanding failed ~30% of the time.
- Successes and lessons: two coordinated characters keep the drama going if the player stops; self-absorbed characters
  can believably ignore input; a loose plot gave more local agency but less global agency; the large topic (a marriage
  falling apart) raised expectations too high. Future direction: a higher-level authoring tool that compiles into
  behaviors.

Short quote: "the number of meaningfully different beat sequences are few".

## What it means for the guide

- This is the after-report to the 2003 paper. It shows how plans changed: ~200 planned beats became 27.
- Practical lessons for a writer: start with a loose plot; split the story into several independent threads; give each
  piece a few tone variants; write side topics so they can interrupt anything; write a short line to return to the
  main topic.
- Hidden social games are a way to give story choices game-like weight without showing numbers. The paper also
  reports the cost: players may not see the state.
- The difference between what happened (order of beats) and how it happened (variation inside beats) is useful
  when a writer measures replay value.
- The honest agency percentages are rare, concrete data on how responsive a hand-authored system actually was.

## Questions

- The conference is not named in the copy; the record says AIIDE 2005. The text only shows AAAI copyright for 2005.
- The 2003 paper says the system never repeats a reaction; this paper does not say whether that held.
- Figure 1 (a screenshot) is missing in the text copy.
