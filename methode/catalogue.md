# Catalogue des patrons

Un **patron** est un squelette : une géométrie, un type de preuve, un contrat de contenu. Une **variante** garde
le squelette et le contrat avec un autre contenu. Si le contenu oblige à casser le contrat, c'est un autre patron.

- Section 1 : partir de la question, trouver le patron.
- Section 2 : les patrons construits. **Leur contrat est dans `systeme/templates.html`**, au-dessus de chaque exemple.
- Section 3 : les patrons qui ont un contrat mais pas encore de mise en page.
- Section 4 : les variantes utiles. Section 5 : les formes refusées. Section 6 : des recettes de deck.

## 1. La question avant la forme

| Il faut montrer… | Patron | État |
|---|---|---|
| la réponse de tout le deck | STR-02 | gabarit 26 |
| une offre, en couples clé et valeur | STR-06, fiche offre | gabarit 24 |
| le cadre factuel d'une mission ou d'un projet | STR-06 | partir du gabarit 24, sans l'illustration |
| ce que l'on attend du lecteur | STR-05 | gabarit 10 |
| une idée et le chiffre qui la prouve | ARG-01 | gabarit 2 |
| 3 ou 4 chiffres de même périmètre | ARG-02 | gabarit 20 |
| trois termes d'une même famille, chiffrés | ARG-03 | gabarit 4 |
| trois volets d'une réponse, sans chiffre | ARG-04 | gabarits 5 et 36 |
| une voix qui le dit mieux que nous | ARG-05 | gabarits 7 et 15 |
| ce que prouve une capture d'écran ou une photo | ARG-06 | contrat seul |
| un classement | DON-01 | gabarit 12 |
| deux mesures de même unité par entité | DON-01, appariée | gabarit 13 |
| une tendance | DON-02 | gabarits 27 et 33 |
| ce qui explique l'écart entre deux totaux | DON-03 | gabarits 28 et 32 |
| la composition d'un total | DON-04 | contrat seul |
| des chiffres à lire ligne par ligne, avec un total | DON-05 | gabarits 29 et 30 |
| où se concentrent les manques dans une grille | DON-06 | contrat seul |
| ce qui se perd d'étape en étape | DON-07 | contrat seul |
| l'état d'un service sur quelques indicateurs | DON-08 | contrat seul |
| la relation entre deux mesures | DON-09 | contrat seul |
| la même mesure sur 4 à 8 entités | DON-10 | gabarit 34 |
| l'étalement d'une mesure, quand la moyenne trompe | DON-11 | gabarit 35 |
| des éléments de même nature sur 2 ou 3 angles | CMP-01 | gabarits 6, 16 et 39 |
| un même sujet dans deux états, ou dedans et dehors | CMP-02 | gabarits 21 et 31 |
| un choix entre options, et celle que l'on recommande | CMP-03 | contrat seul |
| un arbitrage sur deux critères | CMP-04 | contrat seul |
| des niveaux ordonnés | CMP-05 | gabarit 19 |
| une séquence de phases | TPS-01 | contrat seul |
| qui fait quoi, semaine par semaine | TPS-02 | contrat seul |
| des événements datés | TPS-03 | gabarit 14 |
| comment une chose fonctionne, à chaque fois | SYS-01 | gabarit 37 |
| ce qui repose sur quoi | SYS-02 | gabarits 17 et 18 |
| ce qui communique avec quoi | SYS-03 | contrat seul |
| pourquoi, par décomposition | SYS-04 | contrat seul |
| qui passe la main à qui | SYS-05 | gabarit 38 |
| ce qui existe et ce qui manque, bloc par bloc | SYS-06 | gabarit 41, montré sur des comptes clients |
| une construction tranche par tranche | SYS-08 | gabarit 22 |
| chaque composant d'un système, au même format | SYS-09 | gabarit 23 |
| qui fera le travail, et pourquoi ces personnes | PER-01 | contrat seul |
| qui est dans quelle équipe, avec quels comptes | PER-02, par équipe | gabarit 40 |
| quelles unités dépendent de quelle unité | PER-02, arbre d'unités | gabarit 42 |
| la chaîne hiérarchique entre des personnes | PER-02 | partir du gabarit 42, une personne par carte |
| qui est responsable de quoi | PER-03 | contrat seul |
| ce que la mission a trouvé | LIV-01, LIV-02 | contrat seul |
| où se situent les risques | LIV-03 | contrat seul |
| l'écart entre le niveau actuel et la cible | LIV-04 | contrat seul |
| ce qu'il faut faire, dans quel ordre, par qui | LIV-05 | contrat seul |

## 2. Les patrons construits

28 patrons, 42 gabarits. Le numéro est la position dans `systeme/templates.html`, la même que dans les images
`rendus/patrons/slide-NN.png`.

| Famille | Gabarits |
|---|---|
| Structure (STR) | 1 couverture · 25 couverture co-marquée · 26 synthèse exécutive · 11 sommaire · 8 garde d'annexe · 9 intercalaire illustré · 24 fiche offre · 10 clôture et demande |
| Argument (ARG) | 2 énoncé et chiffre héros · 3 définition illustrée · 20 rangée de chiffres clés · 4 trois cartes · 5 trois colonnes illustrées · 36 colonnes de liste · 7 citation · 15 citation avec portrait |
| Données (DON) | 12 barres · 13 barres appariées · 27 évolution en colonnes · 33 courbe · 28 cascade double · 32 cascade avec encart · 29 tableau de chiffres · 30 matrice de scénarios · 34 petits multiples · 35 distribution |
| Comparaison (CMP) | 6 tableau de lignes · 16 matrice de valeur · 39 matrice d'affectation · 21 deux colonnes contrastées · 31 journal des modifications · 19 échelle ordonnée |
| Temps (TPS) | 14 frise chronologique |
| Processus et système (SYS) | 37 processus en étapes · 17 couches · 18 couches détaillées · 38 couloirs · 41 grille de blocs · 22 tranches verticales · 23 fiche composant |
| Personnes (PER) | 40 organigramme par équipe · 42 arbre d'unités |

Règles communes : 4 niveaux de texte au plus, un surtitre de 2 à 5 mots, un titre qui nomme son sujet, l'accent
sur l'élément dont parle le titre.

## 3. Les patrons à construire

Le contrat est prêt, la mise en page ne l'est pas. Marche à suivre : skill `deck`, « Construire un patron
manquant ». Mettre ensuite à jour la section 1. **Les premiers à construire** pour une entreprise qui fait des
propositions et des comités : TPS-01, CMP-03, TPS-02, PER-01.

#### TPS-01 · Phases
- **Intention** : une séquence de phases, ce que chacune produit et quand.
- **Pas pour** : un planning à la semaine (TPS-02), des étapes qui se répètent (SYS-01), le passé (TPS-03).
- **Contrat** : 3 à 5 phases en colonnes. Par phase : nom de 4 mots maximum, durée, 3 lignes au plus, aux mêmes intitulés partout (objectif, livrables, jalon). 12 mots par cellule. Une phase en accent si le titre en parle. Titre de 12 mots maximum : la logique de la séquence.
- **Densité** : 4 niveaux.

#### TPS-02 · Planning
- **Intention** : quelles activités se déroulent quand, et les jalons.
- **Pas pour** : une logique de phases sans calendrier (TPS-01).
- **Contrat** : 8 lignes et 12 colonnes de temps au plus. Barres, 5 jalons en losange au plus, libellés de 3 mots. Les instances de pilotage sur une ligne à part. Titre : la durée totale et le point critique.
- **Densité** : 3 niveaux, 4 avec une annotation.

#### CMP-03 · Options et recommandation
- **Intention** : un choix entre options, et celle que l'on recommande.
- **Pas pour** : une comparaison sans recommandation (CMP-01), des concurrents nommés (N10).
- **Contrat** : 2 ou 3 options en colonnes, 4 si l'une est « ne rien faire ». 3 à 5 critères en lignes, chacun sur un seul axe. Cellule : pastille ou 8 mots. Une option marquée « recommandée », bordure en accent. Titre de 14 mots maximum : la recommandation et sa raison principale.
- **Densité** : 4 niveaux.

#### CMP-04 · Matrice 2 × 2
- **Intention** : un arbitrage entre éléments sur deux critères (effort et impact, valeur et faisabilité).
- **Pas pour** : des risques (LIV-03), deux mesures continues (DON-09).
- **Contrat** : 2 axes aux pôles nommés en 3 mots. 4 à 10 éléments, libellés en 4 mots. Un quadrant en accent, celui du titre. Jamais de 3 × 3.
- **Densité** : 4 niveaux.

#### PER-01 · Équipe projet
- **Intention** : qui fera le travail, et pourquoi ces personnes.
- **Contrat** : 3 à 6 personnes. Par personne : nom, rôle dans la mission (4 mots), allocation, 2 preuves de 10 mots au plus. Des photos pour toutes ou pour aucune. Titre : pourquoi cette équipe.
- **Densité** : 4 niveaux par personne, 2 sur la slide.

#### PER-03 · Responsabilités (RACI)
- **Intention** : qui est responsable de quoi.
- **Contrat** : 8 activités et 6 acteurs au plus. Cellule : R, A, C ou I. Exactement un A par ligne. Activité de 6 mots, acteur de 2 mots.
- **Densité** : 3 niveaux.

#### ARG-06 · Capture annotée
- **Intention** : ce que prouve une capture d'écran ou une photo.
- **Pas pour** : illustrer une ambiance (N15).
- **Contrat** : une seule capture. 3 annotations numérotées au plus, 10 mots chacune. Données personnelles et confidentielles masquées. Titre : ce que la capture prouve.
- **Densité** : 3 niveaux.

#### DON-04 · Composition
- **Intention** : de quoi un total est fait.
- **Contrat** : une barre à 100 %, ou 4 barres empilées au plus pour comparer. 5 segments au plus, « autres » sous 10 %. Libellé et pourcentage sur ou à côté de chaque segment.
- **Densité** : 4 niveaux.

#### DON-06 · Carte de chaleur
- **Intention** : où se concentrent les manques dans une grille à deux entrées.
- **Contrat** : 10 lignes et 8 colonnes au plus. 3 à 5 classes ordonnées, légende sur une ligne. Cellule : couleur et code de 3 caractères. Lignes triées. Rouge pour la classe critique seulement. Titre : la zone de concentration.
- **Densité** : 4 niveaux.

#### DON-07 · Entonnoir
- **Intention** : ce qui se perd d'une étape à la suivante.
- **Contrat** : 3 à 5 étapes, largeur proportionnelle au volume, volume et taux de passage à chaque étape. Une étape en accent.
- **Densité** : 4 niveaux.

#### DON-08 · Tableau de bord
- **Intention** : l'état d'un service sur 4 à 6 indicateurs, et celui qui a bougé.
- **Contrat** : 4 à 6 tuiles. Par tuile : indicateur de 4 mots, valeur, écart à la période précédente ou à la cible, courbe de 12 points. Une tuile en accent, celle du titre.
- **Densité** : 4 niveaux.

#### DON-09 · Nuage de points
- **Intention** : la relation entre deux mesures continues.
- **Contrat** : 30 points au plus, 5 nommés au plus, une droite de tendance ou un seuil.
- **Densité** : 4 niveaux.

#### SYS-03 · Schéma d'architecture
- **Intention** : ce qui communique avec quoi, à travers quelles frontières.
- **Pas pour** : une pile de dépendances (SYS-02), un inventaire (SYS-06).
- **Contrat** : 12 boîtes, 3 zones et 15 flèches au plus. Libellé de 3 mots. 3 annotations numérotées au plus. Un chemin en accent. Les flèches se tracent avec le moteur de fils de `slides.js` (voir son en-tête et le gabarit 38).
- **Densité** : 4 niveaux.

#### SYS-04 · Arbre logique
- **Intention** : pourquoi, en décomposant une question ou un chiffre.
- **Contrat** : une racine, 2 à 4 branches, 12 feuilles au plus, deux niveaux sous la racine. Chaque niveau sans recouvrement ni oubli. Nœud de 6 mots. Un chemin en accent.
- **Densité** : 4 niveaux.

#### LIV-01 · Synthèse des constats
- **Intention** : ce que la mission a trouvé, en une slide.
- **Contrat** : en haut, 4 compteurs de gravité. En bas, 3 à 5 constats : identifiant, 15 mots, pastille de gravité. Rouge pour « critique » seulement. Titre de 14 mots maximum : le verdict d'ensemble.
- **Densité** : 4 niveaux.

#### LIV-02 · Fiche constat
- **Intention** : un constat, son effet, sa preuve et sa correction.
- **Contrat** : 5 champs fixes : constat, effet en langage métier, preuve, recommandation à l'infinitif, cotation. 2 phrases au plus par champ. Titre : le constat en une phrase.
- **Densité** : 4 niveaux. Slide lue plus que projetée.

#### LIV-03 · Matrice de risques
- **Intention** : où se situent les risques, en vraisemblance et en gravité.
- **Contrat** : grille 4 × 4 ou 5 × 5 aux échelles libellées. 12 risques numérotés au plus, légende à droite de 8 mots par entrée. 3 zones pâles. Titre : combien de risques inacceptables, et lequel domine.
- **Densité** : 4 niveaux.

#### LIV-04 · Écart à la cible
- **Intention** : l'écart entre le niveau actuel et la cible, domaine par domaine.
- **Pas pour** : une toile d'araignée (N7).
- **Contrat** : 10 domaines au plus. Par ligne, un point actuel gris et un point cible en accent, reliés, valeurs affichées. Échelle montrée une fois. Tri par écart décroissant. Titre : où l'écart est le plus grand.
- **Densité** : 4 niveaux.

#### LIV-05 · Plan d'actions
- **Intention** : ce qu'il faut faire, dans quel ordre, et qui le porte.
- **Contrat** : 8 actions au plus. Colonnes fixes : action à l'infinitif (12 mots), priorité, effort, porteur (un rôle), échéance, constat d'origine. Tri par priorité. Titre : ce que les premières actions obtiennent.
- **Densité** : 3 niveaux.

## 4. Les variantes

Même squelette et même contrat que le parent. Seul le contenu change.

| Parent | Variante | Ce qui change |
|---|---|---|
| STR-01 | Livrable, formation, deck interne | Le rail : client, mission, version ; ou durée, public, prérequis ; ou auteur, date, statut |
| STR-02 | Pourquoi nous | Chaque argument est un différenciateur, chaque preuve un fait vérifié |
| STR-02 | Objectifs de formation | Les arguments commencent par « Vous saurez… » |
| STR-05 | Clôture de proposition, de comité, d'événement | La demande : une décision et sa date ; les décisions à prendre en séance ; un rendez-vous |
| STR-06 | Périmètre et méthode | Objets, dates, approche, exclusions |
| STR-06 | Hypothèses et limites | Le seul endroit où vont les réserves |
| STR-06 | Fiche projet | Responsable, budget, statut, prochaine décision |
| ARG-01 | Cas client | Titre : le résultat. Chiffre : le résultat mesuré. Client anonymisé sauf accord écrit |
| ARG-02 | L'entreprise en chiffres | Une seule slide, une seule source, jamais dans les trois premières d'une proposition |
| ARG-03 | Formules d'offre | 3 formules ordonnées, le prix en chiffre, une recommandée |
| ARG-05 | Verbatim d'entretien | Attribution par fonction, sans le nom |
| DON-01 | Position face aux pairs | L'entreprise en accent, les pairs anonymisés |
| DON-02 | Colonne fantôme (`.ghost`) | Une valeur qui existe mais n'est pas due : offerte, reportée |
| DON-05 | Proposition financière | Lots, jours, taux, montant, total, 3 hypothèses au plus en note |
| CMP-01 | Compréhension du besoin | Colonne 1 : citation du cahier des charges. Colonne 2 : ce qui en est retenu |
| CMP-01 | Références, risques et parades, glossaire | Les colonnes |
| CMP-02 | Avant et après, inclus et exclu, points forts et axes de progrès | Les en-têtes. Frontière sans flèche : classe `bound` |
| CMP-05 | Échelle de maturité | 5 niveaux, un critère observable par niveau |
| TPS-03 | Chronologie d'incident | Heures, espacement proportionnel au temps |
| SYS-01 | Méthode d'intervention | La sortie de chaque étape est un livrable |
| SYS-02 | Pilotage de projet | 3 instances empilées, colonne d'attribut : fréquence |
| SYS-06 | Carte de l'offre, écosystème | Statut par couleur, 3 classes au plus |

## 5. Les formes refusées

Chacune produit du remplissage par construction, quel que soit l'auteur.

| # | Forme | Pourquoi | À la place |
|---|---|---|---|
| N1 | Sommaire de plus de 5 entrées, ou avec numéros de page | Il liste des sujets, pas un argument | STR-03, ou rien sous 15 slides |
| N2 | « Merci », « Des questions ? » | Une slide sans demande | STR-05 |
| N3 | Mur de logos | Aucun message, aucune hiérarchie | SYS-06, ou un cas client |
| N4 | Slide « Contexte » générique | Du texte correct que personne n'a demandé, qui retarde la réponse | STR-02, puis le contexte propre au lecteur |
| N5 | Défilé de menaces ou d'urgences | Lu comme une tactique de peur | ARG-01 sur ce qui touche le lecteur |
| N6 | SWOT | Quatre listes sans conclusion, deux axes mélangés | STR-02 ou CMP-04 |
| N7 | Toile d'araignée | La surface déforme, l'ordre des axes est arbitraire | LIV-04 |
| N8 | Camembert de plus de 3 parts, 3D, double axe | Illisibles ou trompeurs | DON-04, DON-01 |
| N9 | Cercles de taille de marché | Des chiffres invérifiables | ARG-01 avec un chiffre sourcé |
| N10 | Tableau de coches contre des concurrents nommés | Les coches se remplissent toujours en notre faveur | CMP-03 |
| N11 | Grille d'icônes et de mots (valeurs, secteurs) | Une icône et un nom ne prouvent rien | DON-01 avec un chiffre, ou une phrase |
| N12 | Nuage de pastilles | Rien ne dit laquelle compte | SYS-06, ou couper |
| N13 | Portrait et citation en marge d'un contenu | Deux niveaux sans rapport avec le titre | ARG-05, sur sa propre page |
| N14 | « À retenir » qui répète les titres | Redite à l'échelle du deck | STR-02 en ouverture. Exception : fin d'un module de formation |
| N15 | Image d'ambiance | Une image sans preuve | ARG-06 si l'image prouve ; une illustration de concept aux emplacements prévus |
| N16 | Paragraphe de présentation pleine page | Personne ne lit cinq lignes projetées | STR-04 ou STR-02 |
| N17 | Cycle décoratif | La forme affirme une boucle qui n'existe pas | SYS-01 |
| N18 | Tableau de bord de plus de 6 tuiles | Tout a le même poids | DON-08 |

S'y ajoutent trois habitudes : montrer la même donnée en texte puis en graphique, poser un chiffre sans idée,
placer un avertissement au milieu du deck.

## 6. Recettes

Un point de départ, pas un modèle à remplir. Les patrons en *italique* sont à construire.

- **Comité de direction, 6 à 10 slides** : STR-01, STR-02, ARG-02 ou DON-02, *CMP-03*, DON-05, *TPS-01*, STR-05.
- **Proposition commerciale, 10 à 15 slides** : STR-01, STR-02, CMP-01 compréhension du besoin, CMP-02 inclus et exclu, SYS-01 méthode, *TPS-01*, *TPS-02*, *PER-01*, CMP-01 références, DON-05, STR-05.
- **Restitution de mission, 8 à 15 slides** : STR-01, STR-02, STR-06 périmètre, *LIV-01*, DON-01 ou DON-11, *LIV-04*, *LIV-05*, STR-05.
- **Revue de service, 5 à 8 slides** : STR-01, ARG-02 ou *DON-08*, DON-02, DON-01, CMP-01, STR-05.
- **Présentation d'entreprise, 6 à 10 slides** : STR-01, ARG-02, TPS-03, SYS-06 carte de l'offre, ARG-01 cas client, ARG-05, STR-05.
- **Module de formation, 10 à 20 slides** : STR-01, STR-02 objectifs, ARG-01 définition, SYS-01, CMP-05, STR-06 consigne, STR-02 à retenir, STR-05.
