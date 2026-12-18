# Illustrations

Trois règles :
1. **Une image montre le concept de la slide.** Test : en masquant le texte, un lecteur relie l'image à son titre. Sinon, changer l'image ou l'enlever.
2. **Une image, un concept, dans tous les decks.** Elle devient un signe. Elle ne sert pas deux fois dans un même deck.
3. **Une seule série.** Même trait, mêmes couleurs, même cadrage.

Elles vont aux emplacements prévus : couverture, intercalaire, trois colonnes (ARG-04), définition, fiche offre.
Ailleurs, la preuve est un graphique, un tableau ou un schéma.

## Les sept illustrations livrées

Dans `systeme/illustrations-src/`, en SVG. `construire_charte.py` les met aux couleurs de la marque et les
écrit dans `systeme/assets/illustrations/`.

| Fichier | Concept |
|---|---|
| `couverture.svg` | Un réseau dans une grille, objet de marque de la couverture |
| `accueil.svg` | Plusieurs entrées, un point unique |
| `constat.svg` | Ce que l'analyse a trouvé |
| `regles.svg` | Des règles, des réglages |
| `lien.svg` | Un lien entre deux rives |
| `acces.svg` | Une entrée ouverte |
| `signal.svg` | Un signal détecté |

**En dessiner une nouvelle** est le plus sûr : un SVG de formes simples (traits de 4 px, coins ronds, deux
couleurs et l'encre), où chaque couleur s'écrit `{{accent}}`, `{{accent-doux}}`, `{{accent-2}}`, `{{encre}}`,
`{{filet}}` ou `{{fond}}`. Relancer `construire_charte.py`.

## Avec un générateur d'images

Facultatif, et payant selon le service. Demander l'accord de la personne avant d'envoyer quoi que ce soit, ne
mettre dans le prompt ni donnée confidentielle ni personne réelle, et vérifier que la licence permet l'usage
commercial.

Écrire un **prompt de série** une fois, le garder dans `marque.json` (`images.prompt_serie`), ne changer que le
sujet à la fin :

> Minimal editorial illustration, part of a consistent series. Plain off-white background. Abstract geometric
> forms drawn with thin precise lines and small nodes, in [couleur 1 en toutes lettres] and [couleur 2 en toutes
> lettres]. Calm, clean, subject centered and filling about two thirds of the frame. No text, no letters, no
> numbers, no logos, no people, no devices. Subject: [le concept, décrit par des formes].

- Décrire les couleurs avec des mots. Un code hexadécimal finit souvent écrit dans l'image.
- Décrire une scène concrète (« six lignes qui passent par une porte, une seule s'arrête ») et non une idée (« la conformité »).
- Garder le même modèle et le même format pour toute la série. Deux essais par sujet suffisent.
- Détourer ensuite : `python3 outils/detourer.py source.png sortie.png` (il faut Pillow). L'outil convient aux dessins au trait sur fond clair. Pour un objet plein, enlever seulement le blanc relié aux bords.
- Classer l'image dans `systeme/illustrations-perso/` (à créer), jamais dans `systeme/assets/`, et l'ajouter à la table ci-dessus.
