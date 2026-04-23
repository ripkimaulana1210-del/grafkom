"""
ui/hud.py
---------
HUD 2D overlay tanpa glGenTextures (hindari bug numpy/PyOpenGL).
Teks dirender via pygame surface → pixel array → glDrawPixels.
"""

import pygame
from OpenGL.GL import *


class HUD:
    def __init__(self, W: int, H: int):
        self.W = W
        self.H = H
        pygame.font.init()
        try:
            self.f_big   = pygame.font.SysFont("Yu Gothic,Meiryo,Arial", 26, bold=True)
            self.f_small = pygame.font.SysFont("Yu Gothic,Meiryo,Arial", 17)
        except Exception:
            self.f_big   = pygame.font.SysFont(None, 30, bold=True)
            self.f_small = pygame.font.SysFont(None, 20)

        self._season_col = {
            "spring": (240, 160, 190),
            "summer": ( 80, 200, 255),
            "autumn": (255, 160,  40),
            "winter": (200, 230, 255),
        }

    # ──────────────────────────────────────────────────────────
    def draw(self, season: str, fps: int):
        labels = {
            "spring": "1  Haru / Musim Semi",
            "summer": "2  Natsu / Musim Panas",
            "autumn": "3  Aki / Musim Gugur",
            "winter": "4  Fuyu / Musim Dingin",
        }
        col  = self._season_col.get(season, (255,255,255))
        text = labels.get(season, season)

        items = [
            (text,       20, self.H - 40, self.f_big,   col),
            (f"FPS: {fps}", self.W-100, self.H-28, self.f_small, (200,200,200)),
            ("W/A/S/D  Gerak",   20, 20, self.f_small, (210,210,210)),
            ("Mouse    Pandang", 20, 40, self.f_small, (210,210,210)),
            ("Q / E    Naik/Turun", 20, 60, self.f_small, (210,210,210)),
            ("1-4      Ganti Musim", 20, 80, self.f_small, (210,210,210)),
            ("ESC      Keluar",  20,100, self.f_small, (210,210,210)),
        ]

        self._enter_2d()
        for (txt, x, y, font, color) in items:
            self._blit(txt, x, y, font, color)
        self._exit_2d()

    # ──────────────────────────────────────────────────────────
    def _blit(self, text, x, y, font, color):
        """Render teks via glDrawPixels (tidak pakai glGenTextures)."""
        try:
            surf = font.render(text, True, color)
        except Exception:
            return

        w, h = surf.get_size()
        # Flip vertikal karena OpenGL Y dari bawah
        surf_flip = pygame.transform.flip(surf, False, True)
        data = pygame.image.tostring(surf_flip, "RGBA")

        glWindowPos2i(x, y)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glDrawPixels(w, h, GL_RGBA, GL_UNSIGNED_BYTE, data)
        glDisable(GL_BLEND)

    # ──────────────────────────────────────────────────────────
    def _enter_2d(self):
        glDisable(GL_DEPTH_TEST)
        glDisable(GL_LIGHTING)

    def _exit_2d(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
