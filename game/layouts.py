"""3D room layouts built only from cubes and spheres (no downloads needed).

Each object is a list of parts. A part is (model, (dx,dy,dz), (sx,sy,sz), (r,g,b)).
The offsets are relative to the object position on the floor, y=0 is the floor.
Positions are (x, z). The player starts at z = -5.5 and looks towards +z.
"""


def box(dx, dy, dz, sx, sy, sz, c):
    return ("cube", (dx, dy, dz), (sx, sy, sz), c)


def ball(dx, dy, dz, sx, sy, sz, c):
    return ("sphere", (dx, dy, dz), (sx, sy, sz), c)


def obj(oid, name, desc, pos, parts):
    return {"id": oid, "name": name, "desc": desc, "pos": pos, "parts": parts}


WOOD = (110, 70, 35)
DARK_WOOD = (85, 50, 25)

LAYOUTS = {
    # ------------------------------------------------------------------ study
    "study": {
        "name": "Lord Ashworth's Study",
        "floor": (92, 66, 45),
        "wall": (196, 178, 150),
        "objects": [
            obj("desk", "Oak desk", "A heavy oak desk with a green blotter.", (0, 2.5), [
                box(0, 0.85, 0, 2.4, 0.12, 1.2, WOOD),
                box(-1.0, 0.4, 0, 0.2, 0.8, 1.0, DARK_WOOD),
                box(1.0, 0.4, 0, 0.2, 0.8, 1.0, DARK_WOOD)]),
            obj("bookshelf", "Bookshelf", "A tall shelf. The top row is out of easy reach.", (-4, 6.6), [
                box(0, 1.6, 0, 3.2, 3.2, 0.6, DARK_WOOD),
                box(0, 2.6, -0.32, 2.8, 0.45, 0.05, (160, 40, 40)),
                box(0, 1.8, -0.32, 2.8, 0.45, 0.05, (40, 80, 150)),
                box(0, 1.0, -0.32, 2.8, 0.45, 0.05, (40, 120, 60))]),
            obj("globe", "Globe", "An old globe on a wooden stand.", (4, 3.5), [
                box(0, 0.35, 0, 0.5, 0.7, 0.5, DARK_WOOD),
                ball(0, 1.0, 0, 0.8, 0.8, 0.8, (40, 110, 170))]),
            obj("lamp", "Floor lamp", "A brass floor lamp with a warm yellow shade.", (-5.5, 0), [
                box(0, 0.9, 0, 0.1, 1.8, 0.1, (60, 60, 60)),
                ball(0, 1.9, 0, 0.7, 0.5, 0.7, (255, 220, 120))]),
            obj("stool", "Wooden stool", "A small wooden stool, usually kept by the window.", (5, -1), [
                box(0, 0.62, 0, 0.6, 0.1, 0.6, (150, 110, 60)),
                box(0, 0.3, 0, 0.35, 0.6, 0.35, (120, 85, 45))]),
            obj("armchair", "Armchair", "A deep red armchair facing the desk.", (-4, 1.5), [
                box(0, 0.3, 0, 1.2, 0.6, 1.2, (120, 30, 40)),
                box(0, 0.9, 0.5, 1.2, 0.9, 0.25, (120, 30, 40))]),
            obj("vase", "Blue vase", "A cheap blue vase from the market.", (2.5, -1.5), [
                ball(0, 0.4, 0, 0.5, 0.8, 0.5, (60, 130, 160)),
                box(0, 0.9, 0, 0.15, 0.2, 0.15, (60, 130, 160))]),
            obj("painting", "Golden painting", "A landscape in a gold frame hanging on the back wall.", (1.5, 6.85), [
                box(0, 2.4, 0, 2.0, 1.3, 0.1, (200, 170, 60)),
                box(0, 2.4, -0.06, 1.7, 1.0, 0.05, (60, 110, 90))]),
            obj("safe", "Wall safe", "A small iron safe. It is locked.", (5.5, 5.8), [
                box(0, 0.6, 0, 1.1, 1.2, 0.9, (50, 50, 55)),
                ball(0, 0.7, -0.47, 0.2, 0.2, 0.1, (220, 190, 60))]),
            obj("rug", "Red rug", "A clean red rug in the middle of the room.", (0, -0.5), [
                box(0, 0.03, 0, 4, 0.06, 2.6, (150, 40, 40))]),
            obj("curtain", "Green curtain", "A long green curtain next to the garden window.", (6.8, -1), [
                box(0, 1.6, 0, 0.12, 3.2, 2.4, (40, 90, 70))]),
        ],
    },
    # ----------------------------------------------------------------- dining
    "dining": {
        "name": "The Grand Dining Room",
        "floor": (70, 50, 40),
        "wall": (150, 60, 70),
        "objects": [
            obj("table", "Dining table", "A long table laid for four.", (0, 1), [
                box(0, 0.8, 0, 4.2, 0.12, 1.6, WOOD),
                box(-1.9, 0.4, -0.65, 0.15, 0.8, 0.15, DARK_WOOD),
                box(1.9, 0.4, -0.65, 0.15, 0.8, 0.15, DARK_WOOD),
                box(-1.9, 0.4, 0.65, 0.15, 0.8, 0.15, DARK_WOOD),
                box(1.9, 0.4, 0.65, 0.15, 0.8, 0.15, DARK_WOOD)]),
            obj("chair_head", "Head chair", "The chair at the head of the table.", (0, 3.2), [
                box(0, 0.45, 0, 0.7, 0.1, 0.7, (120, 30, 40)),
                box(0, 0.95, 0.3, 0.7, 0.9, 0.1, (120, 30, 40))]),
            obj("chair_foot", "Foot chair", "The chair at the far end of the table.", (0, -1.2), [
                box(0, 0.45, 0, 0.7, 0.1, 0.7, (120, 30, 40)),
                box(0, 0.95, -0.3, 0.7, 0.9, 0.1, (120, 30, 40))]),
            obj("wine_bottle", "Wine bottle", "A dark green bottle of red wine.", (0.5, 1), [
                box(0, 1.15, 0, 0.12, 0.55, 0.12, (30, 90, 40))]),
            obj("glass", "Wine glass", "Lord Ashworth's crystal wine glass.", (-0.8, 0.5), [
                box(0, 1.0, 0, 0.16, 0.25, 0.16, (220, 220, 245))]),
            obj("candelabra", "Candelabra", "A gold candelabra with three candles.", (-0.2, 1.3), [
                box(0, 1.1, 0, 0.1, 0.5, 0.1, (210, 170, 60)),
                ball(0, 1.45, 0, 0.22, 0.22, 0.22, (255, 200, 80))]),
            obj("sideboard", "Sideboard", "A dark sideboard full of plates.", (-5, 5.8), [
                box(0, 0.6, 0, 3, 1.2, 0.8, DARK_WOOD)]),
            obj("ashtray", "Ashtray", "A small silver ashtray. It is spotless.", (-1.4, 1.8), [
                box(0, 0.9, 0, 0.3, 0.06, 0.3, (170, 170, 175))]),
            obj("clock", "Mantel clock", "A round clock on a high mantel above the fireplace.", (3.5, 6.8), [
                box(0, 2.6, 0, 0.9, 0.9, 0.15, (60, 45, 30)),
                ball(0, 2.6, -0.1, 0.6, 0.6, 0.1, (240, 240, 230))]),
            obj("flowers", "Flower vase", "Pink roses in a small vase.", (1.5, 1.4), [
                ball(0, 1.1, 0, 0.35, 0.45, 0.35, (200, 90, 110))]),
            obj("cellar_door", "Cellar door", "A heavy wooden door to the wine cellar. It is locked.", (6.8, 3), [
                box(0, 1.1, 0, 0.15, 2.2, 1.2, (110, 70, 40))]),
        ],
    },
    # ---------------------------------------------------------------- gallery
    "gallery": {
        "name": "Northbridge Art Gallery",
        "floor": (170, 170, 175),
        "wall": (235, 235, 238),
        "objects": [
            obj("big_painting", "Large painting", "The star of the gallery, 'Sunset Over Water'.", (0, 6.85), [
                box(0, 2.3, 0, 3.4, 2.0, 0.12, (30, 30, 35)),
                box(0, 2.3, -0.07, 3.0, 1.6, 0.05, (190, 90, 60))]),
            obj("sculpture", "Gold sculpture", "A gold sphere on a white pedestal.", (-3.5, 2.5), [
                box(0, 0.6, 0, 0.9, 1.2, 0.9, (235, 235, 235)),
                ball(0, 1.5, 0, 0.7, 0.7, 0.7, (200, 160, 60))]),
            obj("bench", "Visitor bench", "A wooden bench in the middle of the hall.", (0, 0), [
                box(0, 0.4, 0, 2.2, 0.15, 0.7, (90, 60, 40)),
                box(0, 0.15, 0, 2.0, 0.3, 0.5, (60, 40, 25))]),
            obj("alarm_panel", "Alarm panel", "A wall alarm panel with a green light.", (-6.8, 4.5), [
                box(0, 1.5, 0, 0.12, 0.6, 0.5, (40, 40, 45)),
                ball(0.08, 1.6, 0, 0.1, 0.1, 0.1, (50, 200, 90))]),
            obj("rope", "Rope barrier", "Two brass posts joined by a red rope.", (3, 2), [
                box(-0.8, 0.4, 0, 0.08, 0.8, 0.08, (200, 170, 50)),
                box(0.8, 0.4, 0, 0.08, 0.8, 0.08, (200, 170, 50)),
                box(0, 0.65, 0, 1.6, 0.04, 0.04, (160, 30, 30))]),
            obj("bin", "Trash bin", "A small grey bin next to the exit.", (5.5, -1.5), [
                box(0, 0.3, 0, 0.5, 0.6, 0.5, (70, 80, 85))]),
            obj("mat", "Entrance mat", "A grey mat at the entrance.", (0, -4.2), [
                box(0, 0.02, 0, 2.4, 0.04, 1.2, (80, 80, 90))]),
            obj("case", "Display case", "A glass case holding a small gold coin.", (3.8, 4.2), [
                box(0, 0.5, 0, 1.2, 1.0, 0.8, (150, 200, 220)),
                ball(0, 1.15, 0, 0.3, 0.3, 0.3, (230, 200, 60))]),
            obj("plant", "Potted plant", "A leafy plant in a clay pot.", (-6, -2), [
                box(0, 0.3, 0, 0.6, 0.6, 0.6, (140, 80, 50)),
                ball(0, 1.0, 0, 0.9, 1.0, 0.9, (40, 130, 50))]),
            obj("small_painting", "Blue painting", "A small abstract painting in blue.", (-5, 6.85), [
                box(0, 2.0, 0, 1.2, 1.0, 0.1, (60, 60, 160))]),
        ],
    },
    # -------------------------------------------------------------------- lab
    "lab": {
        "name": "Helix Research Lab",
        "floor": (120, 125, 130),
        "wall": (215, 225, 230),
        "objects": [
            obj("workbench", "Workbench", "A steel workbench in the centre of the lab.", (0, 3), [
                box(0, 0.9, 0, 3.6, 0.12, 1.2, (190, 190, 195)),
                box(-1.6, 0.45, 0, 0.2, 0.9, 1.0, (120, 120, 125)),
                box(1.6, 0.45, 0, 0.2, 0.9, 1.0, (120, 120, 125))]),
            obj("microscope", "Microscope", "A black microscope facing the right-hand side of the bench.", (-1, 3), [
                box(0, 1.0, 0, 0.35, 0.1, 0.3, (30, 30, 35)),
                box(0, 1.3, 0, 0.1, 0.6, 0.1, (30, 30, 35))]),
            obj("fridge", "Sample fridge", "A locked fridge for chemical samples.", (-5.5, 5.8), [
                box(0, 1, 0, 1.1, 2.0, 0.9, (220, 225, 230))]),
            obj("whiteboard", "Whiteboard", "A whiteboard covered in formulas.", (2, 6.85), [
                box(0, 2.2, 0, 3.0, 1.5, 0.08, (245, 245, 245))]),
            obj("stool", "Lab stool", "A blue lab stool, normally next to the bench.", (3.5, -1), [
                box(0, 0.5, 0, 0.6, 0.1, 0.6, (40, 60, 120)),
                box(0, 0.25, 0, 0.1, 0.5, 0.1, (80, 80, 85))]),
            obj("chem_shelf", "Chemical shelf", "A very tall shelf. The top bottles are hard to reach.", (6.2, 3), [
                box(0, 1.4, 0, 0.6, 2.8, 2.4, (120, 125, 130)),
                ball(-0.3, 2.6, 0.4, 0.2, 0.3, 0.2, (220, 60, 60)),
                ball(-0.3, 2.6, -0.4, 0.2, 0.3, 0.2, (60, 120, 220))]),
            obj("beaker_rack", "Beaker rack", "A rack with clean beakers.", (-3.5, 0), [
                box(0, 0.45, 0, 1.4, 0.9, 0.6, (150, 150, 155)),
                ball(0, 1.0, 0, 0.3, 0.4, 0.3, (100, 200, 220))]),
            obj("glove_box", "Glove box", "A box of blue lab gloves on the bench.", (1.3, 3.3), [
                box(0, 1.05, 0, 0.35, 0.2, 0.2, (100, 170, 220))]),
            obj("card_reader", "Keycard reader", "A door reader with a red light. It logs every swipe.", (-6.8, 2), [
                box(0, 1.4, 0, 0.1, 0.35, 0.25, (50, 50, 55)),
                ball(0.07, 1.45, 0, 0.08, 0.08, 0.08, (230, 60, 60))]),
            obj("computer", "Computer desk", "A desk with an old monitor.", (-4.2, -3.2), [
                box(0, 0.4, 0, 1.6, 0.8, 0.8, (70, 70, 75)),
                box(0, 1.1, 0.1, 0.8, 0.5, 0.06, (20, 20, 25))]),
            obj("bin", "Waste bin", "A grey waste bin.", (5, -3.5), [
                box(0, 0.3, 0, 0.5, 0.6, 0.5, (60, 60, 65))]),
        ],
    },
}
