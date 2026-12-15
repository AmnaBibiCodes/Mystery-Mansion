"""All 2D screens and the HUD. Everything is rebuilt per screen, which keeps the code simple."""
import textwrap

from ursina import Entity, Text, Button, camera, color, destroy, Color

C_BG = Color(0.05, 0.06, 0.10, 1)
C_PANEL = Color(0.12, 0.14, 0.22, 1)
C_ACCENT = Color(0.95, 0.75, 0.25, 1)
C_GOOD = Color(0.25, 0.65, 0.35, 1)
C_BAD = Color(0.80, 0.30, 0.30, 1)
C_BTN = Color(0.18, 0.30, 0.55, 1)
C_TEXT = Color(0.96, 0.96, 0.98, 1)
C_MUTED = Color(0.72, 0.75, 0.82, 1)


def wrap(text, width):
    return "\n".join(textwrap.fill(line, width) if line else "" for line in text.split("\n"))


def label(parent, text, x, y, scale=1.0, col=C_TEXT, origin=(-0.5, 0.5), z=-0.01):
    return Text(text=text, parent=parent, position=(x, y, z), scale=scale, color=col, origin=origin)


def panel(parent, w, h, x=0, y=0, col=C_PANEL, z=0):
    return Entity(parent=parent, model="quad", scale=(w, h), position=(x, y, z), color=col)


def button(parent, text, x, y, w, h, on_click, col=C_BTN):
    b = Button(parent=parent, text=text, position=(x, y, -0.02), scale=(w, h), color=col)
    b.on_click = on_click
    b.highlight_color = col.tint(0.25)
    b.pressed_color = col.tint(-0.15)
    return b


class Hud:
    """Always-visible status: phase, timer, interaction prompt and a short note."""

    def __init__(self):
        self.root = Entity(parent=camera.ui, enabled=False)
        panel(self.root, 0.62, 0.075, -0.56, 0.455, Color(0, 0, 0, 0.55))
        self.phase = label(self.root, "", -0.86, 0.485, 1.1, C_ACCENT)
        self.progress = label(self.root, "", -0.86, 0.445, 0.8, C_MUTED)
        panel(self.root, 0.22, 0.07, 0.0, 0.455, Color(0, 0, 0, 0.55))
        self.timer = label(self.root, "", 0.0, 0.455, 1.6, C_TEXT, origin=(0, 0))
        panel(self.root, 0.62, 0.045, 0.0, -0.46, Color(0, 0, 0, 0.55))
        self.hint = label(self.root, "", 0.0, -0.46, 0.85, C_MUTED, origin=(0, 0))
        self.prompt_bg = panel(self.root, 0.5, 0.06, 0.0, -0.1, Color(0, 0, 0, 0.6))
        self.prompt = label(self.root, "", 0.0, -0.1, 1.2, C_ACCENT, origin=(0, 0))
        self.note_bg = panel(self.root, 0.9, 0.09, 0.0, -0.33, Color(0, 0, 0, 0.7))
        self.note = label(self.root, "", 0.0, -0.33, 1.0, C_TEXT, origin=(0, 0))
        self.cross = label(self.root, "+", 0.0, 0.0, 1.6, Color(1, 1, 1, 0.7), origin=(0, 0))
        self.case_panel = Entity(parent=self.root, enabled=False)
        self.case_text = None
        self.set_prompt("")
        self.set_note("")

    def show(self, on=True):
        self.root.enabled = on

    def set_phase(self, text, progress=""):
        self.phase.text = text
        self.progress.text = progress

    def set_timer(self, seconds):
        s = max(0, int(seconds + 0.99))
        self.timer.text = f"{s // 60}:{s % 60:02d}" if seconds is not None else ""
        self.timer.color = C_BAD if s <= 10 else C_TEXT

    def clear_timer(self):
        self.timer.text = ""

    def set_hint(self, text):
        self.hint.text = text

    def set_prompt(self, text):
        self.prompt.text = text
        self.prompt_bg.enabled = bool(text)

    def set_note(self, text):
        self.note.text = wrap(text, 80) if text else ""
        self.note_bg.enabled = bool(text)

    def set_case_file(self, rnd):
        for c in list(self.case_panel.children):
            destroy(c)
        case = rnd["case"]
        panel(self.case_panel, 0.5, 0.5, -0.58, 0.05, Color(0.05, 0.06, 0.1, 0.9))
        label(self.case_panel, "CASE FILE", -0.82, 0.27, 1.1, C_ACCENT)
        label(self.case_panel, wrap(case["title"], 32), -0.82, 0.23, 0.9, C_TEXT)
        lines = ["", "Suspects:"] + [f"- {s['name']}, {s['role']}" for s in rnd["suspects"]]
        label(self.case_panel, "\n".join(lines), -0.82, 0.17, 0.85, C_MUTED)

    def toggle_case_file(self):
        self.case_panel.enabled = not self.case_panel.enabled


class Screens:
    """Full-screen menus. Only one is visible at a time."""

    def __init__(self):
        self.current = None

    def clear(self):
        if self.current:
            destroy(self.current)
            self.current = None

    def _new(self, title, subtitle=None):
        self.clear()
        self.current = Entity(parent=camera.ui)
        panel(self.current, 3, 2, 0, 0, C_BG, z=0.5)
        label(self.current, title, 0, 0.43, 2.0, C_ACCENT, origin=(0, 0))
        if subtitle:
            label(self.current, subtitle, 0, 0.375, 0.95, C_MUTED, origin=(0, 0))
        return self.current

    # ------------------------------------------------------------------ menu
    def menu(self, on_start, on_help, on_quit, total_score=0):
        s = self._new("MYSTERY MANSION", "Look carefully. Something will change.")
        button(s, "Start Game  [Enter]", 0, 0.12, 0.42, 0.075, on_start, C_GOOD)
        button(s, "How to Play  [H]", 0, 0.02, 0.42, 0.075, on_help)
        button(s, "Exit  [Esc]", 0, -0.08, 0.42, 0.075, on_quit, C_BAD)
        if total_score:
            label(s, f"Session score: {total_score}", 0, -0.2, 1.0, C_ACCENT, origin=(0, 0))
        label(s, "Human Computer Interaction project. Built with Python and Ursina.", 0, -0.45, 0.7, C_MUTED, origin=(0, 0))

    def help(self, on_back):
        s = self._new("HOW TO PLAY")
        text = (
            "1. Read the case briefing. You get a mystery and four suspects.\n"
            "2. Walk into the room and memorise it. You have 45 seconds.\n"
            "3. The lights go out. Some objects are moved, removed or changed.\n"
            "4. Walk around again, then tick the objects you think changed.\n"
            "5. Every change you notice gives you a clue about the culprit.\n"
            "   Changes you miss give you no clue, so look closely.\n"
            "6. Use your clues to accuse one suspect. You must confirm your choice.\n"
            "\n"
            "Controls\n"
            "W A S D  move        Mouse  look around        E  examine an object\n"
            "Tab  open the case file        Enter  continue        Esc  back or quit\n"
            "\n"
            "Scoring: +100 per change found, -50 per wrong guess, +300 for the right suspect."
        )
        label(s, text, -0.62, 0.3, 1.0, C_TEXT)
        button(s, "Back  [Enter]", 0, -0.4, 0.3, 0.07, on_back)

    # -------------------------------------------------------------- briefing
    def briefing(self, rnd, room_name, on_go, number):
        case = rnd["case"]
        s = self._new(f"CASE {number}: {case['title'].upper()}", f"Location: {room_name}")
        label(s, wrap(case["story"], 85), -0.7, 0.3, 1.0, C_TEXT)
        label(s, "Suspects", -0.7, 0.12, 1.1, C_ACCENT)
        y = 0.06
        for sus in rnd["suspects"]:
            label(s, f"{sus['name']}  ({sus['role']})", -0.7, y, 1.0, C_TEXT)
            y -= 0.05
        label(s, wrap("Goal: " + case["objective"], 85), -0.7, y - 0.03, 0.95, C_MUTED)
        button(s, "Enter the room  [Enter]", 0, -0.4, 0.45, 0.075, on_go, C_GOOD)

    # ------------------------------------------------------------- checklist
    def checklist(self, objects, selected, on_toggle, on_submit, message=""):
        s = self._new("WHAT CHANGED?", "Tick every object you think was moved, removed or altered.")
        self._buttons = {}
        for i, (oid, name) in enumerate(objects):
            col_i, row_i = divmod(i, 6)
            x = -0.32 + col_i * 0.64
            y = 0.27 - row_i * 0.085
            is_on = oid in selected
            b = button(s, ("[x] " if is_on else "[  ] ") + name, x, y, 0.58, 0.07,
                       (lambda o=oid: on_toggle(o)), C_ACCENT if is_on else C_BTN)
            if is_on:
                b.text_color = Color(0.1, 0.1, 0.1, 1)
        label(s, f"Selected: {len(selected)}", -0.6, -0.33, 1.0, C_TEXT)
        if message:
            label(s, message, 0.0, -0.33, 1.0, C_BAD, origin=(0, 0))
        button(s, "Submit answer  [Enter]", 0, -0.42, 0.45, 0.075, on_submit, C_GOOD)

    # ---------------------------------------------------------------- reveal
    def reveal(self, correct, missed, wrong, notes, on_next):
        s = self._new("YOUR OBSERVATIONS")
        left = ["Found:"] + [f"  [+] {n}" for n in correct] if correct else ["Found:", "  nothing"]
        label(s, "\n".join(left), -0.78, 0.32, 1.0, C_GOOD)
        right = ["Missed:"] + [f"  [-] {n}" for n in missed] if missed else ["Missed:", "  nothing, great eyes!"]
        label(s, "\n".join(right), -0.3, 0.32, 1.0, C_BAD if missed else C_GOOD)
        w = ["Wrong guesses:"] + [f"  [x] {n}" for n in wrong] if wrong else ["Wrong guesses:", "  none"]
        label(s, "\n".join(w), 0.22, 0.32, 1.0, C_ACCENT if wrong else C_GOOD)
        label(s, "Evidence notebook", -0.78, 0.0, 1.1, C_ACCENT)
        label(s, "\n".join(wrap("- " + n, 95) for n in notes) if notes else "No clues found. You will have to guess.",
              -0.78, -0.04, 0.9, C_TEXT)
        button(s, "Accuse a suspect  [Enter]", 0, -0.44, 0.45, 0.075, on_next, C_GOOD)

    # ------------------------------------------------------------- deduction
    def deduction(self, rnd, notes, on_pick):
        case = rnd["case"]
        s = self._new("WHO DID IT?", "Click a suspect or press 1 to 4. You will be asked to confirm.")
        label(s, "Your evidence", -0.85, 0.3, 1.1, C_ACCENT)
        label(s, "\n".join(wrap("- " + n, 42) for n in notes) if notes else "You found no clues.",
              -0.85, 0.25, 0.85, C_TEXT)
        for i, sus in enumerate(rnd["suspects"]):
            y = 0.27 - i * 0.18
            card = button(s, "", 0.28, y, 0.8, 0.16, (lambda n=sus["name"]: on_pick(n)))
            card.z = 0.02   # keep the card behind its text
            label(s, f"[{i + 1}] {sus['name']}, {sus['role']}", -0.1, y + 0.065, 1.0, C_ACCENT)
            traits = []
            for t, v in sus["traits"].items():
                traits.append(f"{case['trait_labels'][t]}: {case['trait_text'][t][v]}")
            label(s, "  |  ".join(traits[:2]) + "\n" + "  |  ".join(traits[2:]), -0.1, y + 0.025, 0.8, C_TEXT)

    def confirm(self, name, on_yes, on_no):
        box = Entity(parent=self.current)
        panel(box, 3, 2, 0, 0, Color(0, 0, 0, 0.7), z=-0.05)
        panel(box, 0.8, 0.32, 0, 0, C_PANEL, z=-0.06)
        label(box, f"Accuse {name}?", 0, 0.08, 1.6, C_ACCENT, origin=(0, 0), z=-0.1)
        label(box, "This is your final answer.", 0, 0.02, 1.0, C_TEXT, origin=(0, 0), z=-0.1)
        b1 = button(box, "Yes, accuse  [Y]", -0.18, -0.07, 0.3, 0.07, on_yes, C_GOOD)
        b2 = button(box, "No, go back  [N]", 0.18, -0.07, 0.3, 0.07, on_no, C_BAD)
        for b in (b1, b2):
            b.z = -0.12
        return box

    # ---------------------------------------------------------------- result
    def result(self, correct, culprit, explanation, all_clues, breakdown, total, on_next, on_menu):
        title = "CASE SOLVED!" if correct else "WRONG SUSPECT"
        s = self._new(title)
        s.children[1].color = C_GOOD if correct else C_BAD
        label(s, wrap(f"The culprit was {culprit}. {explanation}", 90), -0.82, 0.34, 1.0, C_TEXT)
        label(s, "What really happened", -0.82, 0.18, 1.1, C_ACCENT)
        label(s, "\n".join(wrap("- " + c, 100) for c in all_clues), -0.82, 0.14, 0.95, C_TEXT)
        label(s, "\n".join(breakdown) + f"\nSession total: {total}", -0.82, -0.17, 1.0, C_ACCENT)
        button(s, "Next case  [Enter]", 0.12, -0.44, 0.35, 0.07, on_next, C_GOOD)
        button(s, "Main menu  [M]", 0.52, -0.44, 0.3, 0.07, on_menu)
