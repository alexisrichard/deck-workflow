"""Trouve Chrome, Chromium ou Edge et lance une commande sans fenêtre. Utilisé par les autres outils.

Pour imposer un navigateur : variable d'environnement NAVIGATEUR=/chemin/vers/chrome
"""
import os, shutil, subprocess, sys, tempfile, urllib.parse
from pathlib import Path

for _s in (sys.stdout, sys.stderr):   # console Windows
    _s.reconfigure(encoding='utf-8')

CANDIDATS = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge',
]


def chemin():
    for c in [os.environ.get('NAVIGATEUR')] + CANDIDATS:
        if c and (Path(c).exists() or shutil.which(c)):
            return c if Path(c).exists() else shutil.which(c)
    sys.exit('Aucun navigateur trouvé. Installer Google Chrome, ou définir NAVIGATEUR=/chemin/vers/chrome')


def lancer(*args, attente=4000):
    """Lance le navigateur sans fenêtre, renvoie la sortie texte."""
    # un profil par appel : plusieurs rendus peuvent tourner en parallèle, sans toucher au profil de l'utilisateur
    profil = tempfile.mkdtemp(prefix='rendu-')
    try:
        r = subprocess.run([chemin(), '--headless=new', f'--user-data-dir={profil}', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                            f'--virtual-time-budget={attente}', *args], capture_output=True, timeout=90)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f'le navigateur ne répond pas (90 s) : {args[-1]}')
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    return r.stdout.decode('utf-8', 'replace')


def adresse(page, **params):
    q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    return Path(page).resolve().as_uri() + ('?' + q if q else '')
