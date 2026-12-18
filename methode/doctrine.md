# Doctrine : construire l'argument

À lire avant d'écrire un plan de thèse.

## 1. La réponse d'abord

Le lecteur veut savoir quoi penser et quoi faire. La conclusion vient en slide 2, les preuves ensuite.
Le cheminement de l'analyse n'intéresse que son auteur.

La structure est une pyramide : une réponse, 3 ou 4 arguments qui la portent, des preuves sous chaque
argument. Les arguments d'un même niveau sont de même nature, ne se recouvrent pas, et suffisent
ensemble à porter la réponse.

## 2. Un titre par idée, une idée par slide

Le titre porte la conclusion de la slide. Deux modes existent, on en choisit un par deck :

| Mode | Titre | Quand |
|---|---|---|
| `message` (par défaut) | « Le délai de réponse a baissé de 60 % en huit mois. » | Comité, restitution, deck lu seul |
| `libelle` | « Délai de réponse », et la phrase en sous-titre | Quand la personne ou son public le préfère, souvent en proposition commerciale |

**Le test des titres seuls.** Lire les titres à la suite, sans ouvrir les slides. Si l'argument se comprend,
le deck tient. Sinon, le problème est dans le plan, et aucune mise en page ne le corrigera.

Deux idées dans un titre (« et », « mais aussi ») font en général deux slides.

## 3. L'anatomie d'une slide

1. **Surtitre** : le sujet, en 2 à 5 mots, dans la couleur d'accent.
2. **Titre** : la conclusion. Il nomme son sujet, sans s'appuyer sur le surtitre.
3. **Preuve** : un graphique, un tableau, un schéma ou un texte structuré. Une seule, qui occupe la zone.
4. **Annotation** facultative : ce que l'œil doit remarquer.

La source va dans le pied de page. Quatre niveaux de texte au plus, cartes comprises.

## 4. Choisir la preuve

Partir de la question à laquelle la slide répond, jamais de la forme. La table est dans `catalogue.md`,
section 1. Un chiffre seul se montre en grand. Trois chiffres comparables forment une rangée. Une liste de
puces signale presque toujours une relation qui n'a pas été trouvée : ordre, comparaison, cause, partie d'un
tout.

Pour un graphique : les barres partent de zéro, les valeurs sont écrites sur la donnée, une seule couleur
attire l'œil (celle dont parle le titre), le reste est gris. Pas de 3D, pas de double axe, pas de camembert de
plus de 3 parts.

## 5. La densité dépend de l'usage

| Usage | Texte |
|---|---|
| Projeté devant une salle | Une idée, un chiffre ou une image. Le reste se dit |
| Présenté autour d'une table | Titre complet, une preuve, une annotation |
| Lu seul | Le titre et la preuve se suffisent. Les phrases restent courtes |
| Annexe, référence | Plus dense, si tout suit le même gabarit |

## 6. Les chiffres

- Chaque chiffre a une source, un périmètre et une date. Sinon il ne sort pas.
- Le même chiffre est écrit de la même façon dans tout le deck.
- Un chiffre repris d'une autre slide garde sa réserve et son dénominateur.
- Ce qui est estimé est dit estimé. Ce qui manque s'écrit « [à compléter] », jamais une valeur plausible.
- Les réserves se regroupent sur une slide d'hypothèses, pas en petites notes partout.

## 7. La fin du deck

La dernière slide dit ce que l'on attend du lecteur : une décision, une date, un responsable. « Merci » et
« Des questions ? » n'apportent rien.

## 8. Le ton

Simple et factuel. Les mots du métier du lecteur. Pas de superlatif, pas de slogan, pas de jargon importé. La
liste des tournures à éviter est dans `.claude/agents/relecteur-redaction.md`, la voix de l'entreprise est
dans `marque/marque.json`.
