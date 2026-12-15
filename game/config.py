"""Central settings so numbers are easy to tweak without touching game logic."""

TITLE = "Mystery Mansion"

# Phase lengths in seconds
INSPECT_SECONDS = 45
BLACKOUT_SECONDS = 3.0
CHANGED_SECONDS = 60

# Room and player
PLAYER_LIMIT = 6.2          # player can walk from -limit to +limit on x and z
PLAYER_SPEED = 5
START_POSITION = (0, 0, -5.5)
INTERACT_DISTANCE = 6

# Scoring
POINTS_CORRECT_CHANGE = 100
POINTS_WRONG_PICK = -50
POINTS_CORRECT_SUSPECT = 300

# How many changes happen each round, and how many of them must carry a clue
CHANGES_PER_ROUND = 4
MIN_CLUE_CHANGES = 3
