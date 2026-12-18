---
name: deck
description: Fabrique ou refait une présentation (deck, slides, proposition commerciale, comité, restitution, formation) à la marque de l'entreprise, du plan de thèse au PDF. À utiliser dès qu'on demande une slide, une présentation, un pitch, un support, ou de remettre en forme un deck existant.
---

# Fabriquer un deck

Avant de commencer : si `valide_par` est vide dans `marque/marque.json`, proposer d'abord la skill
`charte`. Si la personne préfère avancer, continuer avec la charte générique et le dire.

## 1. Cadrer

Savoir répondre à cinq questions. Déduire ce qui peut l'être, demander le reste en une fois.
1. Qui lit, et que sait-il déjà ?
2. Que doit-il décider ou faire après ?
3. Le deck est-il projeté ou lu seul ?
4. Quelles sont les sources des chiffres et des faits ?
5. Quelle longueur, quelle langue, quelle date ?

Lire `methode/corrections.md` (ce que la personne a déjà refusé) et `methode/doctrine.md`.

## 2. Écrire le plan de thèse, puis s'arrêter

Créer `decks/<sujet>/plan-de-these.md`. Le modèle est `decks/exemple/plan-de-these.md` :
- la réponse du deck en une phrase ;
- le mode des titres (`message` ou `libelle`, d'après `marque.json`) ;
- un tableau : numéro, titre complet, preuve et sa source, patron du catalogue ;
- les questions ouvertes et les chiffres manquants.

**Test** : les titres lus seuls, dans l'ordre, donnent l'argument. **Relire chaque titre** contre
`methode/rubrique.md`, porte 2. La couverture s'ajoute au nombre de slides
demandé, sauf demande contraire ; à 3 slides ou moins, pas de synthèse ni de sommaire. Choisir les patrons avec la table « la question avant la forme » de
`methode/catalogue.md`.

Montrer le plan à la personne et **attendre son accord**. C'est l'étape qui évite de refaire un deck
entier. Seule exception : une demande d'une ou deux slides dont le contenu est déjà donné.

## 3. Construire par lots de 3 à 4 slides

Le fichier `decks/<sujet>/deck.html` :

```html
<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><title>Titre du deck</title>
<link rel="stylesheet" href="../../systeme/cadre.css">
<link rel="stylesheet" href="../../systeme/slides.css">
<style>body{background:#EEF0F6;padding:40px 0}.deck{max-width:1280px;margin:0 auto;display:grid;gap:40px}</style>
</head><body><div class="deck">
  <!-- un bloc <div class="frame"><div class="slide">…</div></div> par slide -->
</div><script src="../../systeme/slides.js"></script></body></html>
```

Pour chaque slide : lire le patron et son contrat dans `systeme/templates.html`, copier son bloc
`.frame`, remplacer le contenu, respecter les limites de mots. Le numéro de page se remplit seul
(`<div class="pnum" data-auto></div>`). Aucun style en ligne, sauf une donnée (`--w`, `--v`). Aucune
couleur en dur.

Rendre le lot et **ouvrir chaque PNG** :

```bash
python3 outils/rendre_deck.py decks/<sujet>/deck.html rendus/<sujet> --slides 1-4
```

Corriger, puis passer au lot suivant. Si un contenu ne tient pas, couper du texte ou changer de
patron. Ne pas réduire la police.

## 4. Passer les portes

Quand tout est construit, suivre `methode/rubrique.md`. Trois relectures se font par des agents
**neufs**, qui n'ont pas écrit le deck, et qui peuvent tourner en même temps :

| Agent | Cherche | Lui donner |
|---|---|---|
| `critique-densite` | Ce qui est en trop | Les PNG, `deck.html`, le public |
| `relecteur-redaction` | Les tournures d'IA, les calques, les titres faibles | `deck.html`, les notes d'orateur, la langue |
| `relecteur-adverse` | Les erreurs de fait, de calcul, de logique | Les PNG, `deck.html`, le plan, les sources |

Appliquer leurs remarques avec jugement, en gardant la trace de celles que l'on écarte et pourquoi.
Rendre de nouveau les slides touchées, et les regarder.

## 5. Livrer

```bash
python3 outils/rendre_deck.py decks/<sujet>/deck.html rendus/<sujet> --pdf decks/<sujet>/<sujet>.pdf
```

Vérifier le nombre de pages et ouvrir le PDF. Un seul PDF par deck, écrasé à chaque export : git garde
l'historique de la source. Pour envoyer une version HTML, `outils/embarquer.py` met tout dans un fichier.

Dire à la personne : le fichier, ce qui a été vérifié, les « [à compléter] » qui restent, les doutes.

## 6. Apprendre

Chaque correction de la personne s'ajoute à `methode/corrections.md` dans le même échange : la date,
l'exemple exact, la règle qui en sort.

---

## Refondre un deck existant

1. **Savoir ce qui est demandé.** « Embellis », « mets à notre charte » : seule la forme change, les mots restent. « Retravaille », « améliore l'histoire » : le fond peut changer. Si la demande ne le dit pas, demander.
2. **Le contenu appartient à son auteur.** En refonte de forme, ne corriger ni un chiffre ni une affirmation. Les erreurs repérées se listent à part, dans la réponse.
3. **Chaque slide source se retrouve dans le résultat.** Écrire la table de correspondance (slide source, patron, slide produite) et la montrer. Une slide ne disparaît jamais sans le dire.
4. Les variantes faites pour la reprise fidèle : journal des modifications, cascade avec encart, courbe avec encadrés, colonnes de liste, arbre d'unités.
5. Pour proposer un fond différent, faire deux versions côte à côte dans le même fichier : `data-hide-in="miroir"` sur une slide la retire avec `--v miroir`.

## Construire un patron manquant

Quand `methode/catalogue.md` marque un patron « contrat seul », ou qu'aucun ne convient :
1. Dire à la personne qu'il faut un nouveau patron, et lequel.
2. Partir du contrat du catalogue. S'il n'existe pas, l'écrire d'abord : intention, pas pour, limites de mots, densité. **Un patron sans contrat gonfle à chaque usage.**
3. Ajouter une section numérotée à `systeme/slides.css`, avec les variables de la grille (`--g-m`, `--g-gut`, `--y-title`) et de la marque. Reprendre les classes `.head`, `.kicker.eyebrow`, `.title`, `.zone`.
4. Ajouter le patron à `systeme/templates.html`, avec sa fiche et un contenu fictif.
5. Rendre, regarder, essayer avec le contenu le plus long que le contrat autorise.
6. Mettre à jour son état dans `methode/catalogue.md`.
