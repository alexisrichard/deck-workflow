#!/usr/bin/env python3
"""Applique la charte : lit marque/marque.json et produit tout ce qui en dépend.

    python3 outils/construire_charte.py

Produit :
  systeme/jetons.css                les couleurs, polices, rayons et le logo, lus par slides.css
  systeme/assets/                   logo, polices, illustrations recolorées
  marque/charte.html                le document de charte graphique, à faire valider

Affiche les contrastes. Code de sortie 1 si une paire de couleurs est illisible (« ILLISIBLE »).
Aucune dépendance en dehors de Python 3.9.
"""
import html, json, re, shutil, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')   # console Windows

R = Path(__file__).resolve().parent.parent
S = R / 'systeme'
ATTENDUES = ['encre', 'corps', 'discret', 'pale', 'fond', 'fond-2', 'filet', 'filet-2', 'accent',
             'accent-doux', 'accent-2', 'accent-3', 'alerte', 'attention', 'ok']


def rvb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(h):
    c = [v / 255 for v in rvb(h)]
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contraste(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


def foncer(h, fond, vise):
    """La nuance la plus proche de h qui atteint le contraste visé sur le fond."""
    cible = (0, 0, 0) if lum(fond) > .18 else (255, 255, 255)
    for i in range(101):
        n = '#%02X%02X%02X' % tuple(round(v + (w - v) * i / 100) for v, w in zip(rvb(h), cible))
        if contraste(n, fond) >= vise:
            return n


def sur(C, k):
    """Couleur du texte posé sur C[k] : le fond ou l'encre, selon le meilleur contraste."""
    return C['fond'] if contraste(C['fond'], C[k]) >= min(4.5, contraste(C['encre'], C[k])) else C['encre']


def rampe(arrets, n=7):
    """n pas interpolés entre 2 arrêts ou plus."""
    pts = [rvb(a) for a in arrets]
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(pts) - 1)
        k = min(int(t), len(pts) - 2)
        f = t - k
        out.append('#%02X%02X%02X' % tuple(round(pts[k][j] + (pts[k + 1][j] - pts[k][j]) * f) for j in range(3)))
    return out


def main():
    m = json.loads((R / 'marque/marque.json').read_text(encoding='utf-8'))
    C = {k: v['hex'].upper() for k, v in m['couleurs'].items()}
    manque = [k for k in ATTENDUES if k not in C]
    if manque:
        sys.exit('marque.json : couleurs manquantes : ' + ', '.join(manque))
    for k, h in list(C.items()) + [('rampe', x) for x in m['rampe']]:
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', h):
            sys.exit(f'marque.json : {k} = {h!r}, attendu #RRVVBB')
    if len(m['rampe']) < 2:
        sys.exit('marque.json : « rampe » a besoin de deux couleurs au moins')
    ra, F, lg = rampe(m['rampe']), m['formes'], m['logo']
    traits = {k: foncer(C[k], C['fond'], v) for k, v in (('accent', 4.5), ('accent-2', 3), ('accent-3', 3))}

    # actifs
    A = S / 'assets'
    (A / 'illustrations').mkdir(parents=True, exist_ok=True)
    logos = {}
    for cle in ('principal', 'blanc'):
        if m['logo'].get(cle) and not (R / m['logo'][cle]).is_file():
            sys.exit(f"logo introuvable : {m['logo'][cle]}")
    for vieux in A.glob('logo*'):   # copies d'un passage précédent, l'original est dans marque/
        vieux.unlink()
    for cle in ('principal', 'blanc'):
        p = m['logo'].get(cle)
        if not p:
            continue
        src = R / p
        logos[cle] = f"assets/logo{'-blanc' if cle == 'blanc' else ''}{src.suffix.lower()}"
        shutil.copy(src, S / logos[cle])
    for f in (S / 'illustrations-src').glob('*.svg'):
        t = re.sub(r'\{\{([\w-]+)\}\}', lambda x: C[x.group(1)], f.read_text(encoding='utf-8'))
        (A / 'illustrations' / f.name).write_text(t, encoding='utf-8')

    faces = ''
    for pol in m['polices'].values():
        for f in pol.get('fichiers', []):
            src = R / f['fichier']
            if not src.exists():
                sys.exit(f"police introuvable : {f['fichier']}")
            (A / 'polices').mkdir(exist_ok=True)
            shutil.copy(src, A / 'polices' / src.name)
            fmt = {'.otf': 'opentype', '.ttf': 'truetype', '.woff': 'woff', '.woff2': 'woff2'}[src.suffix.lower()]
            faces += (f"@font-face{{font-family:'{pol['famille']}';src:url('assets/polices/{src.name}') format('{fmt}');"
                      f"font-weight:{f.get('graisse', 400)};font-style:{f.get('style', 'normal')}}}\n")

    arrets = ','.join(f'{c} {round(i / 6 * 100)}%' for i, c in enumerate(ra))
    deg = lambda a: f'linear-gradient({a},{arrets})' if F.get('filet_degrade', True) else 'linear-gradient(var(--accent),var(--accent))'
    L = ['/* Produit par outils/construire_charte.py depuis marque/marque.json. Ne pas modifier à la main. */', faces + ':root{']
    L += [f"  --{k}:{C[k]};" + (f"  /* {m['couleurs'][k]['role']} */" if m['couleurs'][k].get('role') else '') for k in C]
    L += ['  ' + ' '.join(f'--r{i + 1}:{c};' for i, c in enumerate(ra)),
          '  ' + ' '.join(f'--{k}-t:{v};' for k, v in traits.items()) + '  /* texte, traits et icônes */',
          '  ' + ' '.join(f'--sur-{k}:{sur(C, k)};' for k in C if k.startswith('accent') or k in ('ok', 'attention', 'alerte')) + '  /* texte posé sur chaque couleur */',
          f"  --degrade:{deg('90deg')};", f"  --degrade-v:{deg('180deg')};",
          f"  --sans:{m['polices']['texte']['pile']};", f"  --mono:{m['polices']['mono']['pile']};",
          f"  --rayon:{F['rayon']}px;", f"  --rayon-s:{F['rayon_s']}px;",
          f"  --gras-titre:{F['graisse_titre']};", f"  --gras-chiffre:{F['graisse_chiffre']};",
          f"  --logo:url('{logos['principal']}');", f"  --logo-l:{lg.get('largeur', 193)}px; --logo-h:{lg.get('hauteur', 34)}px;", '}']
    (S / 'jetons.css').write_text('\n'.join(L) + '\n', encoding='utf-8')

    # contrastes : (texte, fond, minimum conseillé, minimum absolu, usage)
    PAIRES = [('encre', 'fond', 7, 4.5, 'titres'), ('corps', 'fond', 4.5, 4.5, 'texte courant'), ('corps', 'fond-2', 4.5, 3, 'texte sur panneau'),
              ('discret', 'fond', 4.5, 3, 'texte secondaire'), 
              ('pale', 'fond', 3, 2, 'pied de page'),
              ('alerte', 'fond', 4.5, 3, 'alerte'), ('ok', 'fond', 4.5, 3, 'conforme')]
    lignes, conseils, grave = [], [], False
    def juge(nom, v, bon, mini, usage):
        nonlocal grave
        e = 'ok' if v >= bon else ('limite' if v >= mini else 'ILLISIBLE')
        grave |= e == 'ILLISIBLE'
        lignes.append((nom, v, bon, e, usage))
    for a, b, bon, mini, usage in PAIRES:
        juge(f'{a} sur {b}', contraste(C[a], C[b]), bon, mini, usage)
        if contraste(C[a], C[b]) < bon and a != 'fond':
            conseils.append(f'{a} {C[a]} : {foncer(C[a], C[b], bon)} atteint {bon} sur {b}')
    for i in (0, 3, 6):
        juge(f'r{i + 1} sur fond', contraste(ra[i], C['fond']), 3, 2, 'grands numéros de la rampe')
        if contraste(ra[i], C['fond']) < 3:
            conseils.append(f"rampe, pas {i + 1} {ra[i]} : {foncer(ra[i], C['fond'], 3)} atteint 3 sur fond")
    for k, v in traits.items():
        juge(f'{k} en texte et en traits', contraste(v, C['fond']), 4.5 if k == 'accent' else 3, 3, 'surtitre, mot du titre' if k == 'accent' else 'icônes, filets')
        juge(f'texte posé sur {k}', contraste(sur(C, k), C[k]), 4.5, 3, 'pastilles, boutons')
        if v != C[k]:
            conseils.append(f'{k} {C[k]} est trop clair pour du texte. Les aplats le gardent, le texte et les traits prennent {v} (automatique)')
    for n, v, bon, e, u in lignes:
        print(f'  {v:5.1f}  {e:9}  {n}  ({u}, conseillé {bon})')

    for c in conseils:
        print('  nuance :', c)

    (R / 'marque/charte.html').write_text(page(m, C, ra, lignes, logos), encoding='utf-8')
    print('écrit : systeme/jetons.css, systeme/assets/, marque/charte.html')
    sys.exit(1 if grave else 0)


def page(m, C, ra, lignes, logos):
    e = lambda x: html.escape(str(x))
    nu = ''.join(f'<div class="nu"><div class="ap" style="background:{C[k]}"></div><b>{e(k)}</b><code>{C[k]}</code>'
                 f"<p>{e(m['couleurs'][k].get('role', ''))}</p><small>Source : {e(m['couleurs'][k].get('source', 'à préciser'))}</small></div>" for k in C)
    ct = ''.join(f'<tr class="{x[3].lower()}"><td>{e(x[0])}</td><td>{e(x[4])}</td><td>{x[1]:.1f}</td><td>{x[2]}</td><td>{e(x[3])}</td></tr>' for x in lignes)
    v, im, po = m['voix'], m['images'], m['polices']
    li = lambda xs: ''.join(f'<li>{e(x)}</li>' for x in xs) or '<li>À compléter</li>'
    src = ''.join(f"<tr><td>{e(s.get('nom', ''))}</td><td>{e(s.get('type', ''))}</td><td>{e(s.get('apport', ''))}</td></tr>" for s in m.get('sources', []))
    ill = ''.join(f'<img src="../systeme/assets/illustrations/{p.name}" alt="{p.stem}">' for p in sorted((S / 'assets/illustrations').glob('*.svg')))
    blanc = f'<div class="lg fonce"><img src="../systeme/{logos["blanc"]}" alt="logo blanc"></div>' if 'blanc' in logos else ''
    valide = f"Validée par {e(m['valide_par'])}, le {e(m['valide_le'])}" if m.get('valide_par') else 'À valider'
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><title>Charte graphique · {e(m['nom'])}</title>
<link rel="stylesheet" href="../systeme/jetons.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:var(--sans);color:var(--corps);background:var(--fond);font-size:17px;line-height:1.55;padding:72px 24px 120px}}
main{{max-width:1080px;margin:0 auto}}
h1{{font-size:48px;line-height:1.1;letter-spacing:-.025em;color:var(--encre);font-weight:var(--gras-titre);margin-top:40px}}
h2{{font-size:28px;letter-spacing:-.02em;color:var(--encre);font-weight:var(--gras-titre);margin:72px 0 24px;padding-top:20px;border-top:2px solid var(--encre)}}
p{{max-width:70ch}} code{{font-family:var(--mono);font-size:14px}} b{{color:var(--encre)}} small{{color:var(--discret);font-size:13px}}
.statut{{margin-top:14px;color:var(--accent);font-weight:600}}
.logos,.formes{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-bottom:16px}}
.lg{{border:1px solid var(--filet);border-radius:var(--rayon);padding:48px;display:flex;align-items:center;justify-content:center}}
.lg img{{height:48px;max-width:100%}} .lg.fonce{{background:var(--encre)}}
.grille{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:28px 24px}}
.nu .ap{{height:84px;border-radius:var(--rayon-s);border:1px solid var(--filet);margin-bottom:10px}}
.nu b,.nu code{{margin-right:10px}} .nu p{{font-size:14.5px;line-height:1.4;margin:4px 0}}
.rampe{{display:flex;height:64px;border-radius:var(--rayon-s);overflow:hidden;margin:32px 0 8px}} .rampe i{{flex:1}}
table{{width:100%;border-collapse:collapse;margin-top:12px}} td,th{{text-align:left;padding:9px 12px 9px 0;border-bottom:1px solid var(--filet);font-variant-numeric:tabular-nums}}
th{{color:var(--encre);border-bottom:2px solid var(--encre)}} tr.limite td:last-child{{color:var(--attention);font-weight:600}} tr.illisible td:last-child{{color:var(--alerte);font-weight:700}}
.sp{{color:var(--encre);letter-spacing:-.025em;line-height:1.1;font-weight:var(--gras-titre)}}
.ech{{display:grid;grid-template-columns:150px 1fr;gap:18px 24px;align-items:baseline}} .ech small{{font-size:14px}}
.ill{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:20px;margin-top:20px}} .ill img{{width:100%;height:170px;object-fit:contain;background:var(--fond-2);border-radius:var(--rayon);padding:18px}}
ul{{margin:10px 0 0 20px}}
.ex{{border-radius:var(--rayon);border:1px solid var(--filet);padding:28px}} .ex.petit{{border-radius:var(--rayon-s)}}
@media(max-width:640px){{.logos,.formes,.ech{{grid-template-columns:1fr}}h1{{font-size:36px}}}}
@media print{{h2{{break-after:avoid}}.nu,.lg{{break-inside:avoid}}}}
</style></head><body><main>
<img src="../systeme/{logos['principal']}" alt="{e(m['nom'])}" style="height:40px;max-width:320px">
<h1>Charte graphique des présentations</h1>
<p class="statut">{valide}</p>
<p>{e(m.get('statut', ''))}</p>

<h2>Nom et logo</h2>
<div class="logos"><div class="lg"><img src="../systeme/{logos['principal']}" alt="logo principal"></div>{blanc}</div>
<p>{e(m['logo'].get('regle', ''))}</p><p>{e(m.get('nom_regle', ''))}</p><small>Source : {e(m['logo'].get('source', 'à préciser'))}</small>

<h2>Couleurs</h2>
<div class="grille">{nu}</div>
<div class="rampe">{''.join(f'<i style="background:{c}"></i>' for c in ra)}</div>
<p>La rampe numérote les éléments ordonnés : parties, étapes, années. Sept pas : <code>{' '.join(ra)}</code></p>

<h2>Lisibilité</h2>
<table><tr><th>Paire</th><th>Usage</th><th>Contraste</th><th>Conseillé</th><th>Verdict</th></tr>{ct}</table>

<h2>Typographie</h2>
<div class="ech">
<small>Titre de couverture, 84 px</small><div class="sp" style="font-size:64px">{e(po['texte']['famille'])}</div>
<small>Titre de slide, 52 px</small><div class="sp" style="font-size:40px">Un titre qui porte <span style="color:var(--accent)">la conclusion</span></div>
<small>Accroche, 26 px</small><div style="font-size:26px;color:var(--encre);font-weight:500">Une phrase qui précise le titre.</div>
<small>Corps, 20 px</small><div style="font-size:20px">Le texte courant, court, dans la couleur « corps ».</div>
<small>Mono, 13 px</small><div style="font-family:var(--mono);font-size:13px;letter-spacing:.14em">PIED DE PAGE · 01</div>
</div>
<p style="margin-top:20px"><small>Texte : {e(po['texte']['famille'])}, {e(po['texte'].get('source', ''))}. Mono : {e(po['mono']['famille'])}, {e(po['mono'].get('source', ''))}.</small></p>

<h2>Formes</h2>
<div class="formes"><div class="ex"><b>Carte</b><br>Rayon {m['formes']['rayon']} px</div><div class="ex petit"><b>Petit bloc</b><br>Rayon {m['formes']['rayon_s']} px</div></div>
<div style="height:4px;border-radius:2px;background:var(--degrade)"></div><p style="margin-top:8px"><small>Filet de signature</small></p>

<h2>Images</h2>
<p>{e(im.get('style', ''))}</p><div class="ill">{ill}</div><p style="margin-top:20px"><b>À ne pas utiliser</b></p><ul>{li(im.get('interdits', []))}</ul>

<h2>Voix</h2>
<p>{e(v.get('registre', ''))}</p><p>Langue : {e(v.get('langue', ''))}. Titres : {'un message complet par titre' if v.get('titres') == 'message' else 'un libellé court et un sous-titre'}.</p>
<p style="margin-top:12px"><b>À éviter</b></p><ul>{li(v.get('a_eviter', []))}</ul>

<h2>Sources du relevé</h2>
<table><tr><th>Source</th><th>Type</th><th>Ce qu'elle a apporté</th></tr>{src or '<tr><td colspan="3">Aucune source : charte générique.</td></tr>'}</table>
</main></body></html>
'''


if __name__ == '__main__':
    main()
