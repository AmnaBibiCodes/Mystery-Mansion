# Mystery Mansion

A 3D observation and deduction game for the Human Computer Interaction course. You get a case, memorise a 3D room, the lights go out, the room changes, and you use what you noticed to name the culprit.

## How it works

1. Read the case briefing (story and four suspects).
2. Walk around the room and memorise it (45 seconds).
3. Blackout. Some objects are moved, removed or recoloured.
4. Walk around again and tick the objects you think changed.
5. Each change you spot gives a clue about the culprit. Missed changes give nothing.
6. Accuse a suspect and confirm. See the full explanation and your score.

There are 4 cases (study, dining room, art gallery, lab). The order is shuffled every session, and each round uses a random mix of changes, including red herrings.

## Run it (Windows, drive D)

```
cd D:\Mystery-Mansion
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Python 3.10 to 3.12 is recommended. The game needs no internet and no API key.

## Controls

| Key | Action |
|---|---|
| W A S D | Move |
| Mouse | Look around |
| E | Examine the object in the centre of the screen |
| Tab | Open the case file |
| Enter | Continue |
| Esc | Back or quit |

## HCI principles used

- Visibility of system status: phase label, countdown timer, selected count
- Recognition over recall: case file (Tab) and a checklist of all objects instead of free typing
- Error prevention: confirmation dialog before the final accusation, and a check for an empty answer
- Consistency: same keys and button style on every screen, keyboard shortcuts shown on buttons
- Feedback: object name prompt, examine notes, colour coded results, score breakdown
- Learnability: "How to Play" screen and on-screen controls hint

## Project structure

```
main.py                 entry point
game/config.py          timings, scoring, limits
game/layouts.py         the four 3D rooms (cubes and spheres only)
game/cases.py           cases, suspects, clues and the round generator
game/room.py            builds the room and applies changes
game/player.py          first-person controller
game/ui.py              HUD and all menus
game/game_manager.py    phase state machine
tests/test_cases.py     checks that every case is solvable
```

## Tests

```
python tests/test_cases.py
```

## Credits

Python, Ursina Engine (Panda3D). Roadmap in `PROJECT_ROADMAP.md`.
