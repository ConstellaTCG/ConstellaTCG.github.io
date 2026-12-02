"""Remplace les écrans de démarrage Capacitor par un fond étoilé sombre avec le logo du jeu."""
import sys, glob
from PIL import Image
logo = Image.open(sys.argv[2]).convert('RGBA')
for p in glob.glob(sys.argv[1] + '/**/splash.png', recursive=True):
    w, h = Image.open(p).size
    bg = Image.new('RGBA', (w, h), (15, 18, 48, 255))
    lw = int(min(w, h) * 0.62); lh = int(logo.height * lw / logo.width)
    l = logo.resize((lw, lh), Image.LANCZOS)
    bg.alpha_composite(l, ((w - lw) // 2, (h - lh) // 2))
    bg.convert('RGB').save(p)
    print('splash', p, w, h)
