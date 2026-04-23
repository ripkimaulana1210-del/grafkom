"""core/lighting.py — Sun lighting yang berubah sesuai musim."""
import math
from OpenGL.GL import *


def setup_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_LIGHT1)   # ambient fill light

    # Fill light (dari bawah, lembut)
    glLightfv(GL_LIGHT1, GL_POSITION, [0, -5, 0, 1])
    glLightfv(GL_LIGHT1, GL_AMBIENT,  [0.08, 0.08, 0.10, 1])
    glLightfv(GL_LIGHT1, GL_DIFFUSE,  [0.0,  0.0,  0.0,  1])


# Warna cahaya matahari per musim
_SUN_COLOR = {
    "spring": ([1.0, 0.95, 0.90, 1.0], [0.35, 0.30, 0.28, 1.0]),  # hangat soft
    "summer": ([1.0, 0.98, 0.85, 1.0], [0.30, 0.28, 0.20, 1.0]),  # terang panas
    "autumn": ([1.0, 0.80, 0.50, 1.0], [0.30, 0.22, 0.12, 1.0]),  # oranye keemasan
    "winter": ([0.85, 0.90, 1.00, 1.0], [0.25, 0.28, 0.35, 1.0]), # dingin kebiru-an
}


def update_sun(angle_deg: float, season: str):
    rad = math.radians(angle_deg)
    x = math.cos(rad) * 40
    y = max(2.0, math.sin(rad) * 40)
    z = 15.0
    glLightfv(GL_LIGHT0, GL_POSITION, [x, y, z, 1.0])

    diff, amb = _SUN_COLOR.get(season, _SUN_COLOR["spring"])
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  diff)
    glLightfv(GL_LIGHT0, GL_AMBIENT,  amb)
    glLightfv(GL_LIGHT0, GL_SPECULAR, [0.3, 0.3, 0.3, 1.0])
