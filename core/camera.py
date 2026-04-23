"""core/camera.py — First-person camera WASD + mouse."""
import math
from OpenGL.GL import *
from pygame.locals import K_w, K_s, K_a, K_d, K_q, K_e


class Camera:
    def __init__(self, x=0.0, y=2.5, z=14.0):
        self.x, self.y, self.z = x, y, z
        self.yaw   =  0.0
        self.pitch =  0.0
        self.speed = 5.0
        self.sens  = 0.13

    def rotate(self, dx, dy):
        self.yaw   += dx * self.sens
        self.pitch -= dy * self.sens
        self.pitch  = max(-80.0, min(80.0, self.pitch))

    def move(self, keys, dt):
        r   = math.radians(self.yaw)
        fwd = ( math.sin(r), 0, -math.cos(r))
        rgt = ( math.cos(r), 0,  math.sin(r))
        d   = self.speed * dt
        if keys[K_w]: self.x += fwd[0]*d; self.z += fwd[2]*d
        if keys[K_s]: self.x -= fwd[0]*d; self.z -= fwd[2]*d
        if keys[K_a]: self.x -= rgt[0]*d; self.z -= rgt[2]*d
        if keys[K_d]: self.x += rgt[0]*d; self.z += rgt[2]*d
        if keys[K_e]: self.y += d
        if keys[K_q]: self.y -= d

    def apply(self):
        glRotatef(self.pitch, 1, 0, 0)
        glRotatef(self.yaw,   0, 1, 0)
        glTranslatef(-self.x, -self.y, -self.z)
