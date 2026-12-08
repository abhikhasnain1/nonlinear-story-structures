# Interactive Narrative: An Intelligent Systems Approach (Mark O. Riedl and Vadim Bulitko, 2013)

- Source id: `riedl2013`. Read in full on 2026-12-08 in the authors' preprint (Georgia Tech faculty site). Each page
  says it is a preprint of an article to appear in AI Magazine (in press). The preprint gives no year,
  volume or pages; the published version was not read. Some figures are images and are missing from the text.
- Kind: survey article. Evidence: the authors' own text, summarising about 20 years of research.

## What it says

- **Interactive narrative** is a digital experience in which users create or influence a dramatic storyline through
  their actions. What sets it apart from other story-based games is that the player can fundamentally change the
  direction or outcome of the story.
- The Holodeck and Hamlet example: if the user kills Claudius in the first act, what should happen next?
- Three research questions: what should happen next; what the system must know about the world and the user; how the
  system should intervene.
- The core challenge is balancing a **coherent story** with **user agency**. A coherent narrative is one where all
  events build on earlier events until a conclusion.
- A **drama manager** (first proposed by Bates) is an omniscient, disembodied agent that watches the world and
  intervenes. An **experience manager** is the general version, for stories that need not be dramatic (education,
  training). The user should not be aware of it.
- The experience manager looks ahead at possible futures and picks the best one, not the most likely one. Figure 2
  shows this as trajectories through a space of world states (pass through A then B; avoid C).
- The human author gives the criteria. The experience manager stands in for the author at run time. A footnote
  compares it to the game master in tabletop role-playing games.
- A **taxonomy** with three dimensions:
  1. **Authorial intent**: from branching story graphs (CYOA books; every path written by hand, content grows
     exponentially with choice points), through **plot graphs** with precedence constraints and manager actions (hints,
     causing or denying plot points) searched by adversarial search, reinforcement learning or case-based planning, to
     **generative** experience management with a full story generator. A generative manager must solve the **boundary
     problem**: when the user deviates, it can use **intervention** (stop the action, for example the gun jams) or
     **accommodation** (let it happen and re-plan, for example a new character takes the role of the killed one).
  2. **Virtual character autonomy**: from **strong story** (characters act only with the manager's permission) to
     **strong autonomy** (characters ignore narrative needs; with full autonomy this is emergent narrative, citing
     Aylett). Façade is given as a middle ground.
  3. **Player modeling**: learning a user's preferences or play style (PaSSAGE is the example). Useful for education,
     where an intelligent tutoring system chooses the next problem.
- Discussion: open questions include when to intervene, how to generate narrative, how to encode authorial intent,
  how to include believable characters, and how to tailor experiences. Branching graphs have a low barrier to entry;
  intelligent systems need much knowledge engineering. Façade (released 2005) is named as the one notable public
  example.

Short quote: "the experience manager can be considered an autonomous surrogate for the human author".

## What it means for the guide

- A short, readable overview that gives the guide shared names: experience manager, branching story graph, plot
  graph, boundary problem, intervention, accommodation, strong story, strong autonomy, player modeling.
- The authorial-intent spectrum orders many of the guide's shapes on one line: from fully written branches to systems
  that write the story.
- Intervention and accommodation are two clear answers a writer must choose between when a player breaks the plan.
- The game master comparison links system-driven stories to human tabletop practice.
- The article is a survey; it does not test claims. Its examples are research systems, not commercial games.

## Questions

- The preprint has no publication year. The record says 2013; the published issue, volume and pages should be checked
  against the journal.
- The landscape figure (Figure 3) is not readable in the text, so the exact placement of each system is unknown.
