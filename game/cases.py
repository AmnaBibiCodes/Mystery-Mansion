"""Mystery cases and the round generator.

Every case has 4 suspects with 4 traits each. Some room changes reveal one trait
of the culprit. Only the real culprit matches every revealed trait, so the
mystery can always be solved by careful observation. Other changes are red
herrings. Each round picks a random mix of changes, so replaying a case feels
different, and the order of cases is shuffled every session.
"""
import random

from . import config

CASES = [
    # ------------------------------------------------------------ case 1
    {
        "id": "necklace",
        "title": "The Missing Pearl Necklace",
        "room": "study",
        "story": ("Last night Lady Ashworth's pearl necklace vanished from the wall safe in "
                  "her husband's study. The safe was not forced. Only four people were in "
                  "the house, and the thief left the study in a hurry."),
        "objective": "Find what the thief changed in the study, then name the thief.",
        "trait_labels": {"height": "Height", "hand": "Writes with", "entry": "Came from", "shoes": "Shoes"},
        "trait_text": {
            "height": {"tall": "tall (about 6'3\")", "short": "short (about 5'2\")"},
            "hand": {"left": "left hand", "right": "right hand"},
            "entry": {"garden": "the garden", "hall": "the main hall"},
            "shoes": {"muddy": "muddy boots", "clean": "clean polished shoes"},
        },
        "suspects": [
            {"name": "Graves", "role": "Butler", "traits": {"height": "tall", "hand": "right", "entry": "hall", "shoes": "clean"}},
            {"name": "Marta", "role": "Cook", "traits": {"height": "short", "hand": "right", "entry": "garden", "shoes": "clean"}},
            {"name": "Clara", "role": "Niece", "traits": {"height": "short", "hand": "left", "entry": "hall", "shoes": "clean"}},
            {"name": "Ned", "role": "Gardener", "traits": {"height": "short", "hand": "left", "entry": "garden", "shoes": "muddy"}},
        ],
        "culprit": "Ned",
        "changes": [
            {"obj": "stool", "type": "moved", "to": (-4, 5.2), "reveals": ("height", "short"),
             "clue": "The stool was dragged under the top shelf. The thief needed it to reach something high."},
            {"obj": "lamp", "type": "moved", "to": (2.6, 2.5), "reveals": ("hand", "left"),
             "clue": "The lamp was moved to the right side of the desk, where a left-handed person puts it."},
            {"obj": "rug", "type": "replaced", "color": (75, 55, 35), "reveals": ("shoes", "muddy"),
             "clue": "The rug is covered in dark mud marks from heavy boots."},
            {"obj": "curtain", "type": "moved", "to": (6.8, -3.4), "reveals": ("entry", "garden"),
             "clue": "The curtain was pulled aside and the garden window is open. The thief came in from outside."},
            {"obj": "vase", "type": "removed", "reveals": None,
             "clue": "The cheap vase is gone from its spot."},
            {"obj": "globe", "type": "moved", "to": (3, 5.0), "reveals": None,
             "clue": "The globe sits in a new spot."},
        ],
    },
    # ------------------------------------------------------------ case 2
    {
        "id": "wine",
        "title": "Poison in the Wine",
        "room": "dining",
        "story": ("During Lord Ashworth's birthday dinner a guest collapsed after one sip of "
                  "wine. The doctor says it was poison, added to a glass when the room was "
                  "empty for a few minutes. One of the four people at the party did it."),
        "objective": "Spot what changed at the table and find the poisoner.",
        "trait_labels": {"hand": "Writes with", "key": "Cellar key", "height": "Height", "smoke": "Smokes"},
        "trait_text": {
            "hand": {"left": "left hand", "right": "right hand"},
            "key": {"yes": "has a cellar key", "no": "has no cellar key"},
            "height": {"tall": "tall (over 6 ft)", "short": "short (under 5'5\")"},
            "smoke": {"yes": "smokes cigars", "no": "does not smoke"},
        },
        "suspects": [
            {"name": "Pierre", "role": "Chef", "traits": {"hand": "right", "key": "yes", "height": "short", "smoke": "no"}},
            {"name": "Vivian", "role": "Lady guest", "traits": {"hand": "right", "key": "no", "height": "tall", "smoke": "yes"}},
            {"name": "Colonel Reed", "role": "Old soldier", "traits": {"hand": "left", "key": "yes", "height": "tall", "smoke": "yes"}},
            {"name": "Josie", "role": "Maid", "traits": {"hand": "left", "key": "yes", "height": "short", "smoke": "no"}},
        ],
        "culprit": "Colonel Reed",
        "changes": [
            {"obj": "glass", "type": "moved", "to": (-1.1, 0.9), "reveals": ("hand", "left"),
             "clue": "The poisoned glass was set on the left of the plate, within reach of a left hand."},
            {"obj": "clock", "type": "moved", "to": (2.2, 6.8), "reveals": ("height", "tall"),
             "clue": "The clock on the high mantel was slid aside. Nobody used a chair, so the person is tall."},
            {"obj": "ashtray", "type": "replaced", "color": (45, 45, 48), "reveals": ("smoke", "yes"),
             "clue": "The ashtray is full of fresh grey cigar ash."},
            {"obj": "cellar_door", "type": "replaced", "color": (35, 22, 12), "reveals": ("key", "yes"),
             "clue": "The cellar door is unlocked with no damage to the lock. A key was used."},
            {"obj": "flowers", "type": "removed", "reveals": None,
             "clue": "The flowers are gone from the table."},
            {"obj": "chair_foot", "type": "moved", "to": (1.4, -1.2), "reveals": None,
             "clue": "The foot chair was pushed to the side."},
        ],
    },
    # ------------------------------------------------------------ case 3
    {
        "id": "gallery",
        "title": "Theft at Northbridge Gallery",
        "room": "gallery",
        "story": ("The small gold coin in the display case disappeared overnight, along with "
                  "a roll of canvas that was meant for the next exhibition. The cameras were "
                  "off for ten minutes. Four people had access to the building."),
        "objective": "Notice what changed in the gallery and unmask the thief.",
        "trait_labels": {"code": "Alarm code", "shoes": "Shoes", "hand": "Writes with", "bag": "Carries"},
        "trait_text": {
            "code": {"yes": "knows the alarm code", "no": "does not know the alarm code"},
            "shoes": {"sneakers": "rubber sneakers", "heels": "high heels"},
            "hand": {"left": "left hand", "right": "right hand"},
            "bag": {"yes": "a big bag", "no": "no bag"},
        },
        "suspects": [
            {"name": "Elena", "role": "Curator", "traits": {"code": "yes", "shoes": "heels", "hand": "right", "bag": "yes"}},
            {"name": "Marcus", "role": "Night guard", "traits": {"code": "yes", "shoes": "sneakers", "hand": "right", "bag": "no"}},
            {"name": "Theo", "role": "Young artist", "traits": {"code": "no", "shoes": "sneakers", "hand": "left", "bag": "yes"}},
            {"name": "Sophie", "role": "Art critic", "traits": {"code": "no", "shoes": "heels", "hand": "left", "bag": "no"}},
        ],
        "culprit": "Theo",
        "changes": [
            {"obj": "alarm_panel", "type": "recolor", "part": 1, "color": (230, 50, 50), "reveals": ("code", "no"),
             "clue": "The alarm light is red and the panel has scratches. Someone tried to guess the code."},
            {"obj": "mat", "type": "replaced", "color": (30, 30, 34), "reveals": ("shoes", "sneakers"),
             "clue": "The mat has black rubber scuff marks, typical for sneakers."},
            {"obj": "rope", "type": "moved", "to": (3, 0.6), "reveals": ("hand", "left"),
             "clue": "The rope was unhooked and dragged to the left, as a left-handed person tends to do."},
            {"obj": "bin", "type": "moved", "to": (4.2, -2.6), "reveals": ("bag", "yes"),
             "clue": "The bin was pushed away to make room for a large bag on the floor."},
            {"obj": "plant", "type": "removed", "reveals": None,
             "clue": "The potted plant has disappeared."},
            {"obj": "bench", "type": "moved", "to": (-1.6, 0), "reveals": None,
             "clue": "The bench was pushed aside."},
        ],
    },
    # ------------------------------------------------------------ case 4
    {
        "id": "formula",
        "title": "The Vanished Formula",
        "room": "lab",
        "story": ("Helix Lab's secret vaccine formula was stolen from the locked sample fridge "
                  "at midnight. Four staff members were working late. Nobody saw anything, "
                  "but the lab itself may remember."),
        "objective": "Check what changed in the lab and find who stole the formula.",
        "trait_labels": {"hand": "Dominant hand", "height": "Height", "card": "Keycard", "gloves": "Gloves"},
        "trait_text": {
            "hand": {"left": "left hand", "right": "right hand"},
            "height": {"tall": "tall", "short": "short"},
            "card": {"yes": "has a keycard", "no": "no keycard"},
            "gloves": {"yes": "always wears gloves", "no": "never wears gloves"},
        },
        "suspects": [
            {"name": "Dr. Patel", "role": "Lead scientist", "traits": {"hand": "right", "height": "tall", "card": "yes", "gloves": "yes"}},
            {"name": "Leo", "role": "Intern", "traits": {"hand": "left", "height": "tall", "card": "no", "gloves": "no"}},
            {"name": "Prof. Wren", "role": "Visiting professor", "traits": {"hand": "right", "height": "short", "card": "yes", "gloves": "no"}},
            {"name": "Ivy", "role": "Lab technician", "traits": {"hand": "left", "height": "short", "card": "yes", "gloves": "yes"}},
        ],
        "culprit": "Ivy",
        "changes": [
            {"obj": "microscope", "type": "moved", "to": (-2.2, 3), "reveals": ("hand", "left"),
             "clue": "The microscope was turned to the left side of the bench, set up for a left-handed user."},
            {"obj": "stool", "type": "moved", "to": (5.0, 3.0), "reveals": ("height", "short"),
             "clue": "The stool was dragged to the tall shelf. The thief had to climb to reach the top."},
            {"obj": "card_reader", "type": "recolor", "part": 1, "color": (60, 220, 90), "reveals": ("card", "yes"),
             "clue": "The reader shows a green light. A valid keycard was swiped at midnight."},
            {"obj": "glove_box", "type": "moved", "to": (0.2, 3.5), "reveals": ("gloves", "yes"),
             "clue": "A fresh pair was pulled from the glove box and the lid was left open. There are no fingerprints."},
            {"obj": "beaker_rack", "type": "removed", "reveals": None,
             "clue": "The beaker rack is no longer on the floor."},
            {"obj": "bin", "type": "moved", "to": (3.6, -3.5), "reveals": None,
             "clue": "The waste bin was shifted."},
        ],
    },
]


def get_case(case_id):
    for case in CASES:
        if case["id"] == case_id:
            return case
    raise KeyError(case_id)


def suspects_matching(case, revealed):
    """Return the suspects whose traits match every revealed (trait, value) pair."""
    return [s for s in case["suspects"]
            if all(s["traits"][trait] == value for trait, value in revealed)]


def solvable(case, changes):
    """True if the clues in `changes` leave only the real culprit."""
    revealed = [c["reveals"] for c in changes if c["reveals"]]
    left = suspects_matching(case, revealed)
    return len(left) == 1 and left[0]["name"] == case["culprit"]


def make_round(case, rng=None):
    """Build one playable round from a case: a random solvable set of changes."""
    rng = rng or random
    changes = case["changes"]
    for _ in range(200):
        picked = rng.sample(changes, config.CHANGES_PER_ROUND)
        clues = [c for c in picked if c["reveals"]]
        if len(clues) >= config.MIN_CLUE_CHANGES and solvable(case, picked):
            break
    else:  # safety net, never needed with the current data
        picked = [c for c in changes if c["reveals"]]
    suspects = list(case["suspects"])
    rng.shuffle(suspects)
    return {"case": case, "changes": picked, "suspects": suspects}


def explain_solution(case, picked_changes):
    """One readable sentence explaining why the culprit is the culprit."""
    culprit = next(s for s in case["suspects"] if s["name"] == case["culprit"])
    parts = []
    for c in picked_changes:
        if c["reveals"]:
            trait, value = c["reveals"]
            parts.append(case["trait_text"][trait][value])
    return f"{culprit['name']} ({culprit['role']}) matches every clue, and is the only one who does: " + ", ".join(parts) + "."


def shuffled_case_order(rng=None):
    rng = rng or random
    order = list(CASES)
    rng.shuffle(order)
    return order
