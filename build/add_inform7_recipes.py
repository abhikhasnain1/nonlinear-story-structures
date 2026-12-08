"""Add Inform 7 versions of every recipe, and documentation links for every tool, to build/extra/recipes.json.

Run from the Field Guide folder:  python -I -X utf8 <this file>
Inform source must be indented with tabs; the strings below use real tab characters via \t.
"""
import json

P = "build/extra/recipes.json"
R = json.load(open(P, encoding="utf-8"))

DOCS = {
    "harlowe": [["Harlowe manual", "https://twine2.neocities.org/"], ["Twine reference", "https://twinery.org/reference/en/"]],
    "sugarcube": [["SugarCube documentation", "https://www.motoslave.net/sugarcube/2/docs/"], ["Twine reference", "https://twinery.org/reference/en/"]],
    "ink": [["Writing with ink", "https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md"]],
    "choicescript": [["ChoiceScript introduction", "https://www.choiceofgames.com/make-your-own-games/choicescript-intro/"], ["Advanced ChoiceScript", "https://www.choiceofgames.com/make-your-own-games/choicescript-advanced/"]],
    "renpy": [["Ren'Py documentation", "https://www.renpy.org/doc/html/"]],
    "yarn": [["Yarn Spinner documentation", "https://docs.yarnspinner.dev/"]],
    "inform7": [["Writing with Inform", "https://ganelson.github.io/inform-website/book/WI_1_1.html"], ["The Inform Recipe Book", "https://ganelson.github.io/inform-website/book/RB_1_1.html"]],
}

if not any(t["id"] == "inform7" for t in R["tools"]):
    R["tools"].append({
        "id": "inform7", "name": "Inform 7", "url": "https://ganelson.github.io/inform-website/", "free": True,
        "note": "A system for parser interactive fiction, written in English sentences: the reader types commands such as GO NORTH or ASK CLERK ABOUT FIRE, and you write rules about rooms, things and actions. In these recipes, a choice is a command the reader types."})
for t in R["tools"]:
    t["docs"] = [{"label": a, "url": b} for a, b in DOCS[t["id"]]]

T = "\t"
I7 = {}
N = {}

I7["linear-passages"] = f'''"Linear Passages"

The Bedroom is a room. "You wake before dawn. The house is silent. Stairs lead down."
The Kitchen is below the Bedroom. "The kettle is still warm. Someone was here. The back door leads north."
The Garden is north of the Kitchen. "The gate is open."

Every turn when the player is in the Garden:
{T}end the story saying "The end".
'''
N["linear-passages"] = "In a parser game the reader types commands. Here each scene is a room, and the reader moves on by typing a direction (DOWN, then NORTH)."

I7["branching-choice"] = f'''"A Choice That Branches"

The Roadside is a room. "A stranger offers you a ride. (Type ACCEPT or REFUSE.)"

Accepting is an action applying to nothing. Understand "accept" as accepting.
Refusing is an action applying to nothing. Understand "refuse" as refusing.

Carry out accepting:
{T}say "You ride into the city.";
{T}end the story saying "The end".

Carry out refusing:
{T}say "You walk into the storm.";
{T}end the story saying "The end".
'''
N["branching-choice"] = "Each option is a new action: a word the reader types. Tell the reader the words, or they will not know them."

I7["branch-and-rejoin"] = f'''"Branches That Rejoin"

The Riverbank is a room. "The bridge is out. (Type SWIM or FERRY.)"
The Village is a room. "Every path ends up in the village."

Arrived wet is a truth state that varies.

Swimming across is an action applying to nothing. Understand "swim" as swimming across.
Using the ferry is an action applying to nothing. Understand "ferry" as using the ferry.

Carry out swimming across:
{T}now arrived wet is true;
{T}say "The river is cold. You crawl up the far bank.";
{T}move the player to the Village.

Carry out using the ferry:
{T}say "The ferryman takes your last coin.";
{T}move the player to the Village.

Every turn when the player is in the Village:
{T}say "[if arrived wet is true]You drip on the inn's floor.[otherwise]You arrive dry, but poor.[end if]";
{T}end the story saying "The end".
'''
N["branch-and-rejoin"] = "Both actions move the reader to the same room (the bottleneck); a truth state remembers which way they came."

I7["hub-and-return"] = f'''"A Hub You Return To"

The Town Square is a room. "The town square. The well is north and the chapel is east[if the Well is visited and the Chapel is visited]. The road out of town lies south[end if]."
The Well is north of the Town Square. "A coin glints in the water. The square is south."
The Chapel is east of the Town Square. "The bell rope has been cut. The square is west."
The Road is south of the Town Square. "You leave town with two mysteries."

Instead of going south from the Town Square when the Well is unvisited or the Chapel is unvisited:
{T}say "Not yet. Something in this town still nags at you."

Every turn when the player is in the Road:
{T}end the story saying "The end".
'''
N["hub-and-return"] = "A hub is natural in a parser game: a room with exits that lead back to it. Inform remembers which rooms are visited, so the exit opens by itself."

I7["exhaustible-options"] = f'''"Options That Run Out"

The Office is a room. "A clerk sits behind the desk. You can ASK CLERK ABOUT the FIRE or the OWNER, or EXAMINE the CLOCK."
The clerk is a woman in the Office.
The clock is scenery in the Office. The description is "It is late."

Fire told is a truth state that varies.
Owner told is a truth state that varies.

Understand "fire" or "the fire" as "[fire]".
Understand "owner" or "the owner" as "[owner]".

Instead of asking the clerk about "[fire]":
{T}if fire told is true:
{T}{T}say "'I told you already.'";
{T}otherwise:
{T}{T}now fire told is true;
{T}{T}say "'It started in the cellar.'"

Instead of asking the clerk about "[owner]":
{T}if owner told is true:
{T}{T}say "'I told you already.'";
{T}otherwise:
{T}{T}now owner told is true;
{T}{T}say "'He has gone abroad.'"

Every turn when fire told is true and owner told is true:
{T}say "'That's all I know,' she says.";
{T}end the story saying "The end".
'''
N["exhaustible-options"] = "A parser game cannot hide a topic, so a once-only topic gives a short reply when asked again. The clock is sticky: it can always be examined. The fallback is an every-turn rule that ends the scene once both topics are used."

I7["flag-gate"] = f'''"Set a Flag, Check It Later"

The Hall is a room. "Stairs lead up. A heavy door leads down."
The Cellar is a room. "Darkness, and something breathing."
The brass key is in the Hall. "A brass key hangs by the stairs."
The heavy door is a door. It is below the Hall and above the Cellar. The heavy door is scenery. The heavy door is lockable and locked. The brass key unlocks the heavy door.

Every turn when the player is in the Cellar:
{T}end the story saying "The end".
'''
N["flag-gate"] = "Inform has keys and locked doors built in: the reader types TAKE KEY, UNLOCK DOOR WITH KEY, OPEN DOOR and DOWN. For a gate that is not a door, use a truth state, as in the branch-and-rejoin recipe."

I7["quality-threshold"] = f'''"A Number That Rises and Falls"

The Back Room is a room. "The informant watches you. (Type SHARE, THREATEN or NAME.)"

Trust is a number that varies. Trust is 0.

Sharing is an action applying to nothing. Understand "share" as sharing.
Threatening is an action applying to nothing. Understand "threaten" as threatening.
Naming is an action applying to nothing. Understand "name" as naming.

Carry out sharing:
{T}increase trust by 2;
{T}say "You share a secret. She nods slowly. Trust is now [trust]."

Carry out threatening:
{T}decrease trust by 1;
{T}say "Her eyes harden. Trust is now [trust]."

Check naming:
{T}if trust is less than 3, say "'Earn it first,' she says." instead.

Carry out naming:
{T}say "'Mara Voss,' she whispers.";
{T}end the story saying "The end".
'''
N["quality-threshold"] = "A check rule blocks the action until the number is high enough; the reader still sees the option, but it is refused with a reason."

I7["delayed-callback"] = f'''"A Choice Remembered Later"

The Market Street is a room. "A thief is pinned under a cart. (Type FREE or IGNORE.)"
The Mountain Pass is a room. "Years later, a stranger blocks your path."

Spared the thief is a truth state that varies.

Freeing is an action applying to nothing. Understand "free" as freeing.
Ignoring is an action applying to nothing. Understand "ignore" as ignoring.

Carry out freeing:
{T}now spared the thief is true;
{T}say "He runs off without a word. (He will remember that.)";
{T}move the player to the Mountain Pass.

Carry out ignoring:
{T}say "You walk away.";
{T}move the player to the Mountain Pass.

Every turn when the player is in the Mountain Pass:
{T}say "[if spared the thief is true]'You freed me once,' he says, and steps aside.[otherwise]He draws a knife.[end if]";
{T}end the story saying "The end".
'''
N["delayed-callback"] = None

I7["revisit-variation"] = f'''"Text That Changes on Each Visit"

The Fountain Court is a room. "[one of]The fountain sings.[or]The fountain is quieter now.[or]The fountain has run dry.[stopping] You can WAIT here, or go south."
The Lane is south of the Fountain Court. "You walk on."

Instead of waiting in the Fountain Court:
{T}try looking.

Every turn when the player is in the Lane:
{T}end the story saying "The end".
'''
N["revisit-variation"] = "[one of]...[or]...[stopping] shows the next text each time and stays on the last. [cycling] starts again from the first, and [at random] picks one."

I7["loop-with-memory"] = f'''"A Loop That Keeps Some Memory"

The Clock Tower is a room. "Day [loop]. The bells ring at dawn, as always. An old ledger lies open on the desk, beside the vault door."
The old ledger is scenery in the Clock Tower.
The vault door is scenery in the Clock Tower.

Loop is a number that varies. Loop is 1.
Coins is a number that varies.
Knows the code is a truth state that varies.

Instead of examining the old ledger:
{T}now knows the code is true;
{T}say "The vault code is 4-1-7. You will not forget it.[paragraph break]At midnight the world folds back to dawn.";
{T}[Most things reset at dawn; what the hero knows does not.]
{T}now coins is 0;
{T}increase loop by 1;
{T}try looking.

Instead of opening the vault door:
{T}if knows the code is false, say "It needs a code you do not know." instead;
{T}say "4-1-7. The vault opens. The loop is broken.";
{T}end the story saying "The end".
'''
N["loop-with-memory"] = "The loop resets the variables you choose (coins here) and keeps the ones that stand for knowledge."

I7["random-scene"] = f'''"Random Pick From Several Scenes"

The Hill Road is a room. "The road bends into the hills. (Type CONTINUE.)"

A weather-room is a kind of room.
The Rainy Path is a weather-room. "Rain hammers the path."
The Foggy Road is a weather-room. "Fog swallows the road."
The Windy Ridge is a weather-room. "The wind carries a voice."

Continuing is an action applying to nothing. Understand "continue" as continuing.

Carry out continuing:
{T}move the player to a random weather-room.

Every turn when the player is in a weather-room:
{T}end the story saying "The end".
'''
N["random-scene"] = "Grouping the scenes as a kind of room lets one line pick from all of them. For random text inside one scene, use [one of]...[or]...[at random]."

I7["storylet-pool"] = f'''"Storylet Pool"

The Town is a room. "What will you do today?[if gold is greater than 2] You could visit the MARKET.[end if][if fame is at least 1] You could fight in the ARENA.[end if][if rumours heard is false] You could listen for RUMOURS.[end if] Or go HOME."

Gold is a number that varies. Gold is 3.
Fame is a number that varies.
Rumours heard is a truth state that varies.

Visiting the market is an action applying to nothing. Understand "market" as visiting the market.
Fighting in the arena is an action applying to nothing. Understand "arena" as fighting in the arena.
Gathering rumours is an action applying to nothing. Understand "rumours" or "rumors" as gathering rumours.
Heading home is an action applying to nothing. Understand "home" as heading home.

Check visiting the market:
{T}if gold is less than 3, say "You cannot afford the market today." instead.
Carry out visiting the market:
{T}decrease gold by 3;
{T}say "You buy a map.";
{T}try looking.

Check fighting in the arena:
{T}if fame is less than 1, say "Nobody here knows your name yet." instead.
Carry out fighting in the arena:
{T}increase gold by 3;
{T}say "The crowd cheers. You win 3 gold.";
{T}try looking.

Check gathering rumours:
{T}if rumours heard is true, say "Nothing new today." instead.
Carry out gathering rumours:
{T}now rumours heard is true;
{T}increase fame by 1;
{T}say "Someone mentions a buried bell. You feel bolder.";
{T}try looking.

Carry out heading home:
{T}say "You sleep well.";
{T}end the story saying "The end".
'''
N["storylet-pool"] = "Each card is an action with a check rule; the room description lists only the cards whose conditions are true. Keep each card's condition the same in both places."

I7["salience-pick"] = f'''"Salience Pick"

The Gate is a room. "A guard stands at the gate. (Type EXAMINE GUARD.)"
The guard is a man in the Gate.

Fame is a number that varies. Fame is 6.
Known thief is a truth state that varies.

Instead of examining the guard:
{T}if fame is at least 5:
{T}{T}say "The guard bows. 'Welcome, hero of the north.'";
{T}otherwise if known thief is true:
{T}{T}say "'Back again, thief?' the guard sneers.";
{T}otherwise:
{T}{T}say "'Halt!' says the guard."
'''
N["salience-pick"] = "The first true branch plays, so order them from most to least specific. For many lines, keep them in a table and choose the first row whose condition is true."

I7["counted-clock"] = f'''"A Counted Clock"

The Old House is a room. "You could SEARCH the ATTIC or the CELLAR."
The attic is scenery in the Old House.
The cellar is scenery in the Old House.

Hours is a number that varies. Hours is 3.

Instead of searching the attic:
{T}say "Dust and old letters."

Instead of searching the cellar:
{T}say "Wine and rats."

Every turn:
{T}decrease hours by 1;
{T}if hours is 0:
{T}{T}say "The sun rises. Time is up.";
{T}{T}end the story saying "The end";
{T}otherwise:
{T}{T}say "[hours] hour[s] until dawn."
'''
N["counted-clock"] = "Every command the reader types is a turn, so an every-turn rule is a clock. Inform also keeps a time of day: rules such as At 6:00 AM: run at a set time."

I7["timed-choice"] = f'''"A Timed Choice (in Turns)"

The Porch is a room. "'Do you love me?' she asks. (Type YES or NO.)"

Answered is a truth state that varies.

Instead of saying yes:
{T}now answered is true;
{T}say "She smiles.";
{T}end the story saying "The end".

Instead of saying no:
{T}now answered is true;
{T}say "She turns away.";
{T}end the story saying "The end".

Every turn when answered is false:
{T}say "The silence answers for you.";
{T}end the story saying "The end".
'''
N["timed-choice"] = "Inform counts turns, not seconds: here the reader has one command to answer, and doing anything else counts as silence. A real clock needs an extension for Glulx timers."

I7["parallel-tracks"] = f'''"Parallel Tracks"

The Crossroads is a room. "Whose story next? (Type ANA or BEN.)"

Ana step is a number that varies.
Ben step is a number that varies.

Following Ana is an action applying to nothing. Understand "ana" as following Ana.
Following Ben is an action applying to nothing. Understand "ben" as following Ben.

Check following Ana:
{T}if Ana step is 2, say "Ana is already waiting at the station." instead.
Carry out following Ana:
{T}increase Ana step by 1;
{T}say "[if Ana step is 1]Ana boards the night train.[otherwise]Ana reaches the border.[end if]"

Check following Ben:
{T}if Ben step is 2, say "Ben is already waiting at the station." instead.
Carry out following Ben:
{T}increase Ben step by 1;
{T}say "[if Ben step is 1]Ben burns the letters.[otherwise]Ben steals a car.[end if]"

Every turn when Ana step is 2 and Ben step is 2:
{T}say "Ana and Ben meet at the station.";
{T}end the story saying "The end".
'''
N["parallel-tracks"] = "Each track keeps its own counter. For tracks where the reader really becomes the other character, Inform can switch who the player is: now the player is Ben."

I7["hot-seat-turns"] = f'''"Two Players, One Device"

The Table is a room. "Player [current player], your move. The other player looks away. (Type TRUST or BETRAY.)"

Current player is a number that varies. Current player is 1.
Round is a number that varies. Round is 1.
Last move is a text that varies.

Trusting is an action applying to nothing. Understand "trust" as trusting.
Betraying is an action applying to nothing. Understand "betray" as betraying.

To take a move of (choice - text):
{T}now last move is choice;
{T}now current player is 3 minus current player;
{T}increase round by 1;
{T}if round is greater than 4:
{T}{T}say "The last move was to [last move]. The game is over.";
{T}{T}end the story saying "The end";
{T}otherwise:
{T}{T}say "Pass the device to Player [current player]. Your rival just chose to [last move]."

Carry out trusting:
{T}take a move of "trust".

Carry out betraying:
{T}take a move of "betray".
'''
N["hot-seat-turns"] = "A phrase (To take a move of ...) holds what both actions share, so each move is written once."

I7["cross-playthrough-memory"] = f'''"Memory Across Playthroughs"

The Corridor is a room. "A red door and a blue door[if the File of Memories exists]. You have died here before. This time, you hesitate[end if]."
The red door is scenery in the Corridor.
The blue door is scenery in the Corridor.

The File of Memories is called "memories".

Instead of opening the red door:
{T}write "You fell through the red door." to the File of Memories;
{T}say "The floor gives way.";
{T}end the story saying "You have died".

Instead of opening the blue door:
{T}say "Sunlight.";
{T}end the story saying "You escaped".
'''
N["cross-playthrough-memory"] = "Inform can write small files that stay after the game ends; the next playthrough checks whether the file exists. This needs the Glulx story format, which is Inform's default."

I7["detour-and-return"] = f'''"A Detour That Returns"

The Platform is a room. "(Type WAIT.)"

To remember the summer:
{T}say "A summer porch, a laugh you have not heard in years."

When play begins:
{T}say "The train is late. You touch the locket.";
{T}remember the summer;
{T}say "The train arrives, and you board."

Instead of waiting:
{T}say "Somewhere past midnight you touch the locket again.";
{T}remember the summer;
{T}say "You fall asleep.";
{T}end the story saying "The end".
'''
N["detour-and-return"] = "A phrase (To remember the summer) is the reusable scene: it runs wherever it is called, and the story carries on from that point."

assert set(I7) == {r["id"] for r in R["recipes"]}, set(r["id"] for r in R["recipes"]) ^ set(I7)
for r in R["recipes"]:
    r["code"]["inform7"] = I7[r["id"]]
    r.setdefault("status", {})["inform7"] = "workaround" if r["id"] == "timed-choice" else "tested"
    if N.get(r["id"]):
        r.setdefault("notes", {})["inform7"] = N[r["id"]]

json.dump(R, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(I7), "inform 7 recipes;", len(R["tools"]), "tools")
