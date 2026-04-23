"""core/particles.py — Partikel realistis per musim Jepang."""
import random, math
from OpenGL.GL import *


class _P:
    __slots__ = ("x","y","z","vx","vy","vz","ang","spin","size")
    def __init__(self):
        self.reset()
    def reset(self):
        self.x    = random.uniform(-20, 20)
        self.y    = random.uniform(2, 14)
        self.z    = random.uniform(-20, 20)
        self.vx   = random.uniform(-0.5, 0.5)
        self.vy   = random.uniform(0.8, 2.0)
        self.vz   = random.uniform(-0.3, 0.3)
        self.ang  = random.uniform(0, 360)
        self.spin = random.uniform(-120, 120)
        self.size = random.uniform(2.5, 5.5)


class ParticleSystem:
    def __init__(self, n=400):
        self.pool = [_P() for _ in range(n)]

    def update(self, season, dt):
        for p in self.pool:
            if season == "winter":
                # Salju: jatuh pelan, berayun
                p.y  -= p.vy * dt * 0.9
                p.x  += math.sin(p.ang * 0.02) * dt * 0.4
                p.ang += 30 * dt
            elif season == "spring":
                # Kelopak sakura: melayang berputar
                p.y  -= p.vy * dt * 0.5
                p.x  += math.cos(p.ang * 0.015) * dt * 0.8
                p.ang += p.spin * dt
            elif season == "autumn":
                # Daun merah: jatuh berayun lebih cepat
                p.y  -= p.vy * dt * 0.7
                p.x  += math.sin(p.ang * 0.02 + p.y) * dt * 0.6
                p.ang += p.spin * dt * 0.8
            else:
                # Summer: firefly / cahaya kecil naik
                p.y  += p.vy * dt * 0.3
                p.x  += math.sin(p.ang * 0.03) * dt * 0.5
                p.ang += 50 * dt

            if p.y < -2 or p.y > 18:
                p.reset()

    def draw(self, season):
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        cfg = {
            "spring": ((1.0, 0.75, 0.80, 0.85), 5),
            "summer": ((0.8, 1.0,  0.50, 0.60), 4),   # kunang-kunang hijau
            "autumn": ((0.95, 0.40, 0.05, 0.88), 5),
            "winter": ((1.0, 1.0,  1.0,  0.80), 4),
        }
        color, sz = cfg.get(season, ((1,1,1,0.7), 4))

        glPointSize(sz)
        glColor4f(*color)
        glBegin(GL_POINTS)
        for p in self.pool:
            glVertex3f(p.x, p.y, p.z)
        glEnd()

        glDisable(GL_BLEND)
        glEnable(GL_LIGHTING)
