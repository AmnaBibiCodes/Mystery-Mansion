"""Builds the 3D room from a layout and applies the secret changes."""
from ursina import Entity, Vec3, BoxCollider, AmbientLight, DirectionalLight, color, Color

try:  # simple lighting gives the cubes some depth; fall back to flat colours if unavailable
    from ursina.shaders import basic_lighting_shader as SHADER
except Exception:  # pragma: no cover
    SHADER = None

from .layouts import LAYOUTS


def rgb(c):
    """Convert (0-255) tuples to an Ursina colour."""
    return Color(c[0] / 255, c[1] / 255, c[2] / 255, 1)


class Room:
    def __init__(self, room_id):
        layout = LAYOUTS[room_id]
        self.name = layout["name"]
        self.layout = layout
        self.entities = []          # scenery (floor, walls, lights)
        self.objects = {}           # id -> Entity
        self.specs = {}             # id -> layout dict
        self._home = {}             # id -> original position
        self._part_colors = {}      # (id, part index) -> original colour
        self._build_shell(layout)
        for spec in layout["objects"]:
            self._build_object(spec)

    # ------------------------------------------------------------------ build
    def _build_shell(self, layout):
        wall = rgb(layout["wall"])
        floor = rgb(layout["floor"])
        s = 14.8
        self.entities += [
            Entity(model="cube", scale=(s, 0.2, s), y=-0.1, color=floor, shader=SHADER),
            Entity(model="cube", scale=(s, 0.2, s), y=4.1, color=rgb((225, 225, 225))),
            Entity(model="cube", scale=(s, 4.4, 0.4), position=(0, 2, 7.2), color=wall, shader=SHADER),
            Entity(model="cube", scale=(s, 4.4, 0.4), position=(0, 2, -7.2), color=wall, shader=SHADER),
            Entity(model="cube", scale=(0.4, 4.4, s), position=(7.2, 2, 0), color=wall, shader=SHADER),
            Entity(model="cube", scale=(0.4, 4.4, s), position=(-7.2, 2, 0), color=wall, shader=SHADER),
        ]
        self.entities.append(AmbientLight(color=Color(0.62, 0.62, 0.66, 1)))
        sun = DirectionalLight(rotation=(55, 20, 0))
        sun.color = Color(0.75, 0.72, 0.65, 1)
        self.entities.append(sun)

    def _build_object(self, spec):
        x, z = spec["pos"]
        root = Entity(position=Vec3(x, 0, z))
        root.obj_id = spec["id"]
        lo = [99, 99, 99]
        hi = [-99, -99, -99]
        for i, (model, off, sc, col) in enumerate(spec["parts"]):
            Entity(parent=root, model=model, position=Vec3(*off), scale=Vec3(*sc), color=rgb(col), shader=SHADER)
            self._part_colors[(spec["id"], i)] = col
            for k in range(3):
                lo[k] = min(lo[k], off[k] - sc[k] / 2)
                hi[k] = max(hi[k], off[k] + sc[k] / 2)
        center = Vec3(*[(lo[k] + hi[k]) / 2 for k in range(3)])
        size = Vec3(*[hi[k] - lo[k] for k in range(3)])
        root.collider = BoxCollider(root, center=center, size=size)
        root.glow_height = hi[1]
        self.objects[spec["id"]] = root
        self.specs[spec["id"]] = spec
        self._home[spec["id"]] = root.position

    # ---------------------------------------------------------------- changes
    def apply_changes(self, changes):
        """Move, remove or recolour objects. Returns nothing, the room is mutated."""
        for ch in changes:
            ent = self.objects[ch["obj"]]
            kind = ch["type"]
            if kind == "moved":
                ent.position = Vec3(ch["to"][0], 0, ch["to"][1])
            elif kind == "removed":
                ent.enabled = False
            elif kind in ("replaced", "recolor"):
                parts = ent.children
                if kind == "replaced":
                    for p in parts:
                        p.color = rgb(ch["color"])
                else:
                    parts[ch["part"]].color = rgb(ch["color"])

    def reset(self):
        for oid, ent in self.objects.items():
            ent.enabled = True
            ent.position = self._home[oid]
            for i, p in enumerate(ent.children):
                p.color = rgb(self._part_colors[(oid, i)])

    # ---------------------------------------------------------------- cleanup
    def destroy(self):
        from ursina import destroy
        for e in self.entities:
            destroy(e)
        for e in self.objects.values():
            destroy(e)
        self.entities = []
        self.objects = {}
