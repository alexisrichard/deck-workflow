#!/usr/bin/env python3
"""Met un deck HTML et tout ce qu'il utilise (styles, script, polices, images) dans un seul fichier.

    python3 outils/embarquer.py decks/mon-deck/deck.html mon-deck.html

Le fichier produit s'ouvre partout, sans le dépôt. Ce qui n'a pas été trouvé est listé (code de sortie 1).
"""
import base64, mimetypes, re, sys, urllib.parse
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')   # console Windows

TYPES = {'.otf': 'font/otf', '.ttf': 'font/ttf', '.woff': 'font/woff', '.woff2': 'font/woff2', '.svg': 'image/svg+xml'}
absents, dehors = [], []
R = Path(__file__).resolve().parent.parent


racine = R


def donnees(p):
    t = TYPES.get(p.suffix.lower()) or mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
    return f'data:{t};base64,' + base64.b64encode(p.read_bytes()).decode()


def local(ref, base):
    if re.match(r'^(data:|https?:|//|#|mailto:)', ref):
        return None
    p = (base / urllib.parse.unquote(ref.split('#')[0].split('?')[0])).resolve()
    if not p.is_file():
        absents.append(ref)
        return None
    if not p.is_relative_to(R) and not p.is_relative_to(racine):   # un deck ne doit pas emporter un fichier d'ailleurs
        dehors.append(ref)
        return None
    return p


def feuille(css, base):
    """CSS avec ses @import et ses url() intégrés."""
    def imp(m):
        p = local(m.group(1), base)
        return feuille(p.read_text(encoding='utf-8'), p.parent) if p else m.group(0)
    def url(m):
        p = local(m.group(2), base)
        return f"url('{donnees(p)}')" if p else m.group(0)
    css = css.replace('@charset "UTF-8";', '')
    # les commentaires partent : ils contiennent des exemples de chemins
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'''@import\s+url\(['"]?([^'")]+)['"]?\)\s*;''', imp, css)
    return re.sub(r'''url\((['"]?)(?!data:)([^'")]+)\1\)''', url, css)


def main(src, sortie):
    global racine
    src = Path(src).resolve()
    racine = src.parent
    if Path(sortie).resolve() == src:
        sys.exit('la sortie est le deck lui-même : choisir un autre nom')
    base, t = src.parent, src.read_text(encoding='utf-8')
    t = re.sub(r'<style>(.*?)</style>', lambda m: f'<style>{feuille(m.group(1), base)}</style>', t, flags=re.S)
    t = re.sub(r'''style="([^"]*url\([^"]*)"''', lambda m: 'style="' + feuille(m.group(1), base) + '"', t)

    def lien(m):
        h = re.search(r'href="([^"]+)"', m.group(0))
        p = local(h.group(1), base) if h else None
        return f'<style>{feuille(p.read_text(encoding="utf-8"), p.parent)}</style>' if p else m.group(0)
    t = re.sub(r'<link\b[^>]*rel="stylesheet"[^>]*>', lien, t)

    def script(m):
        p = local(m.group(1), base)
        return '<script>' + p.read_text(encoding='utf-8').replace('</script', '<\\/script') + '</script>' if p else m.group(0)
    t = re.sub(r'<script src="([^"]+)"></script>', script, t)

    def image(m):
        p = local(m.group(3), base)
        return f'{m.group(1)}"{donnees(p)}"' if p else m.group(0)
    t = re.sub(r'''(<(?:img|source|video|image)\b[^>]*?\s(?:src|href|xlink:href|poster)=)(["'])(?!data:|#)(.*?)\2''', image, t, flags=re.S)
    if 'srcset=' in t:
        absents.append('srcset (non pris en charge, utiliser src)')
    Path(sortie).write_text(t, encoding='utf-8')
    print(f'{sortie} : {len(t.encode()) / 1e6:.1f} Mo')
    if dehors:
        print('laissés dehors, hors du dépôt et du dossier du deck : ' + ', '.join(sorted(set(dehors))))
    if absents:
        print('introuvables : ' + ', '.join(sorted(set(absents))))
    if absents or dehors:
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
