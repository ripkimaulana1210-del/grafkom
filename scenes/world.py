"""
scenes/world.py
---------------
Taman Jepang lengkap:
  - Tanah + rumput
  - Sungai (river) memanjang dengan efek ripple
  - Jembatan kayu (hashi) di atas sungai
  - Pohon sakura / momiji (berbeda tiap musim)
  - Pagoda 5 tingkat
  - Gerbang Torii
  - Batu taman (ishi)
  - Lentera batu (ishidoro)
  - Pagar bambu
  - Salju di objek (winter)
"""

import random, math
from OpenGL.GL import *
from OpenGL.GLU import *


# ── Seed tetap agar posisi konsisten ─────────────────────────
random.seed(7)

# Posisi pohon (dihindari area sungai x=-3..3 dan pagoda z>6)
_TREES = []
while len(_TREES) < 22:
    x = random.uniform(-18, 18)
    z = random.uniform(-18, 14)
    if -3.5 < x < 3.5:    continue   # hindari sungai
    if x > 4 and z > 5:   continue   # hindari pagoda
    s = random.uniform(0.7, 1.5)
    _TREES.append((x, z, s))

# Posisi batu taman
_ROCKS = [(random.uniform(-14,14), random.uniform(-14,12),
           random.uniform(0.2, 0.55)) for _ in range(18)]

# Posisi lentera
_LANTERNS = [(-6,-8),(6,-8),(-6,2),(6,2),(-2,10),(2,10)]

# River time (animasi air)
_river_t = 0.0


class World:
    def __init__(self):
        self.q    = gluNewQuadric()
        self._t   = 0.0
        gluQuadricNormals(self.q, GLU_SMOOTH)

    def update(self, dt):
        self._t += dt

    def draw(self, seasons):
        s = seasons
        gc = s.ground()
        lc = s.leaf()
        wc = s.water()
        bc = s.bark()

        # Fog winter
        if s.has_fog():
            glEnable(GL_FOG)
            glFogi(GL_FOG_MODE, GL_LINEAR)
            glFogfv(GL_FOG_COLOR, [*s.sky_color(), 1.0])
            glFogf(GL_FOG_START, 15.0)
            glFogf(GL_FOG_END,   60.0)
        else:
            glDisable(GL_FOG)

        self._ground(gc, s.name)
        self._river(wc, self._t)
        self._bridge()
        self._pagoda(s.name)
        self._torii()
        for (x,z,sc) in _TREES:
            self._tree(x, z, sc, lc, bc, s.name)
        self._rocks(s.name)
        self._lanterns(s.name)
        self._bamboo_fence()

    # ═══════════════════════════════════════════════════════════
    #  TANAH
    # ═══════════════════════════════════════════════════════════
    def _ground(self, color, season):
        # Bidang utama
        glColor3fv(color)
        glNormal3f(0, 1, 0)
        glBegin(GL_QUADS)
        glVertex3f(-40, -1, -40)
        glVertex3f( 40, -1, -40)
        glVertex3f( 40, -1,  40)
        glVertex3f(-40, -1,  40)
        glEnd()

        # Salju ekstra di winter (lapisan putih tipis)
        if season == "winter":
            glColor3f(0.96, 0.98, 1.0)
            glNormal3f(0,1,0)
            glBegin(GL_QUADS)
            for strip in [(-40,-1.001,-40,40,-1.001,40)]:
                pass
            # overlay sedikit di atas tanah (depan layar)
            glVertex3f(-40,-0.999,-40); glVertex3f(40,-0.999,-40)
            glVertex3f(40,-0.999,40);   glVertex3f(-40,-0.999,40)
            glEnd()

    # ═══════════════════════════════════════════════════════════
    #  SUNGAI
    # ═══════════════════════════════════════════════════════════
    def _river(self, color, t):
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        # Gambar sungai sebagai strip panjang dengan ripple
        glBegin(GL_TRIANGLE_STRIP)
        steps = 60
        for i in range(steps + 1):
            frac = i / steps
            z    = -20 + frac * 40   # z dari -20 ke 20

            # Ripple: y naik-turun sedikit
            ripple = math.sin(frac * 8 * math.pi + t * 2) * 0.05

            # Warna air bervariasi (lebih terang di tengah)
            alpha = 0.82 + 0.12 * math.sin(frac * 5 + t)
            glColor4f(color[0], color[1], color[2], alpha)

            glVertex3f(-2.8, -0.85 + ripple, z)
            glVertex3f( 2.8, -0.85 + ripple, z)

        glEnd()

        # Highlight / refleksi putih tipis di atas air
        glColor4f(1, 1, 1, 0.15)
        glBegin(GL_TRIANGLE_STRIP)
        for i in range(steps + 1):
            frac = i / steps
            z    = -20 + frac * 40
            hl   = math.sin(frac * 12 * math.pi + t * 3) * 0.5 + 0.5
            glColor4f(1, 1, 1, 0.05 + hl * 0.12)
            glVertex3f(-1.2, -0.84, z)
            glVertex3f( 1.2, -0.84, z)
        glEnd()

        glDisable(GL_BLEND)
        glEnable(GL_LIGHTING)

    # ═══════════════════════════════════════════════════════════
    #  JEMBATAN KAYU (HASHI)
    # ═══════════════════════════════════════════════════════════
    def _bridge(self):
        # Lantai jembatan
        glColor3f(0.55, 0.38, 0.22)
        glNormal3f(0, 1, 0)
        glPushMatrix()
        glTranslatef(0, -0.78, 0)
        glScalef(3.2, 0.12, 2.5)
        _cube()
        glPopMatrix()

        # Tiang-tiang penyangga (4 buah)
        glColor3f(0.42, 0.28, 0.15)
        for px in (-1.4, 1.4):
            for pz in (-0.9, 0.9):
                glPushMatrix()
                glTranslatef(px, -1, pz)
                glScalef(0.12, 0.3, 0.12)
                _cube()
                glPopMatrix()

        # Pagar samping jembatan (kiri & kanan)
        for side in (-1.55, 1.55):
            # balok horizontal atas
            glColor3f(0.60, 0.42, 0.25)
            glPushMatrix()
            glTranslatef(side, -0.55, 0)
            glScalef(0.06, 0.06, 1.2)
            _cube()
            glPopMatrix()
            # tiang vertikal kecil
            for pz in (-1.0, -0.3, 0.4, 1.1):
                glPushMatrix()
                glTranslatef(side, -0.70, pz)
                glScalef(0.05, 0.22, 0.05)
                _cube()
                glPopMatrix()

    # ═══════════════════════════════════════════════════════════
    #  POHON SAKURA / MOMIJI
    # ═══════════════════════════════════════════════════════════
    def _tree(self, x, z, scale, leaf_color, bark_color, season):
        q = self.q
        h = 2.8 * scale

        # Batang utama
        glColor3fv(bark_color)
        glPushMatrix()
        glTranslatef(x, -1, z)
        glRotatef(-90, 1, 0, 0)
        gluCylinder(q, 0.22*scale, 0.14*scale, h, 8, 2)
        glPopMatrix()

        # Cabang kecil (2 cabang)
        for ang in (30, -40):
            glColor3fv(bark_color)
            glPushMatrix()
            glTranslatef(x, -1 + h*0.6, z)
            glRotatef(ang, 0, 0, 1)
            glRotatef(-90, 1, 0, 0)
            gluCylinder(q, 0.10*scale, 0.05*scale, h*0.45, 6, 1)
            glPopMatrix()

        # Mahkota daun (3 sphere berlapis)
        glColor3fv(leaf_color)
        crown_y = -1 + h + 0.8*scale
        for (dy, dr) in [(0, 1.0), (0.7*scale, 0.65), (-0.3*scale, 0.7)]:
            glPushMatrix()
            glTranslatef(x, crown_y + dy, z)
            gluSphere(q, dr*scale, 10, 10)
            glPopMatrix()

        # Salju di atas pohon (winter)
        if season == "winter":
            glColor3f(0.96, 0.98, 1.0)
            glPushMatrix()
            glTranslatef(x, crown_y + 0.6*scale, z)
            gluSphere(q, 0.55*scale, 8, 8)
            glPopMatrix()

    # ═══════════════════════════════════════════════════════════
    #  PAGODA 5 TINGKAT
    # ═══════════════════════════════════════════════════════════
    def _pagoda(self, season):
        cx, cz = 8, 10   # posisi pagoda
        y = -1.0

        roof_colors = {
            "spring": (0.70, 0.20, 0.22),
            "summer": (0.62, 0.18, 0.18),
            "autumn": (0.80, 0.30, 0.05),
            "winter": (0.60, 0.65, 0.72),
        }
        rc = roof_colors.get(season, (0.70, 0.20, 0.22))

        for level in range(5):
            scale_xy = 1.0 - level * 0.15
            h_body   = 0.7
            h_roof   = 0.5

            # Badan lantai
            glColor3f(0.80, 0.68, 0.48)
            glPushMatrix()
            glTranslatef(cx, y + h_body/2, cz)
            glScalef(scale_xy * 1.4, h_body/2, scale_xy * 1.4)
            _cube()
            glPopMatrix()

            # Atap melengkung (trapezoid layered)
            glColor3fv(rc)
            roof_w = scale_xy * 1.8
            glBegin(GL_QUADS)
            # depan
            glNormal3f(0, 0.7, 0.7)
            glVertex3f(cx-roof_w, y+h_body,      cz+roof_w)
            glVertex3f(cx+roof_w, y+h_body,      cz+roof_w)
            glVertex3f(cx+scale_xy*0.7, y+h_body+h_roof, cz+scale_xy*0.7)
            glVertex3f(cx-scale_xy*0.7, y+h_body+h_roof, cz+scale_xy*0.7)
            # belakang
            glNormal3f(0, 0.7, -0.7)
            glVertex3f(cx-roof_w, y+h_body,      cz-roof_w)
            glVertex3f(cx+roof_w, y+h_body,      cz-roof_w)
            glVertex3f(cx+scale_xy*0.7, y+h_body+h_roof, cz-scale_xy*0.7)
            glVertex3f(cx-scale_xy*0.7, y+h_body+h_roof, cz-scale_xy*0.7)
            # kiri
            glNormal3f(-0.7, 0.7, 0)
            glVertex3f(cx-roof_w, y+h_body,      cz-roof_w)
            glVertex3f(cx-roof_w, y+h_body,      cz+roof_w)
            glVertex3f(cx-scale_xy*0.7, y+h_body+h_roof, cz+scale_xy*0.7)
            glVertex3f(cx-scale_xy*0.7, y+h_body+h_roof, cz-scale_xy*0.7)
            # kanan
            glNormal3f(0.7, 0.7, 0)
            glVertex3f(cx+roof_w, y+h_body,      cz-roof_w)
            glVertex3f(cx+roof_w, y+h_body,      cz+roof_w)
            glVertex3f(cx+scale_xy*0.7, y+h_body+h_roof, cz+scale_xy*0.7)
            glVertex3f(cx+scale_xy*0.7, y+h_body+h_roof, cz-scale_xy*0.7)
            glEnd()

            y += h_body + h_roof

        # Tiang puncak (sorin)
        glColor3f(0.75, 0.65, 0.20)   # emas
        glPushMatrix()
        glTranslatef(cx, y, cz)
        glRotatef(-90, 1, 0, 0)
        self.q and gluCylinder(self.q, 0.06, 0.01, 1.5, 6, 1)
        glPopMatrix()

    # ═══════════════════════════════════════════════════════════
    #  GERBANG TORII
    # ═══════════════════════════════════════════════════════════
    def _torii(self):
        glColor3f(0.80, 0.15, 0.05)   # merah torii

        # Dua tiang vertikal
        for px in (-2.2, 2.2):
            glPushMatrix()
            glTranslatef(px, -1, -12)
            glScalef(0.22, 3.5, 0.22)
            _cube()
            glPopMatrix()

        # Balok atas utama (kasagi)
        glPushMatrix()
        glTranslatef(0, 2.9, -12)
        glScalef(2.8, 0.22, 0.22)
        _cube()
        glPopMatrix()

        # Balok bawah (nuki)
        glPushMatrix()
        glTranslatef(0, 1.8, -12)
        glScalef(2.2, 0.15, 0.18)
        _cube()
        glPopMatrix()

        # Ujung kasagi melengkung ke atas (simulasi dengan balok miring kecil)
        glColor3f(0.85, 0.18, 0.06)
        for side in (-1, 1):
            glPushMatrix()
            glTranslatef(side * 2.8, 3.1, -12)
            glRotatef(side * 12, 0, 0, 1)
            glScalef(0.4, 0.15, 0.20)
            _cube()
            glPopMatrix()

    # ═══════════════════════════════════════════════════════════
    #  BATU TAMAN
    # ═══════════════════════════════════════════════════════════
    def _rocks(self, season):
        snow = (season == "winter")
        for (x, z, r) in _ROCKS:
            glColor3f(0.48, 0.46, 0.50)
            glPushMatrix()
            glTranslatef(x, -1 + r*0.35, z)
            glScalef(1.0, 0.6, 0.85)
            gluSphere(self.q, r, 7, 6)
            glPopMatrix()

            if snow:
                glColor3f(0.95, 0.97, 1.0)
                glPushMatrix()
                glTranslatef(x, -1 + r*0.7 + r*0.25, z)
                glScalef(1.0, 0.3, 0.85)
                gluSphere(self.q, r*0.7, 6, 5)
                glPopMatrix()

    # ═══════════════════════════════════════════════════════════
    #  LENTERA BATU (ISHIDORO)
    # ═══════════════════════════════════════════════════════════
    def _lanterns(self, season):
        lit = (season == "winter" or season == "autumn")
        for (lx, lz) in _LANTERNS:
            self._draw_lantern(lx, lz, lit)

    def _draw_lantern(self, x, z, lit):
        # Alas
        glColor3f(0.55, 0.53, 0.56)
        glPushMatrix(); glTranslatef(x,-1,z); glScalef(0.3,0.1,0.3); _cube(); glPopMatrix()
        # Tiang
        glPushMatrix(); glTranslatef(x,-0.75,z); glScalef(0.1,0.65,0.1); _cube(); glPopMatrix()
        # Kotak lentera
        glColor3f(0.50, 0.48, 0.52)
        glPushMatrix(); glTranslatef(x,0.1,z); glScalef(0.22,0.22,0.22); _cube(); glPopMatrix()
        # Atap kecil
        glPushMatrix(); glTranslatef(x,0.42,z); glScalef(0.28,0.08,0.28); _cube(); glPopMatrix()

        # Cahaya (warm glow bila malam/musim dingin)
        if lit:
            glDisable(GL_LIGHTING)
            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
            glColor4f(1.0, 0.85, 0.45, 0.55)
            glPushMatrix()
            glTranslatef(x, 0.1, z)
            gluSphere(self.q, 0.18, 6, 6)
            glPopMatrix()
            glDisable(GL_BLEND)
            glEnable(GL_LIGHTING)

    # ═══════════════════════════════════════════════════════════
    #  PAGAR BAMBU
    # ═══════════════════════════════════════════════════════════
    def _bamboo_fence(self):
        glColor3f(0.62, 0.72, 0.38)
        # Pagar di sepanjang tepi sungai (kiri & kanan)
        for side in (-3.4, 3.4):
            for zi in range(-18, 18, 2):
                # Batang vertikal
                glPushMatrix()
                glTranslatef(side, -0.4, zi)
                glRotatef(-90, 1, 0, 0)
                gluCylinder(self.q, 0.08, 0.08, 1.4, 6, 1)
                glPopMatrix()
            # Balok horizontal atas
            glPushMatrix()
            glTranslatef(side, 0.55, 0)
            glScalef(0.06, 0.06, 18)
            _cube()
            glPopMatrix()


# ── Primitif: Unit Cube ──────────────────────────────────────
def _cube():
    verts = [
        # depan
        [(-1,1,1),(1,1,1),(1,-1,1),(-1,-1,1)],
        # belakang
        [(-1,1,-1),(1,1,-1),(1,-1,-1),(-1,-1,-1)],
        # kiri
        [(-1,1,-1),(-1,1,1),(-1,-1,1),(-1,-1,-1)],
        # kanan
        [(1,1,-1),(1,1,1),(1,-1,1),(1,-1,-1)],
        # atas
        [(-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)],
        # bawah
        [(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)],
    ]
    norms = [(0,0,1),(0,0,-1),(-1,0,0),(1,0,0),(0,1,0),(0,-1,0)]
    glBegin(GL_QUADS)
    for n, face in zip(norms, verts):
        glNormal3f(*n)
        for v in face:
            glVertex3f(*v)
    glEnd()
