# 🌸 Sakura Garden 3D — Taman Jepang Empat Musim

## Cara Install & Jalankan

```bash
# Pastikan versi numpy yang kompatibel
pip install "numpy>=1.24,<2.0"
pip install pygame PyOpenGL PyOpenGL_accelerate

# Jalankan
python main.py
```

## Kontrol
| Tombol | Fungsi |
|--------|--------|
| W A S D | Gerak |
| Mouse | Pandang |
| Q / E | Naik / Turun |
| 1 | Haru — Musim Semi (Sakura) |
| 2 | Natsu — Musim Panas (Hijau Lebat) |
| 3 | Aki — Musim Gugur (Momiji Merah) |
| 4 | Fuyu — Musim Dingin (Salju) |
| ESC | Keluar |

## Objek Scene
- 🌸 Pohon Sakura / Momiji (22 pohon prosedural)
- 🌊 Sungai animasi ripple memanjang
- 🌉 Jembatan kayu Jepang (Hashi)
- 🏯 Pagoda 5 tingkat
- ⛩️ Gerbang Torii merah
- 🪨 Batu taman (Ishi)
- 🏮 Lentera batu (Ishidoro) — menyala di musim dingin & gugur
- 🎋 Pagar bambu di tepi sungai
- ❄️ Salju di objek saat winter
- 🌫️ Fog effect saat musim dingin

## Struktur File
```
japan3d/
├── main.py
├── core/
│   ├── camera.py
│   ├── lighting.py
│   └── particles.py
├── scenes/
│   ├── world.py
│   └── seasons.py
└── ui/
    └── hud.py
```
