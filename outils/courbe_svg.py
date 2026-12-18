#!/usr/bin/env python3
"""Trace la courbe du patron DON-02 en SVG, à coller dans la slide.

    python3 outils/courbe_svg.py courbe.json > courbe.svg

courbe.json : {"x": ["Janv.", "Févr."], "max": 12, "pas": 2, "largeur": 1000, "hauteur": 560,
               "series": [{"nom": "Urgentes", "valeurs": [10, 9.5]}, {"nom": "Courantes", "valeurs": [11, 10.5]}]}

La première série est en accent, la deuxième en accent doux. Le style est dans slides.css (.lc).
Une ou deux séries. Au-delà, les étiquettes se gênent : prendre les petits multiples (DON-10).
"""
import html, json, sys
sys.stdout.reconfigure(encoding='utf-8')   # console Windows


def nombre(v):
    """Nombre à la française : espace fine pour les milliers, virgule pour les décimales."""
    t = f'{v:,.2f}'.rstrip('0').rstrip('.') if v != int(v) else f'{int(v):,}'
    return t.replace(',', '\u202f').replace('.', ',')


def main(chemin):
    with open(chemin, encoding='utf-8') as f:
        d = json.load(f)
    x, mx, series = d['x'], d['max'], d['series']
    if not 1 <= len(series) <= 2:
        sys.exit('une ou deux séries')
    for s in series:
        if len(s['valeurs']) != len(x):
            sys.exit(f"{s['nom']} : {len(s['valeurs'])} valeurs pour {len(x)} périodes")
        if max(s['valeurs']) > mx or min(s['valeurs']) < 0:
            sys.exit(f"{s['nom']} : une valeur sort de l'axe 0 à {mx}")
    W, H = d.get('largeur', 1000), d.get('hauteur', 560)
    G, D, T, B = 64, 24, 64, 48
    pas = d.get('pas') or mx / 5
    pl, ph = W - G - D, H - T - B
    px = lambda i: G + pl * (i + .5) / len(x)
    py = lambda v: T + ph * (1 - v / mx)
    e = lambda t: html.escape(str(t))
    out = [f'<svg class="lc" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet">']
    for k in range(int(mx / pas + 1e-9) + 1):
        y = py(k * pas)
        out.append(f'<line class="gl" x1="{G}" y1="{y:.1f}" x2="{W - D}" y2="{y:.1f}"/>'
                   f'<text class="yl" x="{G - 14}" y="{y + 5:.1f}" text-anchor="end">{nombre(round(k * pas, 6))}</text>')
    out.append(f'<line class="ax" x1="{G}" y1="{T + ph}" x2="{W - D}" y2="{T + ph}"/>')
    out += [f'<text class="xl" x="{px(i):.1f}" y="{H - 12}" text-anchor="middle">{e(l)}</text>' for i, l in enumerate(x)]
    kx = G
    for k, s in enumerate(series, 1):
        out.append(f'<circle class="p{k}" cx="{kx + 8}" cy="22" r="8"/><text x="{kx + 24}" y="28" font-weight="600">{e(s["nom"])}</text>')
        kx += 80 + 11 * len(s['nom'])
    for k, s in enumerate(series, 1):
        pts = ' '.join(f'{px(i):.1f},{py(v):.1f}' for i, v in enumerate(s['valeurs']))
        out.append(f'<polyline class="s{k}" points="{pts}"/>')
    for k, s in enumerate(series, 1):
        autre = series[2 - k]['valeurs'] if len(series) == 2 else None
        for i, v in enumerate(s['valeurs']):
            haut = autre is None or v > autre[i] or (v == autre[i] and k == 1)
            out.append(f'<circle class="p{k}" cx="{px(i):.1f}" cy="{py(v):.1f}" r="7"/>'
                       f'<text class="v{k}" x="{px(i):.1f}" y="{py(v) + (-16 if haut else 30):.1f}" text-anchor="middle">{nombre(v)}</text>')
    print('\n'.join(out + ['</svg>']))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
