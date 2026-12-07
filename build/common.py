"""Shared helpers, families, axes and sources for the pattern database."""

FAMILIES = [
    ("linear-spines", "Linear spines", "One main line of events that every player walks; choices prune, decorate or briefly leave the line but do not split the story for long."),
    ("trees", "Trees", "Shapes that keep splitting and rarely or never rejoin, so each path is a separate story with its own ending."),
    ("reconverging", "Reconverging branches", "Shapes that split and then come back together at shared events, including visual-novel route structures and act splits."),
    ("hubs", "Hubs", "A central place or menu that the player leaves and returns to; spokes are missions, rooms, vignettes or acts."),
    ("loops-and-cycles", "Loops and cycles", "Shapes in which the player passes the same point again: hypertext cycles, time loops, roguelite runs and resets, with something persisting between passes."),
    ("networks-and-open", "Networks and open spaces", "Densely linked graphs, mazes, open maps and random-access spaces where the player chooses the route and the order."),
    ("state-driven", "State-driven selection", "No fixed edges: a pool of content units plus a rule (player pick, random deal, salience, pathfinding, drama manager, simulation) decides what comes next."),
    ("investigation", "Investigation and database", "The story is a fixed set of facts or fragments; the player reaches them by search, exploration or deduction and the plot is assembled in the player's head."),
    ("multi-protagonist", "Multi-protagonist and perspective", "Several characters, voices or versions run side by side and the player follows, switches between or compares them."),
    ("multiplayer", "Two-player and multiplayer", "Shapes for more than one player: parallel lanes, synchronisation points, cross-effects, invitations and asymmetric information."),
    ("dialogue", "Dialogue and conversation", "Shapes used inside a single conversation or conversation system: hubs, waterfalls, wheels, topic systems, checks and interrogations."),
    ("meta-and-frame", "Meta, frame and presentation", "Shapes that act on the playthrough itself: frames, resets that remember, locked true routes, route chains, file-level persistence and hypertext presentation devices."),
    ("building-blocks", "Building blocks (micro and meso)", "Small reusable structures that larger shapes are built from: locks, phases, gates, storylet micro-structures and Failbetter's named patterns."),
]

# axis id -> (short key, name, values, description, source)
AXES = [
    ("branching", "br", "Branching breadth", ["none", "low", "medium", "high"],
     "How often and how widely the structure splits.", "Ashwell 2015 (implicit axes, as noted in research_notes)"),
    ("remerging", "rm", "Re-merging", ["none", "rare", "periodic", "constant"],
     "How often split paths come back together.", "Ashwell 2015; Swinehart (sieves and funnels)"),
    ("state", "st", "State dependence", ["none", "light", "medium", "heavy", "core"],
     "How much the structure relies on tracked variables to carry consequence.", "Ashwell 2015; Short 2016"),
    ("reversibility", "rv", "Reversibility of movement", ["one-way", "partial", "free"],
     "Whether the player can travel back to earlier nodes.", "Ashwell 2015 (Open Map)"),
    ("trunk", "tr", "Central trunk", ["yes", "partial", "no"],
     "Whether there is a through-line that every playthrough follows.", "Ashwell 2015 (Floating Modules has none)"),
    ("selector", "sel", "Next-node decider", ["player-link", "player-pick-gated", "random", "weighted-random", "salience", "pathfinding", "drama-manager", "simulation", "query", "timer-or-event"],
     "Who or what decides which unit comes next (content selection architecture).", "Kreminski & Wardrip-Fruin 2018 (after Mateas); Short 2016"),
    ("gate", "gt", "Gate type", ["none", "flag", "quality", "knowledge", "location", "query", "meta", "player-count"],
     "What kind of precondition opens an edge or unit.", "Kreminski & Wardrip-Fruin 2018; consolidated in research_notes"),
    ("repeatability", "rp", "Repeatability of units", ["never", "sometimes", "usually", "author-chosen"],
     "Whether a unit or node can be played more than once.", "Kreminski & Wardrip-Fruin 2018"),
    ("cycles", "cy", "Cycles", ["acyclic", "cycles", "growth-cycles", "closure-cycle", "reset-loop"],
     "Whether the graph loops, and what the loop means.", "Bernstein 1998; Ashwell 2015 (Loop and Grow)"),
    ("persistence", "ps", "Persistence layer", ["within-run", "save-flags", "player-knowledge", "in-fiction-memory", "meta-file"],
     "What survives a reset, route change or new playthrough.", "Inference in research_notes (game_macro_structures Q0)"),
    ("perspective", "pv", "Perspective multiplicity", ["single", "counterpoint", "mirror", "montage", "multi-protagonist"],
     "How many voices or viewpoints the structure carries and how they relate.", "Bernstein 1998; Ryan 2008"),
    ("players", "pl", "Players", ["one", "two", "many"],
     "Number of players the shape is built for.", "Riedl et al. 2011"),
    ("information", "inf", "Information between players", ["shared", "hidden-choice", "asymmetric"],
     "Whether players see the same content and each other's choices.", "Riedl et al. 2011; Dark Pictures / asymmetric co-op sources"),
    ("control", "ctl", "Authorial vs generative control", ["authored", "hybrid", "generative"],
     "From fully pre-authored to system-generated story.", "Riedl et al. 2011 (drama management spectrum); Ryan 2005"),
    ("size", "sz", "Minimum size to work", ["small", "medium", "large"],
     "How much content the shape needs before it shows its effect.", "Ashwell 2015"),
    ("interactivity", "ia", "Ryan's interactivity type", ["external-exploratory", "external-ontological", "internal-exploratory", "internal-ontological"],
     "Ryan's 2x2: is the player inside the world (internal) or outside it, and do choices only explore (exploratory) or change the story (ontological).", "Ryan 2001, Game Studies 1:1"),
    ("plotType", "pt", "Ryan's plot type", ["epic", "dramatic", "epistemic", "mixed"],
     "Ryan's plot types for interactive design: survival in a hostile world, evolving relationships, or investigation.", "Ryan, Interactive Narrative, Plot Types, and Interpersonal Relations"),
]
AXIS_KEY = {a[1]: a[0] for a in AXES}
AXIS_VALUES = {a[0]: a[3] for a in AXES}

SOURCES = [
    ("ashwell2015", "Sam Kabo Ashwell", "Standard Patterns in Choice-Based Games", 2015, "https://heterogenoustasks.wordpress.com/2015/01/26/standard-patterns-in-choice-based-games/"),
    ("short2016", "Emily Short", "Beyond Branching: Quality-Based, Salience-Based, and Waypoint Narrative Structures", 2016, "https://emshort.blog/2016/04/12/beyond-branching-quality-based-and-salience-based-narrative-structures/"),
    ("short2019", "Emily Short", "Storylets: You Want Them", 2019, "https://emshort.blog/2019/11/29/storylets-you-want-them/"),
    ("short2020", "Emily Short", "Pacing Storylet Structures", 2020, "https://emshort.blog/2020/01/21/pacing-storylet-structures/"),
    ("short2009", "Emily Short", "Conversational analysis studies", 2009, "https://emshort.blog/2009/08/08/conversational-analysis-studies/"),
    ("short2013", "Emily Short", "Versu: Conversation Implementation", 2013, "https://emshort.blog/2013/02/26/versu/"),
    ("evans2014", "Richard Evans and Emily Short", "Versu: A Simulationist Storytelling System", 2014, "https://www.cs.uky.edu/~sgware/reading/papers/evans2014versu.pdf"),
    ("conley-tc", "Chris Conley (after Emily Short)", "Threaded Conversation (Inform 7 extension documentation)", None, "https://rileypb.github.io/I7extdocs/10.1/Extensions/Chris%20Conley/Threaded%20Conversation-eg3.html"),
    ("fabulich2011", "Dan Fabulich", "By the Numbers: How to Write a Long Interactive Novel That Doesn't Suck", 2011, "https://www.choiceofgames.com/2011/07/by-the-numbers-how-to-write-a-long-interactive-novel-that-doesnt-suck/"),
    ("strongmorse2010", "Adam Strong-Morse (Choice of Games)", "Vignette Structure as a Means of Controlling Branching", 2010, "https://choiceofgames.com/2010/01/vignette-structure-as-a-means-of-controlling-branching"),
    ("cogforum", "Choice of Games forum", "Structures of interactive games (thread)", None, "https://forum.choiceofgames.com/t/structures-of-interactive-games/7118"),
    ("failbetter2010a", "Failbetter Games (Alexis Kennedy)", "Echo Bazaar narrative structures, part one", 2010, "https://www.failbettergames.com/echo-bazaar-narrative-structures-part-one"),
    ("failbetter2010b", "Failbetter Games (Alexis Kennedy)", "Echo Bazaar narrative structures, part two", 2010, "https://www.failbettergames.com/echo-bazaar-narrative-structures-part-two"),
    ("failbetter2010c", "Failbetter Games (Alexis Kennedy)", "Echo Bazaar narrative structures, part three", 2010, "https://www.failbettergames.com/news/echo-bazaar-narrative-structures-part-three"),
    ("failbetter-new", "Failbetter Games", "New narrative structures", None, "https://www.failbettergames.com/news/new-narrative-structures"),
    ("ink", "inkle", "Writing With Ink (ink documentation)", None, "https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md"),
    ("blooloop2021", "Alfieri and Madison (Blooloop)", "Multi-branching narrative (theme-park opinion)", 2021, "https://blooloop.com/theme-park/opinion/multi-branching-narrative/"),
    ("patrickson2021", "Bronwin Patrickson", "What Do We Call This? (ELO 2021)", 2021, "https://conferences.au.dk/fileadmin/conferences/2021/ELO2021/Full_papers/Bronwin_Patrickson_What_Do_We_Call_This-2___143.pdf"),
    ("crawford2005", "Chris Crawford", "Chris Crawford on Interactive Storytelling (Foldback Schemes)", 2005, "https://www.oreilly.com/library/view/chris-crawford-on/0321278909/ch07.html"),
    ("ryan2001", "Marie-Laure Ryan", "Narrative as Virtual Reality (nine architectures; names via secondary sources)", 2001, "https://immersive-design.gitbook.io/immersive-design/-LVZotDI37V2-xJeHLYj/related-materials"),
    ("ryan2001gs", "Marie-Laure Ryan", "Beyond Myth and Metaphor: The Case of Narrative in Digital Media (Game Studies 1:1)", 2001, "http://web.archive.org/web/2023/http://www.gamestudies.org/0101/ryan/"),
    ("ryan2005", "Marie-Laure Ryan", "Peeling the Onion: Layers of Interactivity in Digital Narrative Texts", 2005, "https://marilaur.info/onion.htm"),
    ("ryan2008", "Marie-Laure Ryan", "Multivariant Narratives (A Companion to Digital Literary Studies, ch. 28)", 2008, "https://companions.digitalhumanities.org/DH/content/9781405103213_chapter_28.html"),
    ("ryan-plot", "Marie-Laure Ryan", "Interactive Narrative, Plot Types, and Interpersonal Relations", None, "https://www.academia.edu/11929989/Interactive_Narrative_Plot_Types_and_Interpersonal_Relations"),
    ("bernstein1998", "Mark Bernstein", "Patterns of Hypertext (Hypertext '98)", 1998, "https://www.eastgate.com/patterns/Print.html"),
    ("aarseth1997", "Espen Aarseth", "Cybertext: Perspectives on Ergodic Literature", 1997, "https://monoskop.org/images/e/e0/Aarseth_Espen_J_Cybertext_Perspectives_on_Ergodic_Literature.pdf"),
    ("joyce-koskimaa", "Michael Joyce (via Koskimaa)", "Exploratory vs constructive hypertext", None, "https://users.jyu.fi/~koskimaa/thesis/chapter3.htm"),
    ("murray1997", "Janet Murray", "Hamlet on the Holodeck (multiform story; maze vs rhizome, via secondary sources)", 1997, "https://scalar.case.edu/aiqs-workbook-spring-2026/janet-murrays-agency"),
    ("koenitz2018", "Hartmut Koenitz", "SPP model (System, Process, Product), ICIDS 2018", 2018, "https://api.crossref.org/works/10.1007%2F978-3-030-04028-4_8"),
    ("koenitz2021", "Koenitz, Eladhari, Louchart and Nack", "Solving the Babylonian Confusion: an Encyclopedia for Interactive Digital Narrative (ELO 2021)", 2021, "https://conferences.au.dk/fileadmin/conferences/2021/ELO2021/Full_papers/Hartmut_Koenitz__Mirjam_Eladhari__Sandy_Louchart_and_Frank_Nack_Solving_the_Babylonian_Confusion__an_Encyclopedia_for_Interactive_Digital_Narrative__197.pdf"),
    ("carstensdottir2019", "Carstensdottir, Kleinman and Seif El-Nasr", "Player interaction in narrative games: structure and narrative progression mechanics (FDG 2019)", 2019, "https://researchr.org/publication/CarstensdottirK19"),
    ("partlan2018", "Partlan et al.", "Exploratory Automated Analysis of Structural Features of Interactive Narrative (AIIDE 2018)", 2018, "https://ojs.aaai.org/index.php/AIIDE/article/view/13019"),
    ("swinehart", "Christian Swinehart", "One Book, Many Readings", None, "https://samizdat.co/cyoa/"),
    ("millard2022", "David E. Millard", "Strange Patterns: Structure and Post-Structure in Interactive Digital Narratives (The Authoring Problem)", 2022, "https://eprints.soton.ac.uk/458014/1/Strange_Patterns.pdf"),
    ("millard2022nht", "David E. Millard", "Authoring with IDN Structural Patterns (NHT'22)", 2022, "https://nht.ecs.soton.ac.uk/2022/papers/millardNHT.pdf"),
    ("millard2013", "Millard, Hargood, Jewell and Weal", "Canyons, deltas and plains: towards a unified sculptural model of location-based hypertext (HT'13)", 2013, "https://eprints.soton.ac.uk/349937/"),
    ("hargood2016", "Hargood, Hunt, Weal and Millard", "Patterns of Sculptural Hypertext in Location Based Narratives (HT'16)", 2016, "https://eprints.soton.ac.uk/390748/"),
    ("tiree2017", "Hargood et al.", "Tiree Tales (HT'17)", 2017, "https://eprints.bournemouth.ac.uk/29301/1/HT17.pdf"),
    ("spawforth2018", "Spawforth, Gibbins and Millard", "Uncommon Patterns: Authoring with Story Specific Structures (ICIDS 2018 workshop, via Millard NHT'22)", 2018, "https://nht.ecs.soton.ac.uk/2022/papers/millardNHT.pdf"),
    ("kreminski2018", "Max Kreminski and Noah Wardrip-Fruin", "Sketching a Map of the Storylets Design Space (ICIDS 2018)", 2018, "https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf"),
    ("riedl2011", "Riedl, Li, Ai and Ram", "Robust and Authorable Multiplayer Storytelling Experiences (MUSE, AIIDE 2011)", 2011, "https://faculty.cc.gatech.edu/~riedl/pubs/aiide11.pdf"),
    ("freed2014", "Alexander Freed", "Branching Conversation Systems and the Working Writer, part 2", 2014, "https://www.gamedeveloper.com/design/branching-conversation-systems-and-the-working-writer-part-2-design-considerations"),
    ("freed2014c", "Alexander Freed", "Branching Conversation Systems and the Working Writer, part 3", 2014, "https://www.alexanderfreed.com/2014/09/17/branching-conversation-systems-and-the-working-writer-part-3-building-a-conversation-tree/"),
    ("strayspark", "Strayspark", "Designing dialogue trees (blog; names 'diamond' without definition)", None, "https://www.strayspark.studio/blog/designing-dialogue-trees-branching-narrative"),
    ("ruskin2012", "Elan Ruskin (Valve)", "AI-driven Dynamic Dialog through Fuzzy Pattern Matching (GDC 2012)", 2012, "https://www.gdcvault.com/play/1015528/AI-driven-Dynamic-Dialog-through"),
    ("yarn", "Yarn Spinner", "Storylets and Saliency: a primer", None, "https://docs.yarnspinner.dev/write-yarn-scripts/advanced-scripting/storylets-and-saliency-a-primer"),
    ("heavensvault", "Game Developer (inkle)", "Ideas and dynamic conversation in Heaven's Vault", None, "https://www.gamedeveloper.com/business/ideas-and-dynamic-conversation-in-heaven-s-vault"),
    ("disco2016", "ZA/UM", "Disco Elysium devblog: On skill checks", 2016, "https://discoelysium.com/devblog/2016/09/19/on-skill-checks"),
    ("disco2016b", "ZA/UM", "Disco Elysium devblog: Active skill checks", 2016, "https://discoelysium.com/devblog/2016/10/06/active-skill-checks"),
    ("oxenfree", "GamesRadar / Wikipedia", "Interrupt dialogue in Oxenfree", None, "https://gamesradar.com/interrupt-dialogue-in-oxenfree-makes-conversations-feel-natural"),
    ("firewatch", "Aimee Zhang", "Firewatch Game Narrative Review (GDC 2019)", 2019, "https://media.gdcvault.com/gdc2019/GameNarrativeReview/Aimee%20Zhang_Firewatch%20GDC%20Game%20Narrative%20Review.pdf"),
    ("hades-gd", "Game Developer", "How Supergiant weaves narrative rewards into Hades' cycle of perpetual death", None, "https://gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death"),
    ("hades-inlander", "Inlander", "Hades writer Greg Kasavin on how he made video game deaths drive a feel-good story", None, "https://inlander.com/culture/hades-writer-greg-kasavin-on-how-he-made-video-game-deaths-drive-a-feel-good-story-22725237"),
    ("frangie2023", "Frangie (GDC Game Narrative Review)", "Mass Effect narrative review paper", 2023, "https://media.gdcvault.com/gdc2023/GNR/Frangie+Paper+(1).pdf"),
    ("techraptor-me", "TechRaptor", "Bullet points: Mass Effect's dialogue wheel", None, "https://techraptor.net/content/bullet-points-mass-effects-dialogue-wheel"),
    ("telltale-gb", "GamesBeat", "The illusion of player choice in The Walking Dead", None, "https://gamesbeat.com/the-illusion-of-player-choice-in-the-walking-dead/"),
    ("aceattorney", "StrategyWiki", "Phoenix Wright: Ace Attorney / Gameplay", None, "https://strategywiki.org/wiki/Phoenix_Wright%3A_Ace_Attorney/Gameplay"),
    ("endsky2022", "Towards the End Sky", "The Anatomy of Visual Novels: Common Route", 2022, "https://towardstheendsky.blogspot.com/2022/07/the-anatomy-of-visual-novels-common-route.html"),
    ("endsky2023", "Towards the End Sky", "The True Ending: Anatomy of Visual Novels", 2023, "https://towardstheendsky.blogspot.com/2023/03/the-true-ending-anatomy-of-visual-novels.html"),
    ("fuwanovel", "Fuwanovel forums", "True routes (thread)", None, "https://forums.fuwanovel.moe/topic/19305-true-routes"),
    ("typemoon", "TYPE-MOON wiki", "Unlimited Blade Works (route)", None, "https://typemoon.fandom.com/wiki/Unlimited_Blade_Works_%28route%29"),
    ("vlr-gd", "Game Developer", "Virtue's Last Reward: The Art of Correcting Mistakes", None, "https://www.gamedeveloper.com/design/virtue-s-last-reward-the-art-of-correcting-mistakes"),
    ("wiki-428", "Wikipedia", "428: Shibuya Scramble", None, "https://en.wikipedia.org/wiki/428:_Shibuya_Scramble"),
    ("zarf2025", "Andrew Plotkin", "Whence metroidvania", 2025, "https://www.blog.zarfhome.com/2025/04/whence-metroidvania"),
    ("outerwilds-gd", "Game Developer", "Outer Wilds critical analysis", None, "https://gamedeveloper.com/design/outer-wilds-critical-analysis"),
    ("echoweaver", "Unity blog", "Echo Weaver time loop", None, "https://unity.com/blog/echo-weaver-time-loop-unity"),
    ("slay-gd", "Game Developer", "Deep dive: player-centered narrative design in Slay the Princess", None, "https://gamedeveloper.com/design/deep-dive-player-centered-narrative-design-in-slay-the-princess"),
    ("wiki-nier", "Wikipedia", "NieR: Automata", None, "https://en.wikipedia.org/wiki/Nier:_Automata"),
    ("undertale-wiki", "Undertale Wiki", "Reset", None, "https://undertale.wiki/w/Reset"),
    ("witcher2-gp", "Gamepressure", "The Witcher 2 guide: Act 3", None, "https://www.gamepressure.com/thewitcher2assassinsofkings/act-3/z92ca3"),
    ("detroit-ps", "Push Square", "David Cage on Detroit: Become Human's branching narrative", 2018, "https://www.pushsquare.com/news/2018/08/david_cage_offers_behind_the_scenes_look_at_detroit_become_humans_complex_branching_narrative"),
    ("ingold2017", "Jon Ingold (Xsolla summary)", "Narrative Sorcery: Coherent Storytelling in an Open World (GDC 2017)", 2017, "https://accelerator.xsolla.com/blog/narrative-sorcery-coherent-storytelling-in-an-open-world"),
    ("wiki-herstory", "Wikipedia", "Her Story (video game)", None, "https://en.wikipedia.org/wiki/Her_Story_(video_game)"),
    ("wiki-tellinglies", "Wikipedia", "Telling Lies (video game)", None, "https://en.wikipedia.org/wiki/Telling_Lies_(video_game)"),
    ("wiki-obradinn", "Wikipedia", "Return of the Obra Dinn", None, "https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn"),
    ("wiki-goldenidol", "Wikipedia", "The Case of the Golden Idol", None, "https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol"),
    ("wiki-majora", "Wikipedia", "The Legend of Zelda: Majora's Mask", None, "https://en.wikipedia.org/wiki/The_Legend_of_Zelda:_Majora%27s_Mask"),
    ("wiki-12min", "Wikipedia", "12 Minutes", None, "https://en.wikipedia.org/wiki/12_Minutes"),
    ("wiki-forgottencity", "Wikipedia", "The Forgotten City", None, "https://en.wikipedia.org/wiki/The_Forgotten_City"),
    ("wiki-deathloop", "Wikipedia", "Deathloop", None, "https://en.wikipedia.org/wiki/Deathloop"),
    ("wiki-steinsgate", "Wikipedia", "Steins;Gate", None, "https://en.wikipedia.org/wiki/Steins;Gate"),
    ("wiki-ddlc", "Wikipedia", "Doki Doki Literature Club!", None, "https://en.wikipedia.org/wiki/Doki_Doki_Literature_Club!"),
    ("wiki-inscryption", "Wikipedia", "Inscryption", None, "https://en.wikipedia.org/wiki/Inscryption"),
    ("wiki-me2", "Wikipedia", "Mass Effect 2", None, "https://en.wikipedia.org/wiki/Mass_Effect_2"),
    ("wiki-untildawn", "Wikipedia", "Until Dawn", None, "https://en.wikipedia.org/wiki/Until_Dawn"),
    ("wiki-heavyrain", "Wikipedia", "Heavy Rain", None, "https://en.wikipedia.org/wiki/Heavy_Rain"),
    ("wiki-detroit", "Wikipedia", "Detroit: Become Human", None, "https://en.wikipedia.org/wiki/Detroit:_Become_Human"),
    ("wiki-stanley", "Wikipedia", "The Stanley Parable", None, "https://en.wikipedia.org/wiki/The_Stanley_Parable"),
    ("wiki-edithfinch", "Wikipedia", "What Remains of Edith Finch", None, "https://en.wikipedia.org/wiki/What_Remains_of_Edith_Finch"),
    ("wiki-krz", "Wikipedia", "Kentucky Route Zero", None, "https://en.wikipedia.org/wiki/Kentucky_Route_Zero"),
    ("wiki-pentiment", "Wikipedia", "Pentiment (video game)", None, "https://en.wikipedia.org/wiki/Pentiment_(video_game)"),
    ("wiki-bg3", "Wikipedia", "Baldur's Gate 3", None, "https://en.wikipedia.org/wiki/Baldur%27s_Gate_3"),
    ("wiki-80days", "Wikipedia", "80 Days (2014 video game)", None, "https://en.wikipedia.org/wiki/80_Days_(2014_video_game)"),
    ("atropes-groundhog", "All The Tropes", "Groundhog Day Loop", None, "https://allthetropes.org/wiki/Groundhog_Day_Loop"),
    ("rimworld-wiki", "RimWorld Wiki", "AI Storytellers", None, "https://rimworldwiki.com/wiki/AI_storytellers"),
    ("darkpictures", "PC Gamer", "Your friend might get you killed in Man of Medan's co-op mode", 2019, "https://pcgamer.com/your-friend-might-get-you-killed-in-man-of-medans-co-op-mode"),
    ("darkpictures-bn", "Bandai Namco", "Man of Medan multiplayer walkthrough: Shared Story", None, "https://en.bandainamcoent.eu/news/the-dark-pictures-man-of-medan-multiplayer-walkthrough-shared-story"),
    ("awayout", "Digital Trends", "A Way Out review", 2018, "https://digitaltrends.com/gaming/a-way-out-review"),
    ("hazelight", "The Ringer", "Josef Fares interview (It Takes Two)", 2021, "https://www.theringer.com/platform/amp/2021/4/22/22396763/josef-fares-it-takes-two-interview-co-op-gaming"),
    ("asym-coop", "murdermysteryfor2.com", "Asymmetric information co-op games (blog)", None, "https://murdermysteryfor2.com/blog/asymmetric-information-coop-games/"),
    ("wiki-elsewhere", "Wikipedia", "Elsewhere Electric", None, "https://en.wikipedia.org/wiki/Elsewhere_Electric"),
    ("taylorlaird2016", "Jay Taylor-Laird", "The Shapes in Your Story: Narrative Mapping Frameworks (GDC 2016)", 2016, "https://gdcvault.com/play/1023443/contactUs"),
    ("medium-bifurcation", "Medium (Narrative and New Media)", "Narrative bifurcation", None, "https://medium.com/narrative-and-new-media/narrative-bifurcation-27671a314686"),
    ("pmc-nexus", "PMC article citing Ryan 2001 p. 247", "At the nexus of ludology and narratology", None, "https://pmc.ncbi.nlm.nih.gov/articles/PMC9978239/"),
]

NODE_KINDS = {"s": "start", "e": "end", "x": "bad-end", "n": "node", "h": "hub", "g": "gate",
              "p": "pool", "v": "state", "A": "player-a", "B": "player-b", "k": "knowledge"}
EDGE_KINDS = {"c": "choice", "f": "flow", "r": "return", "l": "loop", "o": "optional", "g": "gate",
              "w": "state-write", "R": "state-read", "x": "cross-player", "S": "select", "q": "search"}
GROUP_KINDS = {"act", "player-a", "player-b", "pool", "loop"}


def _split(s, sep="|"):
    if not s:
        return []
    return [p.strip() for p in s.split(sep) if p.strip()]


def D(nodes, edges, caption, groups=""):
    """nodes: 'a:20,60,s b:60,60' ; edges: 'a-b,c:c b-d' ; groups: 'label,x,y,w,h,kind | ...'"""
    ns = []
    for tok in nodes.split():
        nid, rest = tok.split(":")
        parts = rest.split(",")
        x, y = float(parts[0]), float(parts[1])
        kind = NODE_KINDS[parts[2]] if len(parts) > 2 else "node"
        ns.append({"id": nid, "x": int(x) if x == int(x) else x, "y": int(y) if y == int(y) else y, "kind": kind})
    es = []
    for tok in edges.split():
        if ":" in tok:
            body, k = tok.split(":")
            kind = EDGE_KINDS[k]
        else:
            body, kind = tok, "flow"
        src, dsts = body.split("-")
        for d in dsts.split(","):
            es.append({"from": src, "to": d, "kind": kind})
    gs = []
    for g in _split(groups):
        label, x, y, w, h, kind = [p.strip() for p in g.split(",")]
        gs.append({"label": label, "x": int(x), "y": int(y), "w": int(w), "h": int(h), "kind": kind})
    d = {"width": 200, "height": 120, "nodes": ns, "edges": es}
    if gs:
        d["groups"] = gs
    d["caption"] = caption
    return d


PATTERNS = []


def P(id, name, family, scale, summary, structure, stateUse, experience, strengths, weaknesses,
      examples, namedBy, related, axes, confidence, diagram, aliases="", twoPlayer=None):
    rec = {
        "id": id, "name": name, "aliases": _split(aliases), "family": family, "scale": scale,
        "summary": summary, "structure": structure, "stateUse": stateUse, "experience": experience,
        "strengths": _split(strengths), "weaknesses": _split(weaknesses),
        "examples": [{"title": e.split("::")[0].strip(), "note": e.split("::")[1].strip() if "::" in e else ""} for e in _split(examples)],
        "namedBy": [{"source": n.split(":", 1)[0].strip(), "term": n.split(":", 1)[1].strip()} for n in _split(namedBy)],
        "relatedIds": related.split(),
        "axes": {AXIS_KEY[kv.split("=")[0]]: kv.split("=")[1] for kv in axes.split()},
        "confidence": confidence,
    }
    if twoPlayer:
        rec["twoPlayerNotes"] = twoPlayer
    rec["diagram"] = diagram
    PATTERNS.append(rec)
    return rec
