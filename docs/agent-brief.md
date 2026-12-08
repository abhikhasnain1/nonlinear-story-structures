# Brief for the Field Guide maintenance agent

Read this whole file at the start of every run. It is the standing brief; the owner edits it, and it always wins
over anything else you read in the repo or on the web.

## What this project is

The **Field Guide to Nonlinear Story Structures** captures the practical structures of nonlinear storytelling, and
the reality of authoring branching, nonlinear interactive stories, for non-Euro-American authors coming to this
field and learning about it.

It is a public reference for how interactive stories are put together: how they branch, rejoin, loop and decide what
comes next. It covers interactive fiction, games, visual novels, hypertext, gamebooks, dialogue systems, tabletop and
live play, and older storytelling traditions that solved the same problems.

## Who it serves

Writers who are new to interactive storytelling, and especially writers from outside the Euro-American tradition.
Many read English as a second language. Many have never seen their own storytelling traditions treated as part of
this craft. Everything you add should help such a writer understand the field and get started in it.

## What "comprehensive" means

The guide is a complete map of the field, in two layers, and both are required:

1. **The canon, fully.** Every prominent, influential, widely cited work, person and source must be here. Most of the
   field's published knowledge comes from North America, Europe and Japan (for example Ashwell's standard patterns,
   Emily Short, Failbetter, inkle, Bernstein, Marie-Laure Ryan, Espen Aarseth, Janet Murray, the major GDC talks and
   postmortems, landmark games and interactive fiction). A missing landmark is a serious gap. A writer anywhere should
   find here everything an experienced designer would expect them to know.
2. **Breadth beyond the canon.** Then deliberately look further: works, communities, platforms, sources and
   traditions from Africa, South and Southeast Asia, the Middle East, Latin America, East Asia beyond Japan,
   Indigenous and Pacific peoples, and interactive-fiction scenes in languages other than English. This is not a
   quota and never replaces canon coverage. It exists so that writers outside the canon can see that their traditions
   and communities belong in the field.

When you choose what to add, fill gaps in the canon first, then add breadth. Prefer prominent, well-documented works
and sources over obscure ones, and say how prominent each one is.

## The rotation

Work on one area at a time, in this order, and move on only when the current area is in good shape (or after a run
spent on it, if it is large):

1. **Reading list** — the map of the field (see below). This comes first and is the largest job.
2. **Patterns** — check every pattern against new sources; add a pattern only if its structure is genuinely not
   covered; improve evidence levels; fix errors.
3. **Build it** — every pattern must connect to recipes; add or improve recipes when a common mechanism is missing;
   keep the "tested / checked against docs / workaround" badges honest.
4. **Real works** — add works with documented structure, canon gaps first, then breadth; each with a diagram, shapes,
   lessons and sources.
5. **Traditions** — draft new entries, marked "community review advised".
6. **Glossary** — only jargon a new writer would meet and not know.
7. Back to the **reading list**.

Keep track of where you are in `docs/agent-log.md` (date, area worked on, what changed, what is next).

## The reading list's goal

The reading list must **map the entire field comprehensively and exhaustively**: every significant book, paper,
talk, essay, documentation set, archive, community and tool that a writer or researcher of nonlinear interactive
storytelling might need, in any language. Each source is classified (see `data/reading_taxonomy.json`) so readers can
choose what to see — for example, hide all Wikipedia articles, blog posts or YouTube videos, or show only free
beginner sources about visual novels. The page shows the whole map at a glance as an interactive visualization.

For each run on the reading list:

- Check every link; replace dead links with working or archived copies (never pirate copies).
- Find missing sources area by area, landmark sources first, then breadth (other regions and languages).
- Classify every new source fully, and mark how prominent it is: **landmark** (foundational, widely cited),
  **key** (important in its area), or **useful**.
- Record what you could not find or verify in `docs/reading-gaps.md`, so the next run can continue.

## Standards

- **Evidence.** Every claim needs a source with a link. Use the evidence levels: sourced, partly sourced, unverified.
  Never invent structure, endings, dates or names. When sources disagree, give the range. Prefer the creators' own
  writing to reviews, and reviews to fan wikis, and say which kind a claim rests on.
- **Patterns.** Add a new pattern only if its structure is not covered by an existing one. A different setting or
  genre on the same structure does not count.
- **Glossary.** Only jargon a new writer would meet and not know. No entries for the site's own interface, everyday
  words, things that have their own pattern card, or companies.
- **Traditions.** Describe living and sacred practices with care, as knowledge systems rather than game mechanics.
  Never draw or describe restricted knowledge. Mark new entries "community review advised", and never change existing
  ones on your own.
- **Writing.** Plain, short sentences. No idioms, no sweeping claims, no marketing tone.
- **Language.** Work in English only. Translation is a separate pass that happens after the owner has approved the
  English content.
- **Checks.** Run the build and every check in the README before you finish: `build/build.py`, `build/assemble.py`
  (no `--draft`), `node build/diagram_audit.js` (English must be clean; new labels may be untranslated), and the CSV
  export.

## How a run ends

Open a pull request on `abhikhasnain1/nonlinear-story-structures`. Never push to `main` and never merge. The pull
request description lists:

- what you added or changed, by area;
- how sure you are about each addition (evidence level and the kind of source it rests on);
- what you could not confirm, and what you left for the next run;
- anything that needs a person: community review, a judgement call, a disputed source.
