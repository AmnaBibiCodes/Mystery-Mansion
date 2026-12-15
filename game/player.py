"""First-person player: WASD to move, mouse to look."""
from ursina import Vec3, clamp
from ursina.prefabs.first_person_controller import FirstPersonController

from . import config


def make_player():
    p = FirstPersonController(position=Vec3(*config.START_POSITION), gravity=0, speed=config.PLAYER_SPEED)
    p.mouse_sensitivity = (60, 60)
    p.enabled = False
    return p


def reset_player(p):
    p.position = Vec3(*config.START_POSITION)
    p.rotation_y = 0
    p.camera_pivot.rotation_x = 0


def keep_inside(p):
    lim = config.PLAYER_LIMIT
    p.x = clamp(p.x, -lim, lim)
    p.z = clamp(p.z, -lim, lim)
    p.y = 0
