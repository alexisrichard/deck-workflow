# Rubrique : les portes à passer

Chaque porte s'applique à chaque slide. Une slide qui échoue à une porte n'est pas montrée.

## Porte 0 · Thèse (avant de construire)

- Le plan de thèse est validé par la personne. Une thèse que Claude a inventée se propose en texte, elle ne se construit pas.
- Chaque chiffre et chaque fait a une source nommée dans le plan.
- `methode/corrections.md` a été lu, et chaque titre du plan relu contre lui.

## Porte 1 · Rigueur

- Une catégorisation suit un seul axe, sans recouvrement ni oubli.
- Une progression a deux pôles nommés et un ordre que le lecteur peut reconstituer.
- Une idée par slide. Le titre découle de la preuve affichée.

## Porte 2 · Rédaction (agent `relecteur-redaction`)

- Les titres suivent le mode choisi, nomment leur sujet, et se lisent à la suite.
- Aucune tournure d'IA, aucun calque, aucun superlatif, aucun tiret cadratin.
- Une espace insécable (`&nbsp;`) tient ensemble un nombre et son unité : `24&nbsp;%`, `4&nbsp;heures`, `1&nbsp;200&nbsp;k€`.
- La porte couvre **tous** les textes qui partent avec le deck : slides, notes d'orateur, document joint.
- Un titre hérité d'un ancien deck passe la même porte. « Il était déjà là » n'est pas une raison de le garder.

## Porte 3 · Cohérence entre slides

- Un même chiffre est identique partout, avec le même périmètre.
- Un mot garde un seul sens. Une couleur de catégorie aussi.
- Une modification sur une slide se vérifie sur les slides qui la citent, synthèse et clôture comprises.

## Porte 4 · Image

- Chaque slide modifiée et ses voisines ont été rendues et **regardées** : débordement, collision, alignement, coupure, contraste.
- Le contrôle de `rendre_deck.py` affiche « débordements : 0 ».
- L'accent est sur l'élément dont parle le titre, et nulle part ailleurs.

## Porte 5 · Relecture adverse (agent `relecteur-adverse`)

- Un agent neuf a cherché les erreurs de fait, de calcul et de logique. Les défauts bloquants sont corrigés.

## Porte 6 · Densité (agent `critique-densite`)

Un deck peut passer toutes les portes précédentes et rester illisible : elles mesurent la rigueur, aucune ne
mesure si l'on peut lire. Cette porte est une passe à part. Répondre par écrit, pour chaque slide :

1. Combien de niveaux de texte, et lequel est coupé ? Plus de quatre : échec.
2. Quelle phrase en répète une autre ? Sinon, « aucune ».
3. Quelle ligne ne manquerait pas au lecteur ? Il y en a toujours une. La couper.

**Couper par défaut.** Les réserves et les notes de méthode ne disparaissent pas : elles vont dans la note
d'analyse du dossier ou sur la slide d'hypothèses.

## Porte 7 · Livraison

- Le PDF a le bon nombre de pages et a été ouvert dans un lecteur de PDF, pas seulement dans le navigateur.
- Aucun « [à compléter] » ne reste sans avoir été signalé. Aucun nom, client ou chiffre confidentiel qui ne devrait pas sortir.
- Les corrections reçues sont dans `methode/corrections.md`.
