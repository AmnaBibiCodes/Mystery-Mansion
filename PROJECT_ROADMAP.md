# Mystery Mansion — HCI Game Roadmap

## Project goal

Build a polished, playable 3D mystery-observation game for the Human Computer Interaction course. The player enters a room, studies its contents, then identifies what changed and uses the clues to solve the mystery.

## Deadline strategy

Prioritize a complete, reliable game loop over a large unfinished game. The first submission-ready version should run locally without an internet connection or API key.

## Technology

- **Language:** Python
- **3D engine:** Ursina
- **Editor:** Visual Studio Code
- **Version control:** Git and GitHub
- **Assets:** Ursina primitives and locally stored textures/audio; avoid large downloads during the MVP

## Core gameplay loop

1. **Main menu:** Start Game, Instructions, and Exit.
2. **Case briefing:** Present the case title, short story, suspects, and objective.
3. **Room inspection:** Let the player walk around a 3D room and inspect objects for a short timed period.
4. **Blackout / transition:** Fade or briefly switch to a dark screen.
5. **Changed-room phase:** Return to the room with selected objects moved, removed, or replaced.
6. **Observation challenge:** Player selects which objects changed from a clear list or interactive object targets.
7. **Deduction:** Show the evidence and ask the player to identify the responsible suspect using multiple-choice answers.
8. **Result:** Explain the correct answer, award a score, and offer the next case or replay.

## HCI features to demonstrate

- Clear visual hierarchy and readable interface
- Consistent controls and immediate feedback
- Learnable interaction: WASD movement, mouse look, and a visible interaction prompt
- Visibility of system status: inspection timer, phase label, and progress
- Error prevention: confirmation before submitting a final suspect choice
- Recognition over recall: visible suspect profiles and evidence notes
- Accessibility basics: high-contrast text, sensible font sizes, and keyboard navigation for menus
- Feedback: highlight selected objects and explain the result after submission

## MVP scope

### Must have
- A working main menu and instructions screen
- One complete 3D room
- Player movement and camera controls
- At least 8 visible room objects
- A timed observation phase
- A changed-room phase with at least 3 object changes
- Object-change selection and suspect multiple-choice
- Score/result screen and restart
- A small set of reusable cases selected randomly

### Only if time remains
- Additional room layouts and object models
- Sound effects and background ambience
- More case variations
- Better lighting, particles, and visual transitions
- Persistent high score

## Suggested project structure

```text
Mystery-Mansion/
├── main.py
├── requirements.txt
├── README.md
├── PROJECT_ROADMAP.md
├── game/
│   ├── __init__.py
│   ├── config.py
│   ├── cases.py
│   ├── room.py
│   ├── player.py
│   ├── ui.py
│   └── game_manager.py
└── assets/
    ├── textures/
    └── audio/
```

## Two-day build order

### Day 1 — playable foundation
1. Confirm the project runs in VS Code on the D: drive.
2. Install and verify Ursina.
3. Build the main menu and instructions.
4. Create the room, lighting, floor, walls, and interactable objects.
5. Add first-person movement and camera controls.
6. Implement the inspection timer and phase transitions.
7. Implement object changes and a basic selection interface.

### Day 2 — complete game and polish
1. Add case data, suspects, clues, and answer validation.
2. Connect the observation challenge to the deduction phase.
3. Add score, feedback, replay, and next-case flow.
4. Improve UI contrast, prompts, transitions, and sound if time allows.
5. Test a full playthrough several times.
6. Update README with setup instructions, controls, screenshots, and credits.

## Important implementation rule

Keep the core mystery data local and deterministic for the submission build. Randomly choose from authored case templates and object-change patterns. This gives the experience variety without risking a broken game because an external AI service, internet connection, or API key is unavailable. If time remains, an optional AI-generated briefing can be added behind a safe fallback.

## Definition of done

A new player can launch the game, understand the instructions, inspect the room, notice and select changed objects, identify a suspect, receive a clear explanation and score, and start another round without restarting the application.
