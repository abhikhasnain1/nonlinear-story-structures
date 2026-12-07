# Source of the "Build it" recipes. Each code string is the full snippet shown to readers.
# Twine snippets use Twee notation: every ":: Name" line starts a new passage.

def c(s):
    return s.strip("\n") + "\n"

TOOLS = [
    {"id": "harlowe", "name": "Twine 2 with Harlowe 3", "url": "https://twinery.org", "free": True,
     "note": "Twine's default story format: draw passages on a map and link them, good for a first branching story in the browser."},
    {"id": "sugarcube", "name": "Twine 2 with SugarCube 2", "url": "https://www.motoslave.net/sugarcube/2/", "free": True,
     "note": "A Twine story format with saves, macros and JavaScript access, good when a Twine story needs more state and logic."},
    {"id": "ink", "name": "ink (inkle)", "url": "https://www.inklestudios.com/ink/", "free": True,
     "note": "A writing-first scripting language with the Inky editor, good for dense branching text that you can also drop into Unity, Godot or the web."},
    {"id": "choicescript", "name": "ChoiceScript", "url": "https://www.choiceofgames.com/make-your-own-games/choicescript-intro/", "free": True,
     "note": "A plain-text language for stat-driven multiple-choice novels; free for non-commercial use, selling a game needs an agreement with Choice of Games."},
    {"id": "renpy", "name": "Ren'Py", "url": "https://www.renpy.org", "free": True,
     "note": "A visual novel engine with Python underneath, good for illustrated stories with menus and full games for desktop, mobile and web."},
    {"id": "yarn", "name": "Yarn Spinner", "url": "https://www.yarnspinner.dev", "free": True,
     "note": "A dialogue language for games in Unity, Godot and Unreal, with built-in saliency for picking the best line or scene (version 3)."},
]

R = []

# 1 -------------------------------------------------------------------------
R.append({
"id": "linear-passages",
"name": "Linear passages",
"what": "Scenes play one after another in a fixed order, with nothing for the reader to choose. Use it for the spine of a story, cut-scenes, and set pieces.",
"code": {
"harlowe": c(r'''
:: Start
You wake before dawn. The house is silent.
[[Go downstairs->Kitchen]]

:: Kitchen
The kettle is still warm. Someone was here.
[[Step outside->Garden]]

:: Garden
The gate is open. THE END.
'''),
"sugarcube": c(r'''
:: Start
You wake before dawn. The house is silent.
[[Go downstairs|Kitchen]]

:: Kitchen
The kettle is still warm. Someone was here.
[[Step outside|Garden]]

:: Garden
The gate is open. THE END.
'''),
"ink": c(r'''
You wake before dawn. The house is silent.
-> kitchen

=== kitchen ===
The kettle is still warm. Someone was here.
-> garden

=== garden ===
The gate is open.
-> END
'''),
"choicescript": c(r'''
You wake before dawn. The house is silent.
*page_break Go downstairs
The kettle is still warm. Someone was here.
*page_break Step outside
The gate is open.
*finish
'''),
"renpy": c(r'''
label start:
    "You wake before dawn. The house is silent."
    jump kitchen

label kitchen:
    "The kettle is still warm. Someone was here."
    jump garden

label garden:
    "The gate is open."
    return
'''),
"yarn": c(r'''
title: Start
---
You wake before dawn. The house is silent.
<<jump Kitchen>>
===
title: Kitchen
---
The kettle is still warm. Someone was here.
<<jump Garden>>
===
title: Garden
---
The gate is open.
===
'''),
},
"notes": {
"ink": "ink text simply flows on; add a single + [Continue] choice where you want the reader to click.",
"renpy": "Each line waits for a click, so a linear Ren'Py scene needs no extra code.",
},
})

# 2 -------------------------------------------------------------------------
R.append({
"id": "branching-choice",
"name": "A choice that branches",
"what": "The reader picks one option and the story splits into separate scenes that do not meet again. Use it for forks, different endings and early route splits.",
"code": {
"harlowe": c(r'''
:: Start
A stranger offers you a ride.
[[Accept->Car]]
[[Walk on->Road]]

:: Car
You ride into the city. THE END.

:: Road
You walk into the storm. THE END.
'''),
"sugarcube": c(r'''
:: Start
A stranger offers you a ride.
[[Accept|Car]]
[[Walk on|Road]]

:: Car
You ride into the city. THE END.

:: Road
You walk into the storm. THE END.
'''),
"ink": c(r'''
A stranger offers you a ride.
* [Accept] -> car
* [Walk on] -> road

=== car ===
You ride into the city.
-> END

=== road ===
You walk into the storm.
-> END
'''),
"choicescript": c(r'''
A stranger offers you a ride.
*choice
  #Accept.
    You ride into the city.
    *finish
  #Walk on.
    You walk into the storm.
    *finish
'''),
"renpy": c(r'''
label start:
    "A stranger offers you a ride."
    menu:
        "Accept":
            jump car
        "Walk on":
            jump road

label car:
    "You ride into the city."
    return

label road:
    "You walk into the storm."
    return
'''),
"yarn": c(r'''
title: Start
---
A stranger offers you a ride.
-> Accept
    <<jump Car>>
-> Walk on
    <<jump Road>>
===
title: Car
---
You ride into the city.
===
title: Road
---
You walk into the storm.
===
'''),
},
})

# 3 -------------------------------------------------------------------------
R.append({
"id": "branch-and-rejoin",
"name": "Branches that rejoin (bottleneck)",
"what": "The story splits for a scene or two, then every branch arrives at the same shared scene, carrying a variable that remembers the difference. Use it to give real choices without writing a separate story for each one.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $wet to false)

:: Start
The bridge is out.
[[Swim across->Swim]]
[[Find the ferry->Ferry]]

:: Swim
(set: $wet to true)
The river is cold. You crawl up the far bank.
[[Go on->Village]]

:: Ferry
The ferryman takes your last coin.
[[Go on->Village]]

:: Village
Every path ends up in the village.
(if: $wet)[You drip on the inn's floor.](else:)[You arrive dry, but poor.]
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $wet to false>>

:: Start
The bridge is out.
[[Swim across|Swim]]
[[Find the ferry|Ferry]]

:: Swim
<<set $wet to true>>
The river is cold. You crawl up the far bank.
[[Go on|Village]]

:: Ferry
The ferryman takes your last coin.
[[Go on|Village]]

:: Village
Every path ends up in the village.
<<if $wet>>You drip on the inn's floor.<<else>>You arrive dry, but poor.<</if>>
'''),
"ink": c(r'''
VAR wet = false

The bridge is out.
* [Swim across]
    ~ wet = true
    The river is cold. You crawl up the far bank.
* [Find the ferry]
    The ferryman takes your last coin.
- Every path ends up in the village.
{wet: You drip on the inn's floor.|You arrive dry, but poor.}
-> END
'''),
"choicescript": c(r'''
*create wet false
The bridge is out.
*choice
  #Swim across.
    *set wet true
    The river is cold. You crawl up the far bank.
    *goto village
  #Find the ferry.
    The ferryman takes your last coin.
    *goto village
*label village
Every path ends up in the village.
@{wet You drip on the inn's floor.|You arrive dry, but poor.}
*finish
'''),
"renpy": c(r'''
default wet = False

label start:
    "The bridge is out."
    menu:
        "Swim across":
            $ wet = True
            "The river is cold. You crawl up the far bank."
        "Find the ferry":
            "The ferryman takes your last coin."
    "Every path ends up in the village."
    if wet:
        "You drip on the inn's floor."
    else:
        "You arrive dry, but poor."
    return
'''),
"yarn": c(r'''
title: Start
---
<<declare $wet = false>>
The bridge is out.
-> Swim across
    <<set $wet to true>>
    The river is cold. You crawl up the far bank.
-> Find the ferry
    The ferryman takes your last coin.
Every path ends up in the village.
<<if $wet>>
    You drip on the inn's floor.
<<else>>
    You arrive dry, but poor.
<<endif>>
===
'''),
},
"notes": {
"ink": "The - line is a gather: every choice above it flows into it. ink calls this pattern a weave.",
"choicescript": "@{wet first|second} prints the first text when wet is true. ChoiceScript does not allow an *if block to fall through into *else, so short variations use @{} and longer ones use *goto.",
"renpy": "After a menu choice's block ends, Ren'Py carries on with the line after the menu, so the rejoin is automatic.",
"yarn": "After an option's indented lines run, the dialogue continues below the option group.",
},
})

# 4 -------------------------------------------------------------------------
R.append({
"id": "hub-and-return",
"name": "A hub you return to",
"what": "A central scene offers several places to go, and each one leads back to the centre; an exit opens once enough has been seen. Use it for towns, conversation menus and any explore-then-leave section.",
"code": {
"harlowe": c(r'''
:: Square
The town square. Where now?
[[The well->Well]]
[[The chapel->Chapel]]
(if: (visited: "Well") and (visited: "Chapel"))[ [[Leave town->Road]] ]

:: Well
A coin glints in the water.
[[Back->Square]]

:: Chapel
The bell rope has been cut.
[[Back->Square]]

:: Road
You leave town with two mysteries.
'''),
"sugarcube": c(r'''
:: Square
The town square. Where now?
[[The well|Well]]
[[The chapel|Chapel]]
<<if visited("Well", "Chapel")>>[[Leave town|Road]]<</if>>

:: Well
A coin glints in the water.
[[Back|Square]]

:: Chapel
The bell rope has been cut.
[[Back|Square]]

:: Road
You leave town with two mysteries.
'''),
"ink": c(r'''
-> square

=== square ===
The town square. Where now?
+ [The well] -> well
+ [The chapel] -> chapel
+ {well and chapel} [Leave town] -> road

=== well ===
A coin glints in the water.
-> square

=== chapel ===
The bell rope has been cut.
-> square

=== road ===
You leave town with two mysteries.
-> END
'''),
"choicescript": c(r'''
*create saw_well false
*create saw_chapel false
*label square
The town square. Where now?
*choice
  #The well.
    A coin glints in the water.
    *set saw_well true
    *goto square
  #The chapel.
    The bell rope has been cut.
    *set saw_chapel true
    *goto square
  *if (saw_well and saw_chapel) #Leave town.
    You leave town with two mysteries.
    *finish
'''),
"renpy": c(r'''
default saw_well = False
default saw_chapel = False

label start:
    jump square

label square:
    menu:
        "The town square. Where now?"
        "The well":
            $ saw_well = True
            "A coin glints in the water."
            jump square
        "The chapel":
            $ saw_chapel = True
            "The bell rope has been cut."
            jump square
        "Leave town" if saw_well and saw_chapel:
            "You leave town with two mysteries."
            return
'''),
"yarn": c(r'''
title: Square
---
The town square. Where now?
-> The well
    <<jump Well>>
-> The chapel
    <<jump Chapel>>
-> Leave town <<if visited("Well") and visited("Chapel")>>
    You leave town with two mysteries.
===
title: Well
---
A coin glints in the water.
<<jump Square>>
===
title: Chapel
---
The bell rope has been cut.
<<jump Square>>
===
'''),
},
"notes": {
"harlowe": "(visited:) needs Harlowe 3.3 or later, which ships with current Twine 2. On older versions use (history:) contains \"Well\".",
"sugarcube": "visited() with several names returns the lowest count, so it is 0 until every listed passage has been seen.",
"ink": "In ink a knot's name is also its visit count, so {well and chapel} is true once both were read.",
},
})

# 5 -------------------------------------------------------------------------
R.append({
"id": "exhaustible-options",
"name": "Options that run out (once-only, sticky, fallback)",
"what": "Once-only options vanish after they are picked, a sticky option stays, and a fallback plays by itself when the once-only options are used up. Use it for conversation topics and for searching a room.",
"code": {
"harlowe": c(r'''
:: Ask
"Anything else?" asks the clerk.
(if: (visited: "Fire") and (visited: "Owner"))["That's all I know," she says. THE END.](else:)[
(unless: (visited: "Fire"))[ [[Ask about the fire->Fire]] ]
(unless: (visited: "Owner"))[ [[Ask about the owner->Owner]] ]
[[Look at the clock->Clock]]
]

:: Fire
"It started in the cellar."
[[Back->Ask]]

:: Owner
"He has gone abroad."
[[Back->Ask]]

:: Clock
It is late.
[[Back->Ask]]
'''),
"sugarcube": c(r'''
:: Ask
"Anything else?" asks the clerk.
<<if visited("Fire", "Owner")>>
"That's all I know," she says. THE END.
<<else>>
<<if not visited("Fire")>>[[Ask about the fire|Fire]]<</if>>
<<if not visited("Owner")>>[[Ask about the owner|Owner]]<</if>>
[[Look at the clock|Clock]]
<</if>>

:: Fire
"It started in the cellar."
[[Back|Ask]]

:: Owner
"He has gone abroad."
[[Back|Ask]]

:: Clock
It is late.
[[Back|Ask]]
'''),
"ink": c(r'''
-> ask

=== ask ===
"Anything else?" asks the clerk.
* (fire) [Ask about the fire] "It started in the cellar."
    -> ask
* (owner) [Ask about the owner] "He has gone abroad."
    -> ask
+ {not (fire and owner)} [Look at the clock] It is late.
    -> ask
* ->
    "That's all I know," she says.
    -> END
'''),
"choicescript": c(r'''
*create asked 0
*label ask
"Anything else?" asks the clerk.
*if asked = 2
  "That's all I know," she says.
  *finish
*choice
  *hide_reuse #Ask about the fire.
    "It started in the cellar."
    *set asked +1
    *goto ask
  *hide_reuse #Ask about the owner.
    "He has gone abroad."
    *set asked +1
    *goto ask
  #Look at the clock.
    It is late.
    *goto ask
'''),
"renpy": c(r'''
default asked = set()

label start:
    jump ask

label ask:
    menu:
        set asked
        "\"Anything else?\" asks the clerk."
        "Ask about the fire":
            "\"It started in the cellar.\""
            jump ask
        "Ask about the owner":
            "\"He has gone abroad.\""
            jump ask
        "Look at the clock" if len(asked) < 2:
            $ asked.discard("Look at the clock")
            "It is late."
            jump ask
    "\"That's all I know,\" she says."
    return
'''),
"yarn": c(r'''
title: Ask
---
<<declare $asked = 0>>
"Anything else?" asks the clerk.
<<if $asked >= 2>>
    "That's all I know," she says.
    <<stop>>
<<endif>>
-> Ask about the fire <<once>>
    "It started in the cellar."
    <<set $asked to $asked + 1>>
-> Ask about the owner <<once>>
    "He has gone abroad."
    <<set $asked to $asked + 1>>
-> Look at the clock
    It is late.
<<jump Ask>>
===
'''),
},
"notes": {
"ink": "* choices are once-only, + choices are sticky, and a choice with no text (* ->) is a fallback that ink takes by itself when nothing else is left.",
"choicescript": "*hide_reuse hides an option after it is used; *disable_reuse greys it out instead. ChoiceScript has no automatic fallback, so a counter triggers it.",
"renpy": "With a menu set, picked captions are hidden, and when no choice is left the menu is skipped, so the line after the menu acts as the fallback. The sticky option removes itself from the set.",
"yarn": "<<once>> on an option needs Yarn Spinner 3. In version 2, use a variable per option: -> Ask about the fire <<if not $asked_fire>>.",
},
})

# 6 -------------------------------------------------------------------------
R.append({
"id": "flag-gate",
"name": "Set a flag, check it later (gate)",
"what": "One scene sets a true/false variable and a later option or passage only opens when it is true. Use it for keys, clues, promises and anything that unlocks or locks content.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $hasKey to false)

:: Hall
(unless: $hasKey)[A brass key hangs by the stairs. (link: "Take the key")[(set: $hasKey to true)You pocket it.]]
[[Go to the cellar door->Door]]

:: Door
(if: $hasKey)[The key turns. [[Go down->Cellar]] ](else:)[The door is locked.]
[[Back->Hall]]

:: Cellar
Darkness, and something breathing.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $hasKey to false>>

:: Hall
<<if not $hasKey>>A brass key hangs by the stairs. [[Take the key|Hall][$hasKey to true]]<</if>>
[[Go to the cellar door|Door]]

:: Door
<<if $hasKey>>The key turns. [[Go down|Cellar]]<<else>>The door is locked.<</if>>
[[Back|Hall]]

:: Cellar
Darkness, and something breathing.
'''),
"ink": c(r'''
VAR has_key = false
-> hall

=== hall ===
{not has_key: A brass key hangs by the stairs.}
* [Take the key]
    ~ has_key = true
    You pocket it.
    -> hall
+ [Go to the cellar door] -> door

=== door ===
{has_key: The key turns.|The door is locked.}
+ {has_key} [Go down] -> cellar
+ [Back] -> hall

=== cellar ===
Darkness, and something breathing.
-> END
'''),
"choicescript": c(r'''
*create has_key false
*label hall
*if not(has_key)
  A brass key hangs by the stairs.
*choice
  *if (not(has_key)) #Take the key.
    You pocket it.
    *set has_key true
    *goto hall
  #Go to the cellar door.
    *goto door
*label door
*choice
  *selectable_if (has_key) #Unlock the door and go down.
    Darkness, and something breathing.
    *finish
  #Go back.
    *goto hall
'''),
"renpy": c(r'''
default has_key = False

label start:
    jump hall

label hall:
    menu:
        "A dim hall."
        "Take the brass key" if not has_key:
            $ has_key = True
            "You pocket it."
            jump hall
        "Go to the cellar door":
            jump door

label door:
    if not has_key:
        "The door is locked."
        jump hall
    "The key turns. Darkness, and something breathing."
    return
'''),
"yarn": c(r'''
title: Hall
---
<<declare $has_key = false>>
<<if not $has_key>>
    A brass key hangs by the stairs.
<<endif>>
-> Take the key <<if not $has_key>>
    <<set $has_key to true>>
    You pocket it.
    <<jump Hall>>
-> Go to the cellar door
    <<jump Door>>
===
title: Door
---
<<if $has_key>>
    The key turns. Darkness, and something breathing.
<<else>>
    The door is locked.
    <<jump Hall>>
<<endif>>
===
'''),
},
"notes": {
"choicescript": "*selectable_if shows a locked option greyed out; *if hides it completely.",
"sugarcube": "[[Text|Passage][$var to value]] is a setter link: it sets the variable as the reader follows the link.",
},
})

# 7 -------------------------------------------------------------------------
R.append({
"id": "quality-threshold",
"name": "A number that rises and falls, with a threshold",
"what": "Choices add to or take from a number (trust, money, fear), and an option opens once the number passes a threshold. Use it for relationships, resources, skills and menace meters.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $trust to 0)

:: Talk
The informant watches you. Trust is $trust.
(link-reveal-goto: "Share a secret", "Talk")[(set: $trust to it + 2)]
(link-reveal-goto: "Threaten her", "Talk")[(set: $trust to it - 1)]
(if: $trust >= 3)[ [[Ask for the name->Name]] ]

:: Name
"Mara Voss," she whispers.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $trust to 0>>

:: Talk
The informant watches you. Trust is $trust.
[[Share a secret|Talk][$trust += 2]]
[[Threaten her|Talk][$trust -= 1]]
<<if $trust gte 3>>[[Ask for the name|Name]]<</if>>

:: Name
"Mara Voss," she whispers.
'''),
"ink": c(r'''
VAR trust = 0
-> talk

=== talk ===
The informant watches you. Trust is {trust}.
+ [Share a secret]
    ~ trust += 2
+ [Threaten her]
    ~ trust -= 1
+ {trust >= 3} [Ask for the name] -> name
- -> talk

=== name ===
"Mara Voss," she whispers.
-> END
'''),
"choicescript": c(r'''
*create trust 0
*label talk
The informant watches you. Trust is ${trust}.
*choice
  #Share a secret.
    *set trust +2
    *goto talk
  #Threaten her.
    *set trust -1
    *goto talk
  *if (trust >= 3) #Ask for the name.
    "Mara Voss," she whispers.
    *finish
'''),
"renpy": c(r'''
default trust = 0

label start:
    jump talk

label talk:
    menu:
        "The informant watches you. Trust is [trust]."
        "Share a secret":
            $ trust += 2
            jump talk
        "Threaten her":
            $ trust -= 1
            jump talk
        "Ask for the name" if trust >= 3:
            "\"Mara Voss,\" she whispers."
            return
'''),
"yarn": c(r'''
title: Talk
---
<<declare $trust = 0>>
The informant watches you. Trust is {$trust}.
-> Share a secret
    <<set $trust to $trust + 2>>
    <<jump Talk>>
-> Threaten her
    <<set $trust to $trust - 1>>
    <<jump Talk>>
-> Ask for the name <<if $trust >= 3>>
    "Mara Voss," she whispers.
===
'''),
},
"notes": {
"choicescript": "For 0-100 percentage stats ChoiceScript also has fairmath: *set trust %+20 moves the stat a fair share toward 100.",
"renpy": "Square brackets in Ren'Py text print a variable: [trust].",
},
})

# 8 -------------------------------------------------------------------------
R.append({
"id": "delayed-callback",
"name": "A choice that is remembered later (callback)",
"what": "A choice quietly sets a variable, the reader is told it will be remembered, and a much later scene changes because of it. Use it to make choices feel weighty without branching the plot.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $sparedThief to false)

:: Alley
A thief is pinned under a cart.
(link-reveal-goto: "Free him", "Freed")[(set: $sparedThief to true)]
[[Walk away->Years]]

:: Freed
He runs off without a word. //He will remember that.//
[[Go on->Years]]

:: Years
Years later, a stranger blocks your path.
(if: $sparedThief)["You freed me once," he says, and steps aside.](else:)[He draws a knife.]
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $sparedThief to false>>

:: Alley
A thief is pinned under a cart.
[[Free him|Freed][$sparedThief to true]]
[[Walk away|Years]]

:: Freed
He runs off without a word. //He will remember that.//
[[Go on|Years]]

:: Years
Years later, a stranger blocks your path.
<<if $sparedThief>>"You freed me once," he says, and steps aside.<<else>>He draws a knife.<</if>>
'''),
"ink": c(r'''
VAR spared_thief = false

A thief is pinned under a cart.
* [Free him]
    ~ spared_thief = true
    He runs off without a word. (He will remember that.)
* [Walk away]
- -> years_later

=== years_later ===
Years later, a stranger blocks your path.
{spared_thief:
    "You freed me once," he says, and steps aside.
- else:
    He draws a knife.
}
-> END
'''),
"choicescript": c(r'''
*create spared_thief false
A thief is pinned under a cart.
*choice
  #Free him.
    *set spared_thief true
    He runs off without a word. [i]He will remember that.[/i]
    *goto years_later
  #Walk away.
    *goto years_later
*label years_later
*page_break
Years later, a stranger blocks your path.
@{spared_thief "You freed me once," he says, and steps aside.|He draws a knife.}
*finish
'''),
"renpy": c(r'''
default spared_thief = False

label start:
    "A thief is pinned under a cart."
    menu:
        "Free him":
            $ spared_thief = True
            "He runs off without a word. {i}He will remember that.{/i}"
        "Walk away":
            pass
    jump years_later

label years_later:
    "Years later, a stranger blocks your path."
    if spared_thief:
        "\"You freed me once,\" he says, and steps aside."
    else:
        "He draws a knife."
    return
'''),
"yarn": c(r'''
title: Alley
---
<<declare $spared_thief = false>>
A thief is pinned under a cart.
-> Free him
    <<set $spared_thief to true>>
    He runs off without a word. (He will remember that.)
-> Walk away
<<jump YearsLater>>
===
title: YearsLater
---
Years later, a stranger blocks your path.
<<if $spared_thief>>
    "You freed me once," he says, and steps aside.
<<else>>
    He draws a knife.
<<endif>>
===
'''),
},
})

# 9 -------------------------------------------------------------------------
R.append({
"id": "revisit-variation",
"name": "Text that changes on each visit",
"what": "The same scene reads differently the first, second and later times the reader arrives, using a visit count. Use it for cycles, loops and places the reader returns to, so repetition carries meaning.",
"code": {
"harlowe": c(r'''
:: Fountain
(if: visits is 1)[The fountain sings.](else-if: visits is 2)[The fountain is quieter now.](else:)[The fountain has run dry.]
[[Wait->Fountain]]
[[Leave->Away]]

:: Away
You walk on.
'''),
"sugarcube": c(r'''
:: Fountain
<<switch visited()>>
<<case 1>>The fountain sings.
<<case 2>>The fountain is quieter now.
<<default>>The fountain has run dry.
<</switch>>
[[Wait|Fountain]]
[[Leave|Away]]

:: Away
You walk on.
'''),
"ink": c(r'''
-> fountain

=== fountain ===
{The fountain sings.|The fountain is quieter now.|The fountain has run dry.}
+ [Wait] -> fountain
+ [Leave] -> away

=== away ===
You walk on.
-> END
'''),
"choicescript": c(r'''
*create fountain_visits 0
*label fountain
*if fountain_visits < 3
  *set fountain_visits +1
@{fountain_visits The fountain sings.|The fountain is quieter now.|The fountain has run dry.}
*choice
  #Wait.
    *goto fountain
  #Leave.
    You walk on.
    *finish
'''),
"renpy": c(r'''
default fountain_visits = 0

label start:
    jump fountain

label fountain:
    $ fountain_visits += 1
    if fountain_visits == 1:
        "The fountain sings."
    elif fountain_visits == 2:
        "The fountain is quieter now."
    else:
        "The fountain has run dry."
    menu:
        "Wait":
            jump fountain
        "Leave":
            "You walk on."
            return
'''),
"yarn": c(r'''
title: Fountain
---
<<if visited_count("Fountain") == 0>>
    The fountain sings.
<<elseif visited_count("Fountain") == 1>>
    The fountain is quieter now.
<<else>>
    The fountain has run dry.
<<endif>>
-> Wait
    <<jump Fountain>>
-> Leave
    You walk on.
===
'''),
},
"notes": {
"ink": "{a|b|c} is a stopping sequence: it shows the next item on each visit and stays on the last. {&a|b} cycles and {~a|b} shuffles.",
"harlowe": "visits counts the current visit too, so it is 1 on the first visit.",
"yarn": "visited_count() counts finished visits, so it is 0 on the first visit.",
"choicescript": "@{n a|b|c} prints the nth text, so the counter stops at 3.",
},
})

# 10 ------------------------------------------------------------------------
R.append({
"id": "loop-with-memory",
"name": "A loop that resets but keeps some memory",
"what": "The story returns to the same starting point and resets most variables, but a few (what the hero has learned) survive each loop. Use it for time loops, roguelite deaths and send-you-back gauntlets.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $loop to 1, $knowsCode to false)

:: Dawn
(set: $coins to 0)
Day $loop. The bells ring at dawn, as always.
(link-reveal-goto: "Read the old ledger", "Midnight")[(set: $knowsCode to true)The vault code is 4-1-7. You will not forget it.]
(if: $knowsCode)[ [[Open the vault: 4-1-7->Escape]] ]

:: Midnight
At midnight the world folds back to dawn.
(set: $loop to it + 1)
[[Wake->Dawn]]

:: Escape
The vault opens. The loop is broken.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $loop to 1, $knowsCode to false>>

:: Dawn
<<set $coins to 0>>
Day $loop. The bells ring at dawn, as always.
[[Read the old ledger|Midnight][$knowsCode to true]]
<<if $knowsCode>>[[Open the vault: 4-1-7|Escape]]<</if>>

:: Midnight
<<if $knowsCode>>The vault code is 4-1-7. You will not forget it.<</if>>
At midnight the world folds back to dawn.
<<set $loop += 1>>
[[Wake|Dawn]]

:: Escape
The vault opens. The loop is broken.
'''),
"ink": c(r'''
VAR loop = 1
VAR knows_code = false
VAR coins = 0
-> dawn

=== dawn ===
~ coins = 0
Day {loop}. The bells ring at dawn, as always.
+ [Read the old ledger]
    ~ knows_code = true
    The vault code is 4-1-7. You will not forget it.
    -> midnight
+ {knows_code} [Open the vault: 4-1-7] -> escape

=== midnight ===
At midnight the world folds back to dawn.
~ loop++
-> dawn

=== escape ===
The vault opens. The loop is broken.
-> END
'''),
"choicescript": c(r'''
*create loop 1
*create knows_code false
*create coins 0
*label dawn
*set coins 0
Day ${loop}. The bells ring at dawn, as always.
*choice
  #Read the old ledger.
    *set knows_code true
    The vault code is 4-1-7. You will not forget it.
    *goto midnight
  *if (knows_code) #Open the vault: 4-1-7.
    The vault opens. The loop is broken.
    *finish
*label midnight
At midnight the world folds back to dawn.
*set loop +1
*page_break Wake
*goto dawn
'''),
"renpy": c(r'''
default loop = 1
default knows_code = False
default coins = 0

label start:
    jump dawn

label dawn:
    $ coins = 0
    menu:
        "Day [loop]. The bells ring at dawn, as always."
        "Read the old ledger":
            $ knows_code = True
            "The vault code is 4-1-7. You will not forget it."
            jump midnight
        "Open the vault: 4-1-7" if knows_code:
            "The vault opens. The loop is broken."
            return

label midnight:
    "At midnight the world folds back to dawn."
    $ loop += 1
    jump dawn
'''),
"yarn": c(r'''
title: Dawn
---
<<declare $loop = 1>>
<<declare $knows_code = false>>
<<declare $coins = 0>>
<<set $coins to 0>>
Day {$loop}. The bells ring at dawn, as always.
-> Read the old ledger
    <<set $knows_code to true>>
    The vault code is 4-1-7. You will not forget it.
    <<jump Midnight>>
-> Open the vault: 4-1-7 <<if $knows_code>>
    The vault opens. The loop is broken.
===
title: Midnight
---
At midnight the world folds back to dawn.
<<set $loop to $loop + 1>>
<<jump Dawn>>
===
'''),
},
"notes": {
"harlowe": "Variables you reset at the top of the loop passage (here $coins) are forgotten; the ones you never reset are the memory.",
},
})

# 11 ------------------------------------------------------------------------
R.append({
"id": "random-scene",
"name": "Random pick from several scenes",
"what": "The story jumps to one of several scenes chosen at random. Use it for weather, encounters, shuffled fragments and decks of events.",
"code": {
"harlowe": c(r'''
:: Road
The road bends into the hills.
(link-goto: "Walk on", (either: "Rain", "Fog", "Wind"))

:: Rain
Rain hammers the path.

:: Fog
Fog swallows the road.

:: Wind
The wind carries a voice.
'''),
"sugarcube": c(r'''
:: Road
The road bends into the hills.
<<link "Walk on">><<goto `either("Rain", "Fog", "Wind")`>><</link>>

:: Rain
Rain hammers the path.

:: Fog
Fog swallows the road.

:: Wind
The wind carries a voice.
'''),
"ink": c(r'''
The road bends into the hills.
+ [Walk on]
    {~ -> rain|-> fog|-> wind}

=== rain ===
Rain hammers the path.
-> END

=== fog ===
Fog swallows the road.
-> END

=== wind ===
The wind carries a voice.
-> END
'''),
"choicescript": c(r'''
*create roll 0
The road bends into the hills.
*page_break Walk on
*rand roll 1 3
*if roll = 1
  Rain hammers the path.
  *finish
*if roll = 2
  Fog swallows the road.
  *finish
The wind carries a voice.
*finish
'''),
"renpy": c(r'''
label start:
    "The road bends into the hills."
    $ pick = renpy.random.choice(["rain", "fog", "wind"])
    jump expression pick

label rain:
    "Rain hammers the path."
    return

label fog:
    "Fog swallows the road."
    return

label wind:
    "The wind carries a voice."
    return
'''),
"yarn": c(r'''
title: Road
---
The road bends into the hills.
<<declare $roll = 0>>
<<set $roll to dice(3)>>
<<if $roll == 1>>
    Rain hammers the path.
<<elseif $roll == 2>>
    Fog swallows the road.
<<else>>
    The wind carries a voice.
<<endif>>
===
'''),
},
"notes": {
"ink": "{~a|b|c} is a shuffle: each time it picks one item at random, and an item can be a divert.",
"renpy": "jump expression jumps to the label whose name a Python expression returns.",
"yarn": "In Yarn Spinner 3 you can also make several nodes with the same title and when: always; the default saliency strategy then picks among them at random, avoiding repeats.",
},
})

# 12 ------------------------------------------------------------------------
R.append({
"id": "storylet-pool",
"name": "Storylet pool (show every open scene, let the reader pick)",
"what": "Scenes are written as separate cards, each with its own conditions, and a menu lists every card whose conditions are currently true. Use it for quality-based narrative, open days, wheels of events and fires in the desert.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $gold to 3, $fame to 0)

:: Town
What will you do today?
(for: each _s, ...(open-storylets:))[(link-goto: _s's name)<br>]
[[Go home->Home]]

:: Market
(storylet: when $gold > 2)
You buy a map. (set: $gold to it - 3)
[[Back->Town]]

:: Arena
(storylet: when $fame >= 1)
The crowd cheers. You win 3 gold. (set: $gold to it + 3)
[[Back->Town]]

:: Rumours
(storylet: when visits is 0)
Someone mentions a buried bell. You feel bolder. (set: $fame to it + 1)
[[Back->Town]]

:: Home
You sleep well.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $gold to 3, $fame to 0>>

:: Story JavaScript [script]
setup.storylets = [
  { passage: "Market",  when: () => State.variables.gold > 2 },
  { passage: "Arena",   when: () => State.variables.fame >= 1 },
  { passage: "Rumours", when: () => visited("Rumours") === 0 }
];

:: Town
What will you do today?
<<for _s range setup.storylets>><<if _s.when()>><<link `_s.passage` `_s.passage`>><</link>>
<</if>><</for>>
[[Go home|Home]]

:: Market
You buy a map. <<set $gold -= 3>>
[[Back|Town]]

:: Arena
The crowd cheers. You win 3 gold. <<set $gold += 3>>
[[Back|Town]]

:: Rumours
Someone mentions a buried bell. You feel bolder. <<set $fame += 1>>
[[Back|Town]]

:: Home
You sleep well.
'''),
"ink": c(r'''
VAR gold = 3
VAR fame = 0
-> town

=== town ===
What will you do today?
<- market_card
<- arena_card
<- rumours_card
+ [Go home] -> home

=== market_card ===
+ {gold > 2} [Visit the market] -> market
-> DONE

=== arena_card ===
+ {fame >= 1} [Enter the arena] -> arena
-> DONE

=== rumours_card ===
* [Listen for rumours] -> rumours
-> DONE

=== market ===
You buy a map.
~ gold -= 3
-> town

=== arena ===
The crowd cheers. You win 3 gold.
~ gold += 3
-> town

=== rumours ===
Someone mentions a buried bell. You feel bolder.
~ fame += 1
-> town

=== home ===
You sleep well.
-> END
'''),
"choicescript": c(r'''
*create gold 3
*create fame 0
*create heard false
*label town
What will you do today?
*choice
  *if (gold > 2) #Visit the market.
    You buy a map.
    *set gold -3
    *goto town
  *if (fame >= 1) #Enter the arena.
    The crowd cheers. You win 3 gold.
    *set gold +3
    *goto town
  *if (not(heard)) #Listen for rumours.
    Someone mentions a buried bell. You feel bolder.
    *set heard true
    *set fame +1
    *goto town
  #Go home.
    You sleep well.
    *finish
'''),
"renpy": c(r'''
default gold = 3
default fame = 0
default heard = False

init python:
    # Each storylet: (menu text, label, condition)
    storylets = [
        ("Visit the market", "market", lambda: gold > 2),
        ("Enter the arena", "arena", lambda: fame >= 1),
        ("Listen for rumours", "rumours", lambda: not heard),
    ]

label start:
    jump town

label town:
    $ narrator("What will you do today?", interact=False)
    $ open_cards = [(text, target) for (text, target, ok) in storylets if ok()]
    $ target = renpy.display_menu(open_cards + [("Go home", "home")])
    jump expression target

label market:
    $ gold -= 3
    "You buy a map."
    jump town

label arena:
    $ gold += 3
    "The crowd cheers. You win 3 gold."
    jump town

label rumours:
    $ heard = True
    $ fame += 1
    "Someone mentions a buried bell. You feel bolder."
    jump town

label home:
    "You sleep well."
    return
'''),
"yarn": c(r'''
title: Town
---
<<declare $gold = 3>>
<<declare $fame = 0>>
What will you do today?
-> Visit the market <<if $gold > 2>>
    You buy a map.
    <<set $gold to $gold - 3>>
    <<jump Town>>
-> Enter the arena <<if $fame >= 1>>
    The crowd cheers. You win 3 gold.
    <<set $gold to $gold + 3>>
    <<jump Town>>
-> Listen for rumours <<once>>
    Someone mentions a buried bell. You feel bolder.
    <<set $fame to $fame + 1>>
    <<jump Town>>
-> Go home
    You sleep well.
===
'''),
},
"notes": {
"harlowe": "(storylet:) and (open-storylets:) are built into Harlowe 3.2 and later. The (storylet:) line must come first in its passage; inside it, visits means visits to that storylet.",
"sugarcube": "SugarCube has no storylet macros, so a small list in Story JavaScript holds each card's condition and the Town passage shows the open ones.",
"ink": "Each <- line pulls in a thread, so every card's options are gathered into one menu; a card that fails its condition adds nothing.",
"choicescript": "ChoiceScript cannot list scenes automatically; each card is an option guarded by its own *if.",
"renpy": "renpy.display_menu() builds the menu from a Python list, so new cards are one line each.",
"yarn": "Conditional options show the open cards. To let the game pick a card for the reader instead, use node groups (see the salience recipe).",
},
})

# 13 ------------------------------------------------------------------------
R.append({
"id": "salience-pick",
"name": "Salience pick (the system chooses the best-matching line or scene)",
"what": "Several versions of a line or scene are written with conditions, and the system plays the most specific one that is true, with a plain fallback. Use it for barks, greetings, reactive narration and storylets the game deals for the reader.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $fame to 6, $thief to false)

:: Gate
(if: $fame >= 5)[The guard bows. "Welcome, hero of the north."](else-if: $thief)["Back again, thief?" the guard sneers.](else:)["Halt!" says the guard.]
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $fame to 6, $thief to false>>

:: Gate
<<if $fame gte 5>>The guard bows. "Welcome, hero of the north."
<<elseif $thief>>"Back again, thief?" the guard sneers.
<<else>>"Halt!" says the guard.
<</if>>
'''),
"ink": c(r'''
VAR fame = 6
VAR thief = false

{
- fame >= 5:
    The guard bows. "Welcome, hero of the north."
- thief:
    "Back again, thief?" the guard sneers.
- else:
    "Halt!" says the guard.
}
-> END
'''),
"choicescript": c(r'''
*create fame 6
*create thief false
*if fame >= 5
  The guard bows. "Welcome, hero of the north."
  *finish
*if thief
  "Back again, thief?" the guard sneers.
  *finish
"Halt!" says the guard.
*finish
'''),
"renpy": c(r'''
default fame = 6
default thief = False

label start:
    if fame >= 5:
        "The guard bows. \"Welcome, hero of the north.\""
    elif thief:
        "\"Back again, thief?\" the guard sneers."
    else:
        "\"Halt!\" says the guard."
    return
'''),
"yarn": c(r'''
title: Start
---
<<declare $fame = 6>>
<<declare $thief = false>>
=> Guard: Halt!
=> Guard: Back again, thief? <<if $thief>>
=> Guard: Welcome, hero of the north. <<if $fame >= 5>>
<<jump GuardScene>>
===
title: GuardScene
when: $fame >= 5
---
The guard steps aside and salutes.
===
title: GuardScene
when: $thief
---
The guard reaches for his club.
===
title: GuardScene
when: always
---
The guard waves you through without a glance.
===
'''),
},
"notes": {
"harlowe": "An ordered (if:)/(else-if:) chain is the simple version. For scene-level salience, give storylets an (urgency:) and go to (open-storylets:)'s 1st's name.",
"sugarcube": "Put the most specific condition first; the first true branch wins.",
"ink": "In a multi-line conditional, the first true branch plays, so order the branches from most to least specific.",
"choicescript": "The first true *if that ends in *finish (or *goto) wins, so order them from most to least specific. ChoiceScript does not let a branch fall through into *else, which is why each branch ends with *finish.",
"yarn": "Line groups (=>) and node groups (same title with when: headers) need Yarn Spinner 3. The default strategy plays the content with the most specific passing conditions and avoids repeats. In version 2, use <<if>>/<<elseif>>.",
},
})

# 14 ------------------------------------------------------------------------
R.append({
"id": "counted-clock",
"name": "A counted clock (actions cost time)",
"what": "A counter goes down with every action, and when it runs out the story moves on by force. Use it for deadlines, days, limited searches and time-boxed investigations.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $hours to 3)

:: Night
(if: $hours <= 0)[(go-to: "Dawn")]
$hours hours until dawn.
(link-reveal-goto: "Search the attic", "Night")[(set: $hours to it - 1)]
(link-reveal-goto: "Search the cellar", "Night")[(set: $hours to it - 1)]

:: Dawn
The sun rises. Time is up.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $hours to 3>>

:: Night
<<if $hours lte 0>><<goto "Dawn">><</if>>
$hours hours until dawn.
[[Search the attic|Night][$hours -= 1]]
[[Search the cellar|Night][$hours -= 1]]

:: Dawn
The sun rises. Time is up.
'''),
"ink": c(r'''
VAR hours = 3
-> night

=== night ===
{hours <= 0: -> dawn}
{hours} hours until dawn.
+ [Search the attic]
    Dust and old letters.
+ [Search the cellar]
    Wine and rats.
- ~ hours -= 1
-> night

=== dawn ===
The sun rises. Time is up.
-> END
'''),
"choicescript": c(r'''
*create hours 3
*label night
*if hours <= 0
  The sun rises. Time is up.
  *finish
${hours} hours until dawn.
*choice
  #Search the attic.
    Dust and old letters.
    *set hours -1
    *goto night
  #Search the cellar.
    Wine and rats.
    *set hours -1
    *goto night
'''),
"renpy": c(r'''
default hours = 3

label start:
    jump night

label night:
    if hours <= 0:
        "The sun rises. Time is up."
        return
    menu:
        "[hours] hours until dawn."
        "Search the attic":
            "Dust and old letters."
        "Search the cellar":
            "Wine and rats."
    $ hours -= 1
    jump night
'''),
"yarn": c(r'''
title: Night
---
<<declare $hours = 3>>
<<if $hours <= 0>>
    The sun rises. Time is up.
    <<stop>>
<<endif>>
{$hours} hours until dawn.
-> Search the attic
    Dust and old letters.
-> Search the cellar
    Wine and rats.
<<set $hours to $hours - 1>>
<<jump Night>>
===
'''),
},
"notes": {
"ink": "ink also counts turns for you: TURNS() is the number of choices made so far, and TURNS_SINCE(-> knot) counts since a knot was last seen.",
},
})

# 15 ------------------------------------------------------------------------
R.append({
"id": "timed-choice",
"name": "A real-time timed choice",
"what": "A choice is shown with a timer, and if the reader waits too long the story takes a 'say nothing' branch by itself. Use it sparingly for pressure, interruptions and walk-and-talk conversations.",
"code": {
"harlowe": c(r'''
:: Question
"Do you love me?"
[[Yes->Yes]]
[[No->No]]
(after: 5s)[(go-to: "Silence")]

:: Yes
She smiles.

:: No
She turns away.

:: Silence
You say nothing. The silence answers for you.
'''),
"sugarcube": c(r'''
:: Question
"Do you love me?"
[[Yes|Yes]]
[[No|No]]
<<timed 5s>><<goto "Silence">><</timed>>

:: Yes
She smiles.

:: No
She turns away.

:: Silence
You say nothing. The silence answers for you.
'''),
"ink": c(r'''
// ink has no clock. Tag the choice point; the game that runs ink
// starts a timer and picks the option tagged "timeout" when it ends.
"Do you love me?" # timer: 5
* ["Yes."] She smiles.
* ["No."] She turns away.
* [Say nothing # timeout] The silence answers for you.
- -> END
'''),
"choicescript": c(r'''
*comment ChoiceScript has no real-time timers. Offer silence as a normal option.
"Do you love me?"
*choice
  #"Yes."
    She smiles.
    *finish
  #"No."
    She turns away.
    *finish
  #Say nothing.
    The silence answers for you.
    *finish
'''),
"renpy": c(r'''
screen countdown(seconds, target):
    timer seconds action Jump(target)

label start:
    show screen countdown(5.0, "silence")
    menu:
        "\"Do you love me?\""
        "Yes":
            hide screen countdown
            "She smiles."
        "No":
            hide screen countdown
            "She turns away."
    return

label silence:
    hide screen countdown
    "You say nothing. The silence answers for you."
    return
'''),
"yarn": c(r'''
title: Question
---
// Yarn has no built-in timer: the game starts one when it sees
// the #timed line tag and picks the option tagged #timeout.
Kai: Do you love me? #timed:5
-> Yes.
    Kai smiles.
-> No.
    Kai turns away.
-> Say nothing #timeout
    The silence answers for you.
===
'''),
},
"notes": {
"ink": "The timer itself must be written in the game that runs ink (Unity, Godot, inkjs on the web); ink only marks where it goes.",
"choicescript": "No timer is possible in ChoiceScript; the nearest is a counted clock or an explicit 'say nothing' option.",
"yarn": "Your Unity, Godot or Unreal code reads the hashtags, runs the timer and selects the #timeout option when it ends.",
"harlowe": "(after:) needs Harlowe 3.3 or later.",
},
"status_override": {"ink": "workaround", "choicescript": "workaround", "yarn": "workaround"},
})

# 16 ------------------------------------------------------------------------
R.append({
"id": "parallel-tracks",
"name": "Parallel tracks (switch between two characters)",
"what": "Two characters each have their own storyline and progress counter, and the reader chooses whose scene to read next until both meet. Use it for braided plots, counterpoint and multi-protagonist stories.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $ana to 0, $ben to 0)

:: Switch
(if: $ana is 2 and $ben is 2)[(go-to: "Meeting")]
Whose story next?
(if: $ana < 2)[ [[Follow Ana->Ana]] ]
(if: $ben < 2)[ [[Follow Ben->Ben]] ]

:: Ana
(set: $ana to it + 1)
(if: $ana is 1)[Ana boards the night train.](else:)[Ana reaches the border.]
[[Back->Switch]]

:: Ben
(set: $ben to it + 1)
(if: $ben is 1)[Ben burns the letters.](else:)[Ben steals a car.]
[[Back->Switch]]

:: Meeting
Ana and Ben meet at the station.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $ana to 0, $ben to 0>>

:: Switch
<<if $ana is 2 and $ben is 2>><<goto "Meeting">><</if>>
Whose story next?
<<if $ana lt 2>>[[Follow Ana|Ana]]<</if>>
<<if $ben lt 2>>[[Follow Ben|Ben]]<</if>>

:: Ana
<<set $ana += 1>>
<<if $ana is 1>>Ana boards the night train.<<else>>Ana reaches the border.<</if>>
[[Back|Switch]]

:: Ben
<<set $ben += 1>>
<<if $ben is 1>>Ben burns the letters.<<else>>Ben steals a car.<</if>>
[[Back|Switch]]

:: Meeting
Ana and Ben meet at the station.
'''),
"ink": c(r'''
VAR ana_step = 0
VAR ben_step = 0
-> switch

=== switch ===
{ana_step == 2 and ben_step == 2: -> meeting}
Whose story next?
+ {ana_step < 2} [Follow Ana] -> ana
+ {ben_step < 2} [Follow Ben] -> ben

=== ana ===
~ ana_step++
{ana_step:
- 1: Ana boards the night train.
- 2: Ana reaches the border.
}
-> switch

=== ben ===
~ ben_step++
{ben_step:
- 1: Ben burns the letters.
- 2: Ben steals a car.
}
-> switch

=== meeting ===
Ana and Ben meet at the station.
-> END
'''),
"choicescript": c(r'''
*create ana 0
*create ben 0
*label switch
*if ((ana = 2) and (ben = 2))
  Ana and Ben meet at the station.
  *finish
Whose story next?
*choice
  *if (ana < 2) #Follow Ana.
    *set ana +1
    *if ana = 1
      Ana boards the night train.
      *goto switch
    Ana reaches the border.
    *goto switch
  *if (ben < 2) #Follow Ben.
    *set ben +1
    *if ben = 1
      Ben burns the letters.
      *goto switch
    Ben steals a car.
    *goto switch
'''),
"renpy": c(r'''
default ana_step = 0
default ben_step = 0

label start:
    jump switch

label switch:
    menu:
        "Whose story next?"
        "Follow Ana" if ana_step < 2:
            jump ana
        "Follow Ben" if ben_step < 2:
            jump ben
    "Ana and Ben meet at the station."
    return

label ana:
    $ ana_step += 1
    if ana_step == 1:
        "Ana boards the night train."
    else:
        "Ana reaches the border."
    jump switch

label ben:
    $ ben_step += 1
    if ben_step == 1:
        "Ben burns the letters."
    else:
        "Ben steals a car."
    jump switch
'''),
"yarn": c(r'''
title: Switch
---
<<declare $ana = 0>>
<<declare $ben = 0>>
<<if $ana == 2 and $ben == 2>>
    Ana and Ben meet at the station.
    <<stop>>
<<endif>>
Whose story next?
-> Follow Ana <<if $ana < 2>>
    <<set $ana to $ana + 1>>
    <<if $ana == 1>>
        Ana boards the night train.
    <<else>>
        Ana reaches the border.
    <<endif>>
-> Follow Ben <<if $ben < 2>>
    <<set $ben to $ben + 1>>
    <<if $ben == 1>>
        Ben burns the letters.
    <<else>>
        Ben steals a car.
    <<endif>>
<<jump Switch>>
===
'''),
},
"notes": {
"renpy": "When neither option's condition is true the menu is skipped, so the meeting plays by itself.",
"ink": "Each track keeps its own step counter; the check at the top of the switch sends the reader to the meeting once both are done.",
},
})

# 17 ------------------------------------------------------------------------
R.append({
"id": "hot-seat-turns",
"name": "Two players on one device (hot seat)",
"what": "None of these tools is multiplayer, so two people share one screen: a whose-turn variable says who plays, each player answers the other's last move, and the device is passed between turns. Use it to prototype two-player and pass-the-pad stories.",
"code": {
"harlowe": c(r'''
:: Startup [startup]
(set: $turn to 1, $round to 1, $last to "")

:: Turn
''Player $turn'', your move. The other player looks away.
(if: $last is not "")[Your rival just chose to $last.]
(link-reveal-goto: "Trust them", "Pass")[(set: $last to "trust")]
(link-reveal-goto: "Betray them", "Pass")[(set: $last to "betray")]

:: Pass
(set: $turn to 3 - $turn, $round to it + 1)
(if: $round > 4)[(go-to: "Finale")]
Pass the device to Player $turn.
[[Ready->Turn]]

:: Finale
The last move was to $last. The game is over.
'''),
"sugarcube": c(r'''
:: StoryInit
<<set $turn to 1, $round to 1, $last to "">>

:: Turn
''Player $turn'', your move. The other player looks away.
<<if $last neq "">>Your rival just chose to $last.<</if>>
[[Trust them|Pass][$last to "trust"]]
[[Betray them|Pass][$last to "betray"]]

:: Pass
<<set $turn to 3 - $turn, $round += 1>>
<<if $round gt 4>><<goto "Finale">><</if>>
Pass the device to Player $turn.
[[Ready|Turn]]

:: Finale
The last move was to $last. The game is over.
'''),
"ink": c(r'''
VAR turn = 1
VAR round = 1
VAR last = ""
-> take_turn

=== take_turn ===
{round > 4: -> finale}
PLAYER {turn}, your move. The other player looks away.
{last != "": Your rival just chose to {last}.}
+ [Trust them]
    ~ last = "trust"
+ [Betray them]
    ~ last = "betray"
- ~ turn = 3 - turn
~ round++
Pass the device to Player {turn}.
+ [Ready] -> take_turn

=== finale ===
The last move was to {last}. The game is over.
-> END
'''),
"choicescript": c(r'''
*create turn 1
*create round 1
*create last ""
*label take_turn
*if round > 4
  The last move was to ${last}. The game is over.
  *finish
[b]Player ${turn}[/b], your move. The other player looks away.
*if last != ""
  Your rival just chose to ${last}.
*choice
  #Trust them.
    *set last "trust"
    *goto pass
  #Betray them.
    *set last "betray"
    *goto pass
*label pass
*set turn (3 - turn)
*set round +1
Pass the device to Player ${turn}.
*page_break Ready
*goto take_turn
'''),
"renpy": c(r'''
default turn = 1
default round_no = 1
default last = ""

label start:
    jump take_turn

label take_turn:
    if round_no > 4:
        "The last move was to [last]. The game is over."
        return
    if last:
        "Your rival just chose to [last]."
    menu:
        "{b}Player [turn]{/b}, your move. The other player looks away."
        "Trust them":
            $ last = "trust"
        "Betray them":
            $ last = "betray"
    $ turn = 3 - turn
    $ round_no += 1
    "Pass the device to Player [turn]."
    jump take_turn
'''),
"yarn": c(r'''
title: Turn
---
<<declare $turn = 1>>
<<declare $round = 1>>
<<declare $last = "">>
<<if $round > 4>>
    The last move was to {$last}. The game is over.
    <<stop>>
<<endif>>
Player {$turn}, your move. The other player looks away.
<<if $last != "">>
    Your rival just chose to {$last}.
<<endif>>
-> Trust them
    <<set $last to "trust">>
-> Betray them
    <<set $last to "betray">>
<<set $turn to 3 - $turn>>
<<set $round to $round + 1>>
Pass the device to Player {$turn}.
<<jump Turn>>
===
'''),
},
"notes": {
"harlowe": "For true online play you need a server; hot seat is the honest free option in every tool here.",
"ink": "Use a variable, not the knot's visit count, for the round: ink does not count a knot again when it diverts to itself. A game engine running ink can keep one story per player and swap them, but ink itself has no idea of players.",
"renpy": "round is avoided as a variable name because it is a Python built-in.",
},
})

# 18 ------------------------------------------------------------------------
R.append({
"id": "cross-playthrough-memory",
"name": "Memory across playthroughs",
"what": "A value is stored outside the current save, so that after the reader restarts, the story can remember an ending they already reached. Use it for true routes locked behind other endings, route chains and characters who remember earlier runs.",
"code": {
"harlowe": c(r'''
:: Start
(if: (saved-games:) contains "bad-end")[You have died here before. This time, you hesitate.]
[[Open the red door->Red]]
[[Open the blue door->Blue]]

:: Red
(set: _saved to (save-game: "bad-end"))
The floor gives way. THE END.

:: Blue
Sunlight. THE END.
'''),
"sugarcube": c(r'''
:: Start
<<if recall("sawBadEnd", false)>>You have died here before. This time, you hesitate.<</if>>
[[Open the red door|Red]]
[[Open the blue door|Blue]]

:: Red
<<run memorize("sawBadEnd", true)>>
The floor gives way. THE END.

:: Blue
Sunlight. THE END.
'''),
"ink": c(r'''
// The game that runs ink saves this variable in its own file
// and sets it again before the next playthrough starts.
VAR saw_bad_end = false

{saw_bad_end: You have died here before. This time, you hesitate.}
* [Open the red door]
    ~ saw_bad_end = true
    The floor gives way. # remember: saw_bad_end
    -> END
* [Open the blue door]
    Sunlight.
    -> END
'''),
"choicescript": c(r'''
*achievement bad_end visible 10 The Red Door
  Open the red door.
  You opened the red door.
*check_achievements
*if choice_achieved_bad_end
  You have died here before. This time, you hesitate.
*choice
  #Open the red door.
    *achieve bad_end
    The floor gives way.
    *finish
  #Open the blue door.
    Sunlight.
    *finish
'''),
"renpy": c(r'''
default persistent.saw_bad_end = False

label start:
    if persistent.saw_bad_end:
        "You have died here before. This time, you hesitate."
    menu:
        "Open the red door":
            $ persistent.saw_bad_end = True
            "The floor gives way."
            return
        "Open the blue door":
            "Sunlight."
            return
'''),
"yarn": c(r'''
title: Start
---
// The game keeps $saw_bad_end in its own save between playthroughs.
<<declare $saw_bad_end = false>>
<<if $saw_bad_end>>
    You have died here before. This time, you hesitate.
<<endif>>
-> Open the red door
    <<set $saw_bad_end to true>>
    The floor gives way.
-> Open the blue door
    Sunlight.
===
'''),
},
"notes": {
"harlowe": "Harlowe has no separate memory store, so this saves the whole game into a slot named after the ending and checks whether that slot exists. The slot lives in the reader's browser storage.",
"sugarcube": "memorize() and recall() keep values in browser storage across restarts (SugarCube 2.29 and later).",
"ink": "ink keeps no data between runs; the host (Unity, Godot, inkjs) must store it and set the variable before the story starts.",
"choicescript": "Achievements are the one thing ChoiceScript keeps across playthroughs; *check_achievements fills choice_achieved_<name>.",
"renpy": "Fields of persistent are saved apart from save games and survive restarts.",
"yarn": "Yarn variables live in the game's variable storage; keep this one in storage your game does not clear on a new game.",
},
"status_override": {"harlowe": "workaround", "ink": "workaround", "yarn": "workaround"},
})

# 19 ------------------------------------------------------------------------
R.append({
"id": "detour-and-return",
"name": "A detour that returns (reusable scene)",
"what": "A shared scene is written once and played from several places, and when it ends the story returns to where it was called. Use it for flashbacks, a companion you can always talk to, nested hubs and recurring set pieces.",
"code": {
"harlowe": c(r'''
:: Station
The train is late. You touch the locket.
(display: "Memory")
The train arrives.
[[Board->Train]]

:: Train
Somewhere past midnight you touch the locket again.
(display: "Memory")
You fall asleep.

:: Memory
//A summer porch, a laugh you have not heard in years.//
'''),
"sugarcube": c(r'''
:: Station
The train is late. You touch the locket.
<<include "Memory">>
The train arrives.
[[Board|Train]]

:: Train
Somewhere past midnight you touch the locket again.
<<include "Memory">>
You fall asleep.

:: Memory
//A summer porch, a laugh you have not heard in years.//
'''),
"ink": c(r'''
The train is late. You touch the locket.
-> memory ->
The train arrives.
* [Board]
- Somewhere past midnight you touch the locket again.
-> memory ->
You fall asleep.
-> END

=== memory ===
A summer porch, a laugh you have not heard in years.
->->
'''),
"choicescript": c(r'''
The train is late. You touch the locket.
*gosub memory
The train arrives.
*page_break Board
Somewhere past midnight you touch the locket again.
*gosub memory
You fall asleep.
*finish

*label memory
[i]A summer porch, a laugh you have not heard in years.[/i]
*return
'''),
"renpy": c(r'''
label start:
    "The train is late. You touch the locket."
    call memory
    "The train arrives."
    "Somewhere past midnight you touch the locket again."
    call memory
    "You fall asleep."
    return

label memory:
    "{i}A summer porch, a laugh you have not heard in years.{/i}"
    return
'''),
"yarn": c(r'''
title: Station
---
The train is late. You touch the locket.
<<detour Memory>>
The train arrives.
Somewhere past midnight you touch the locket again.
<<detour Memory>>
You fall asleep.
===
title: Memory
---
A summer porch, a laugh you have not heard in years.
===
'''),
},
"notes": {
"harlowe": "(display:) shows another passage's text in place. To visit it as its own page, link to it and come back with (link-goto: \"Back\", (history:)'s last).",
"sugarcube": "<<include>> shows another passage in place; <<return>> sends the reader back to the passage they came from.",
"ink": "-> knot -> is a tunnel: it runs the knot and ->-> returns to the line after the call.",
"choicescript": "*gosub_scene does the same across scene files.",
"yarn": "<<detour>> and <<return>> need Yarn Spinner 3. In version 2, jump to the shared node and have it jump back.",
},
})
