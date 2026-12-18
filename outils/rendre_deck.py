#!/usr/bin/env python3
"""Rend un deck HTML : une image PNG par slide, des planches de contrôle, un PDF, et les débordements.

    python3 outils/rendre_deck.py <deck.html> <dossier> [--pdf sortie.pdf] [--slides 3,5-7] [--v court]

Le deck doit lier systeme/slides.js. Le contrôle des débordements tourne à chaque rendu : il liste ce
qui sort de la slide, de sa zone ou de sa boîte. Il ne remplace pas l'œil : ouvrir chaque PNG.

Dépendance facultative : pdfunite ou pypdf, pour un PDF de plus de 8 slides.
Le PDF s'imprime par lots de 8 slides, car certaines versions de Chrome s'arrêtent à 8 pages.
"""
import argparse, html, json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from navigateur import adresse, lancer

L, H = 1680, 1050


def plages(txt, n):
    if not txt:
        return list(range(1, n + 1))
    out = []
    for p in txt.split(','):
        a, _, b = p.partition('-')
        out += range(int(a), int(b or a) + 1)
    return [i for i in out if 1 <= i <= n]


def assembler(parts, sortie):
    if len(parts) == 1:
        shutil.copy(parts[0], sortie)
    elif shutil.which('pdfunite'):
        subprocess.run(['pdfunite', *parts, sortie], check=True)
    else:
        try:
            from pypdf import PdfWriter
        except ImportError:
            sys.exit('PDF de plus de 8 slides : installer poppler (pdfunite) ou « pip install pypdf »')
        w = PdfWriter()
        for p in parts:
            w.append(p)
        w.write(sortie)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('deck'); ap.add_argument('dossier')
    ap.add_argument('--pdf'); ap.add_argument('--slides', help='par exemple 3,5-7'); ap.add_argument('--v', help='variante')
    a = ap.parse_args()
    deck, out = Path(a.deck), Path(a.dossier)
    if not deck.exists():
        sys.exit(f'deck introuvable : {deck}')
    out.mkdir(parents=True, exist_ok=True)

    dom = lancer('--window-size=1680,1050', '--dump-dom', adresse(deck, controle=1, v=a.v))
    m = re.search(r'<script type="application/json" id="controle">(.*?)</script>', dom, re.S)
    if not m:
        sys.exit("le contrôle des débordements n'a pas tourné : le deck lie-t-il la dernière version de slides.js ?")
    c = json.loads(html.unescape(m.group(1)))
    n, pb, absents = c['slides'], c['debordements'], c['absents']
    if not n:
        sys.exit('aucune slide (.frame)')

    nums = plages(a.slides, n)
    if not nums:
        sys.exit(f'--slides {a.slides} : aucune slide, le deck en a {n}')
    if not a.slides:   # les captures d'un rendu précédent plus long
        for old in out.glob('slide-*.png'):
            if re.fullmatch(r'slide-\d+\.png', old.name): old.unlink()
    def capture(i):
        p = out / f'slide-{i:02d}.png'
        p.unlink(missing_ok=True)
        lancer(f'--window-size={L},{H}', f'--screenshot={p.resolve()}', adresse(deck, only=i, v=a.v))
        if not p.exists():
            raise RuntimeError(f'capture ratée : slide {i}')

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(capture, nums))
    print(f'{n} slides, {len(nums)} PNG dans {out}')

    # planches de contrôle : 6 slides par image, montées par le navigateur lui-même
    for old in out.glob('planche-*'):
        if re.fullmatch(r'planche-\d\d\.(png|html)', old.name): old.unlink()
    lots = [nums[s:s + 6] for s in range(0, len(nums), 6)]
    def planche(k):
        page, img = out / f'planche-{k + 1:02d}.html', out / f'planche-{k + 1:02d}.png'
        page.write_text('<style>body{margin:0;padding:4px;background:#C9CEDC;display:grid;grid-template-columns:1fr 1fr;gap:8px}img{width:100%;display:block}</style>'
                        + ''.join(f'<img src="slide-{i:02d}.png">' for i in lots[k]), encoding='utf-8')
        lancer(f'--window-size={L},{532 * ((len(lots[k]) + 1) // 2)}', f'--screenshot={img.resolve()}', adresse(page))
        page.unlink()
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(planche, range(len(lots))))
    print(f'{len(lots)} planche(s) de contrôle')

    if a.pdf:
        Path(a.pdf).parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            parts = []
            for s in range(1, n + 1, 8):
                p = Path(tmp) / f'lot-{s:03d}.pdf'
                lancer('--no-pdf-header-footer', f'--print-to-pdf={p}', adresse(deck, range=f'{s}-{min(s + 7, n)}', v=a.v))
                if not p.exists():
                    sys.exit(f'PDF raté : slides {s} et suivantes')
                parts.append(str(p))
            assembler(parts, a.pdf)
        pages = len(re.findall(rb'/Type\s*/Page[^s]', Path(a.pdf).read_bytes()))
        print(f'PDF {a.pdf}' + (f' : {pages} pages' if pages else '') + ('' if pages in (0, n) else f'  <-- {n} attendues'))

    print(f'débordements : {len(pb)}')
    for x in pb:
        print(f"  slide {x['slide']:02d} · {x['probleme']} de {x['px']} px · {x['element']} · « {x['texte']} »")
    for x in absents:
        print(f'FICHIER NON CHARGÉ : {x}')
    sys.exit(2 if pb or absents else 0)


if __name__ == '__main__':
    main()
