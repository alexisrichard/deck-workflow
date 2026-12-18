# deck-workflow

Un système pour fabriquer des présentations avec Claude, à la marque de votre entreprise.

Ce n'est pas un modèle à remplir. C'est une méthode que Claude suit : il construit d'abord votre
charte graphique, puis chaque présentation part d'un argument validé, prend ses mises en page dans
une bibliothèque de 42 gabarits, et passe des contrôles avant de vous être montrée.

![Huit des 42 gabarits, avec la charte générique](docs/apercu.png)

## Démarrer

1. Copier ce dépôt, puis ouvrir son dossier dans Claude Code.
2. Écrire à Claude :

   > Construis la charte de mon entreprise. Voici ce qui nous représente bien : …

   Partagez ce qui vous semble pertinent, voir ci-dessous.
3. Regarder le document de charte que Claude produit, corriger, valider.
4. Demander une première présentation :

   > Fais une présentation de 8 slides pour notre comité de direction, sur …

### Quels documents partager ?

Ceux que vous voulez. Rien n'est obligatoire, et un seul suffit pour commencer. Quelques exemples :

- un guide de marque, un modèle PowerPoint, un logo, des fichiers de polices ;
- une présentation, une proposition, une brochure ou un rapport que vous trouvez réussi ;
- l'adresse de votre site, d'une page précise ou d'un réseau social ;
- une affiche, une carte de visite, une photo de stand ;
- quelques phrases : « sobre, bleu nuit, rien de futuriste » ;
- un document que vous n'aimez plus, pour dire ce qu'il faut éviter.

Dites ce que vous aimez et ce que vous voulez changer : votre avis passe avant les mesures. Sans aucun
document, Claude vous pose quelques questions et propose deux directions.

## Ce qu'il faut sur la machine

- [Claude Code](https://code.claude.com), en application ou dans un terminal.
- Python 3.9 ou plus récent. Rien à installer avec `pip`, sauf Pillow pour `outils/detourer.py`, facultatif.
- Google Chrome, Microsoft Edge ou Chromium.
- Facultatif : `poppler`, pour lire les PDF et assembler un PDF de plus de 8 slides. LibreOffice, pour voir les présentations PowerPoint reçues.

## Comment une présentation se fabrique

1. **Cadrage.** Pour qui, pour quelle décision, avec quelles sources.
2. **Plan de thèse.** La liste des titres, en phrases complètes. Lus seuls, ils donnent l'argument. Vous le validez avant toute mise en page.
3. **Construction** par lots de 3 à 4 slides, chacune sur un patron de la bibliothèque.
4. **Relectures** par trois agents séparés : la densité, la rédaction, les faits et la logique.
5. **Export** en PDF. Vos corrections s'écrivent dans le dépôt, et servent à la présentation suivante.

## Ce que le dépôt contient

| | |
|---|---|
| `marque/` | Votre marque : un fichier de réglages et le document de charte qu'il produit |
| `systeme/` | 42 gabarits de slides et leur moteur |
| `methode/` | La doctrine, le catalogue des patrons, les contrôles, les corrections |
| `outils/` | Relevé de marque, charte, rendu, export |
| `decks/exemple/` | Une présentation complète, avec des données fictives |
| `.claude/` | Les deux skills (`charte`, `deck`) et les trois relecteurs |

## Limites

- **La sortie est en HTML et en PDF, pas en PowerPoint modifiable.** Le texte se modifie dans le fichier HTML, en demandant à Claude.
- Le fond des slides est clair. Une marque à fond noir demande une adaptation de `slides.css`.
- Le format est 1680 × 1050 (16:10).
- 19 patrons du catalogue ont un contrat de contenu, mais pas encore de mise en page. Claude les construit à la demande, voir `methode/catalogue.md`.
- L'entreprise, les chiffres et les citations des exemples sont fictifs.

## Licence

[MIT](LICENSE). Vous pouvez utiliser, modifier et redistribuer ce système, y compris dans un cadre
commercial, en gardant le fichier `LICENSE`. Votre marque et vos présentations restent à vous.
