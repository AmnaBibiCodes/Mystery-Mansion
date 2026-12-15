"""The game state machine. One phase at a time, driven by update() and input()."""
import random

from ursina import Entity, Text, camera, color, mouse, raycast, destroy, application, Color, time, Vec3

from . import config, cases
from .layouts import LAYOUTS
from .player import make_player, reset_player, keep_inside
from .room import Room
from .ui import Hud, Screens, label, panel, C_ACCENT, C_TEXT, C_MUTED

MENU, HELP, BRIEFING, INSPECT, BLACKOUT, CHANGED, CHECKLIST, REVEAL, DEDUCTION, CONFIRM, RESULT = range(11)

CHANGE_WORDS = {"moved": "was moved", "removed": "is missing", "replaced": "changed colour", "recolor": "changed colour"}


class Game(Entity):
    def __init__(self):
        super().__init__()
        camera.fov = 80
        self.player = make_player()
        self.hud = Hud()
        self.screens = Screens()
        self.room = None
        self.round = None
        self.phase = MENU
        self.timer = 0.0
        self.note_timer = 0.0
        self.focus = None
        self.order = cases.shuffled_case_order()
        self.case_number = 0
        self.total_score = 0
        self.selected = set()
        self.pending_suspect = None
        self.message = ""
        self.fading = False
        self.black = Entity(parent=camera.ui, model="quad", scale=(3, 2), color=Color(0, 0, 0, 1), z=-5, enabled=False)
        self.black_text = Text("The lights go out...", parent=camera.ui, origin=(0, 0), scale=2, z=-6,
                               color=C_TEXT, enabled=False)
        self.go_menu()

    # ======================================================== phase changes
    def _freeze_player(self):
        self.player.enabled = False
        mouse.locked = False
        mouse.visible = True

    def _unfreeze_player(self):
        self.player.enabled = True
        mouse.locked = True

    def go_menu(self):
        self.phase = MENU
        self._freeze_player()
        self.hud.show(False)
        if self.room:
            self.room.destroy()
            self.room = None
        self.screens.menu(self.start_game, self.go_help, application.quit, self.total_score)

    def go_help(self):
        self.phase = HELP
        self.screens.help(self.go_menu)

    def start_game(self):
        self.go_briefing()

    def go_briefing(self):
        self.phase = BRIEFING
        self._freeze_player()
        if self.case_number and self.case_number % len(self.order) == 0:
            self.order = cases.shuffled_case_order()
        case = self.order[self.case_number % len(self.order)]
        self.case_number += 1
        self.round = cases.make_round(case)
        if self.room:
            self.room.destroy()
        self.room = Room(case["room"])
        self.selected = set()
        self.message = ""
        self.screens.briefing(self.round, self.room.name, self.start_inspect, self.case_number)

    def start_inspect(self):
        self.phase = INSPECT
        self.screens.clear()
        reset_player(self.player)
        self._unfreeze_player()
        self.timer = config.INSPECT_SECONDS
        self.hud.show(True)
        self.hud.set_case_file(self.round)
        self.hud.case_panel.enabled = False
        self.hud.set_phase("MEMORISE THE ROOM", f"Case {self.case_number}: {self.round['case']['title']}")
        self.hud.set_hint("WASD move   Mouse look   E examine   Tab case file")
        self.hud.set_note("")

    def start_blackout(self):
        self.phase = BLACKOUT
        self._freeze_player()
        self.hud.show(False)
        self.black.color = Color(0, 0, 0, 1)
        self.black.enabled = True
        self.black_text.enabled = True
        self.timer = config.BLACKOUT_SECONDS
        self.fading = False
        self.room.apply_changes(self.round["changes"])   # changes happen in the dark

    def start_changed(self):
        self.phase = CHANGED
        reset_player(self.player)
        self._unfreeze_player()
        self.timer = config.CHANGED_SECONDS
        self.hud.show(True)
        self.hud.case_panel.enabled = False
        self.hud.set_phase("WHAT CHANGED?", f"{len(self.round['changes'])} things were altered")
        self.hud.set_hint("Walk around and compare   E examine   Tab case file   Enter ready to answer")
        self.hud.set_note("")

    def start_checklist(self, message=""):
        self.phase = CHECKLIST
        self._freeze_player()
        self.hud.show(False)
        self.message = message
        self._draw_checklist()

    def _draw_checklist(self):
        objs = [(o["id"], o["name"]) for o in LAYOUTS[self.round["case"]["room"]]["objects"]]
        self.screens.checklist(objs, self.selected, self.toggle_object, self.submit_checklist, self.message)

    def toggle_object(self, oid):
        self.selected ^= {oid}
        self.message = ""
        self._draw_checklist()

    def submit_checklist(self):
        if not self.selected:
            self.message = "Pick at least one object first."
            self._draw_checklist()
            return
        self.phase = REVEAL
        changed = {c["obj"]: c for c in self.round["changes"]}
        name = lambda oid: self.room.specs[oid]["name"]
        self.found = [oid for oid in changed if oid in self.selected]
        self.missed = [oid for oid in changed if oid not in self.selected]
        self.wrong = [oid for oid in self.selected if oid not in changed]
        notes = [changed[oid]["clue"] for oid in self.found]
        self.notes = notes
        self.screens.reveal(
            [f"{name(o)} {CHANGE_WORDS[changed[o]['type']]}" for o in self.found],
            [name(o) for o in self.missed],
            [name(o) for o in self.wrong],
            notes, self.start_deduction)

    def start_deduction(self):
        self.phase = DEDUCTION
        self.screens.deduction(self.round, self.notes, self.ask_confirm)

    def ask_confirm(self, name):
        self.pending_suspect = name
        self.phase = CONFIRM
        self.confirm_box = self.screens.confirm(name, self.final_answer, self.cancel_confirm)

    def cancel_confirm(self):
        destroy(self.confirm_box)
        self.phase = DEDUCTION

    def final_answer(self):
        destroy(self.confirm_box)
        self.phase = RESULT
        case = self.round["case"]
        right = self.pending_suspect == case["culprit"]
        gained = (len(self.found) * config.POINTS_CORRECT_CHANGE
                  + len(self.wrong) * config.POINTS_WRONG_PICK
                  + (config.POINTS_CORRECT_SUSPECT if right else 0))
        self.total_score = max(0, self.total_score + gained)
        breakdown = [
            f"Changes found: {len(self.found)} x {config.POINTS_CORRECT_CHANGE} = {len(self.found) * config.POINTS_CORRECT_CHANGE}",
            f"Wrong guesses: {len(self.wrong)} x {abs(config.POINTS_WRONG_PICK)} = -{len(self.wrong) * abs(config.POINTS_WRONG_PICK)}",
            f"Right suspect: {config.POINTS_CORRECT_SUSPECT if right else 0}",
            f"This case: {gained}",
        ]
        all_clues = [f"{self.room.specs[c['obj']]['name']}: {c['clue']}" + ("" if c["reveals"] else "  (red herring, no link to the culprit)")
                     for c in self.round["changes"]]
        self.screens.result(right, case["culprit"], cases.explain_solution(case, self.round["changes"]),
                            all_clues, breakdown, self.total_score, self.go_briefing, self.go_menu)

    # =============================================================== update
    def update(self):
        if self.phase in (INSPECT, CHANGED):
            keep_inside(self.player)
            self._update_focus()
            self.timer -= time.dt
            self.hud.set_timer(self.timer)
            if self.note_timer > 0:
                self.note_timer -= time.dt
                if self.note_timer <= 0:
                    self.hud.set_note("")
            if self.timer <= 0:
                if self.phase == INSPECT:
                    self.start_blackout()
                else:
                    self.start_checklist()
        elif self.phase == BLACKOUT:
            self.timer -= time.dt
            if self.timer <= 0.8 and not self.fading:
                self.fading = True
                self.black_text.enabled = False
                self.black.animate_color(Color(0, 0, 0, 0), duration=0.8)
            if self.timer <= 0:
                self.black.enabled = False
                self.start_changed()

    def _update_focus(self):
        hit = raycast(camera.world_position, camera.forward, distance=config.INTERACT_DISTANCE,
                      ignore=[self.player], debug=False)
        ent = hit.entity if hit.hit else None
        self.focus = ent.obj_id if ent is not None and hasattr(ent, "obj_id") else None
        if self.focus:
            self.hud.set_prompt(f"[E] Examine: {self.room.specs[self.focus]['name']}")
        else:
            self.hud.set_prompt("")

    # ================================================================ input
    def input(self, key):
        if key == "escape":
            return self._escape()
        enter = key in ("enter", "return")
        if self.phase == MENU:
            if enter:
                self.start_game()
            elif key == "h":
                self.go_help()
        elif self.phase == HELP and (enter or key == "h"):
            self.go_menu()
        elif self.phase == BRIEFING and enter:
            self.start_inspect()
        elif self.phase in (INSPECT, CHANGED):
            if key == "e" and self.focus:
                spec = self.room.specs[self.focus]
                self.hud.set_note(f"{spec['name']}: {spec['desc']}")
                self.note_timer = 5
            elif key == "tab":
                self.hud.toggle_case_file()
            elif key == "enter" and self.phase == CHANGED:
                self.start_checklist()
        elif self.phase == CHECKLIST and enter:
            self.submit_checklist()
        elif self.phase == REVEAL and enter:
            self.start_deduction()
        elif self.phase == DEDUCTION and key in ("1", "2", "3", "4"):
            idx = int(key) - 1
            if idx < len(self.round["suspects"]):
                self.ask_confirm(self.round["suspects"][idx]["name"])
        elif self.phase == CONFIRM:
            if key == "y":
                self.final_answer()
            elif key == "n":
                self.cancel_confirm()
        elif self.phase == RESULT:
            if enter:
                self.go_briefing()
            elif key == "m":
                self.go_menu()

    def _escape(self):
        if self.phase == MENU:
            application.quit()
        elif self.phase == HELP:
            self.go_menu()
        elif self.phase == CONFIRM:
            self.cancel_confirm()
        elif self.phase in (INSPECT, CHANGED, BRIEFING, CHECKLIST, REVEAL, DEDUCTION, RESULT):
            self.go_menu()
