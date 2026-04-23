"""
=============================================================
  SAKURA GARDEN 3D - Visualisasi Taman Jepang Empat Musim
=============================================================
  Kontrol:
    W/A/S/D     - Gerak kamera
    Mouse       - Arah pandang
    1           - Musim Semi  (Haru  / Spring)
    2           - Musim Panas (Natsu / Summer)
    3           - Musim Gugur (Aki   / Autumn)
    4           - Musim Dingin(Fuyu  / Winter)
    ESC         - Keluar
=============================================================
"""

import sys
import pygame
from pygame.locals import *

# OpenGL import
from OpenGL.GL import *
from OpenGL.GLU import *

from core.camera   import Camera
from core.lighting import setup_lighting, update_sun
from core.particles import ParticleSystem
from scenes.world   import World
from scenes.seasons import SeasonManager
from ui.hud         import HUD


def main():
    pygame.init()
    W, H = 1000, 700
    pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
    screen = pygame.display.set_mode((W, H), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Sakura Garden 3D — Empat Musim Jepang")

    # ── OpenGL state ──────────────────────────────────────────
    glViewport(0, 0, W, H)
    glEnable(GL_DEPTH_TEST)
    glDepthFunc(GL_LEQUAL)
    glShadeModel(GL_SMOOTH)
    glEnable(GL_NORMALIZE)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    glHint(GL_PERSPECTIVE_CORRECTION_HINT, GL_NICEST)

    # ── Projection ────────────────────────────────────────────
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(55, W / H, 0.1, 300.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # ── Komponen ──────────────────────────────────────────────
    setup_lighting()
    camera   = Camera(x=0, y=2.5, z=14)
    seasons  = SeasonManager("spring")
    world    = World()
    particles = ParticleSystem(400)
    hud      = HUD(W, H)

    pygame.event.set_grab(True)
    pygame.mouse.set_visible(False)

    clock   = pygame.time.Clock()
    sun_ang = 60.0   # sudut matahari
    running = True

    while running:
        dt = clock.tick(60) / 1000.0
        sun_ang = (sun_ang + 3 * dt) % 360

        # ── Input ──────────────────────────────────────────
        dx, dy = pygame.mouse.get_rel()
        camera.rotate(dx, dy)

        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE: running = False
                if event.key == K_1: seasons.set("spring")
                if event.key == K_2: seasons.set("summer")
                if event.key == K_3: seasons.set("autumn")
                if event.key == K_4: seasons.set("winter")

        keys = pygame.key.get_pressed()
        camera.move(keys, dt)

        # ── Update ─────────────────────────────────────────
        particles.update(seasons.name, dt)
        update_sun(sun_ang, seasons.name)

        # ── Render ─────────────────────────────────────────
        sky = seasons.sky_color()
        glClearColor(*sky, 1.0)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        camera.apply()

        # Gambar dunia
        world.draw(seasons)
        particles.draw(seasons.name)

        # HUD overlay 2D
        hud.draw(seasons.name, int(clock.get_fps()))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
