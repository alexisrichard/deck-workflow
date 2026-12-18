#!/usr/bin/env python3
"""Rend transparent le fond clair d'une illustration au trait, et la recadre sur son sujet.

    python3 outils/detourer.py source.png sortie.png

Pour un dessin au trait sur fond blanc ou blanc cassé. Ne convient pas à un objet plein, dont les gris
deviendraient transparents. Il faut Pillow : python3 -m pip install pillow
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')   # console Windows
try:
    from PIL import Image, ImageFilter
except ImportError:
    sys.exit('Pillow absent : python3 -m pip install pillow')


def main(src, sortie):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    # luminosité du fond, pixel par pixel : maximum local puis flou (corrige un fond irrégulier)
    p = im.resize((max(1, w // 8), max(1, h // 8)), Image.BILINEAR)
    fond = p.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)).resize((w, h), Image.BILINEAR)
    a, b = im.tobytes(), fond.tobytes()
    res = bytearray(w * h * 4)
    for i in range(w * h):
        n = [min(1.0, a[3 * i + c] / max(b[3 * i + c], 1)) for c in range(3)]   # le fond vaut 1
        al = 1 - min(n)
        if al < .06:
            continue
        for c in range(3):
            res[4 * i + c] = round(255 * min(1, max(0, (n[c] - 1) / al + 1)))
        res[4 * i + 3] = round(255 * (al * (al - .06) / .08 if al < .14 else al))
    out = Image.frombytes('RGBA', (w, h), bytes(res))
    boite = out.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox()
    if not boite:
        sys.exit('image vide après détourage : le fond est-il clair ?')
    g, t, d, b_ = boite
    out = out.crop((max(0, g - 12), max(0, t - 12), min(w, d + 12), min(h, b_ + 12)))
    out.save(sortie)
    print(sortie, out.size)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
