"""scenes/seasons.py — Data visual tiap musim Jepang."""


_DATA = {
    "spring": {
        "sky":    (0.72, 0.88, 0.98),
        "ground": (0.55, 0.75, 0.38),   # rumput hijau segar
        "leaf":   (1.00, 0.72, 0.80),   # sakura pink
        "water":  (0.45, 0.72, 0.90),
        "bark":   (0.50, 0.30, 0.18),
        "label":  "春  Haru — Musim Semi",
        "fog":    False,
    },
    "summer": {
        "sky":    (0.30, 0.65, 0.95),
        "ground": (0.18, 0.58, 0.12),   # hijau tua lebat
        "leaf":   (0.08, 0.50, 0.08),
        "water":  (0.20, 0.55, 0.85),
        "bark":   (0.40, 0.26, 0.14),
        "label":  "夏  Natsu — Musim Panas",
        "fog":    False,
    },
    "autumn": {
        "sky":    (0.90, 0.65, 0.30),
        "ground": (0.52, 0.38, 0.18),   # tanah cokelat
        "leaf":   (0.92, 0.36, 0.05),   # merah momiji
        "water":  (0.50, 0.62, 0.72),
        "bark":   (0.38, 0.22, 0.10),
        "label":  "秋  Aki — Musim Gugur",
        "fog":    False,
    },
    "winter": {
        "sky":    (0.70, 0.80, 0.92),
        "ground": (0.92, 0.95, 1.00),   # salju putih
        "leaf":   (0.88, 0.93, 1.00),   # ranting bersalju
        "water":  (0.60, 0.75, 0.88),
        "bark":   (0.45, 0.42, 0.50),
        "label":  "冬  Fuyu — Musim Dingin",
        "fog":    True,
    },
}


class SeasonManager:
    def __init__(self, initial="spring"):
        self.name = initial

    def set(self, s):
        if s in _DATA:
            self.name = s

    def sky_color(self):   return _DATA[self.name]["sky"]
    def ground(self):      return _DATA[self.name]["ground"]
    def leaf(self):        return _DATA[self.name]["leaf"]
    def water(self):       return _DATA[self.name]["water"]
    def bark(self):        return _DATA[self.name]["bark"]
    def label(self):       return _DATA[self.name]["label"]
    def has_fog(self):     return _DATA[self.name]["fog"]
