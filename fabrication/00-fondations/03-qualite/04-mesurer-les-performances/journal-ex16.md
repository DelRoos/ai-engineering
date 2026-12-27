# Exercice 0.3-ex16 — Bilan : accélérer un bilan

Dossier : `00-fondations/03-qualite/exercices/16-bilan-accelerer-un-bilan/` ; objectif O5 ; difficulté 2.
Rédigé le 27 décembre 2026. Leçons entraînées : `timeit` (4.4), `optimiser-boucles` (4.5), et `profiler-code` (4.2).
Aucun réseau, aucune dépendance.

## Choix

- Un marché de Lubumbashi (RDC), francs congolais ; marché, ventes et règles inventés et annoncés comme tels.
- Rapport par vendeur : total, meilleur produit, au-dessus de la moyenne du marché ou non. Ce n'est pas la copie de
  `client_report.py` : un dictionnaire de totaux ne suffit pas, il faut grouper ou tenir un second niveau par produit.
- Lenteurs du départ : `sales.csv` relu trois fois par vendeur (caché dans les fonctions appelées) et `vendors.csv` une
  fois ; moyenne refaite pour chaque vendeur ; vendeurs x ventes ; ventes x ventes pour le meilleur produit.
- Sortir la moyenne de la boucle crée une division par zéro sans vendeur inscrit : piège voulu, règle dans l'énoncé.
- `market_data.py` (lecture) est donné et à ne pas modifier : c'est le point d'accroche des espions, dit dans l'énoncé.
- `make_data.py` crée les données (16 Ko en tout) : fichiers identiques en 3.12 et 3.14.
- Trois tests fournis, verts au départ. L'énoncé dit qu'ils ne couvrent pas toutes les règles, sans dire lesquelles.
  Leur échappent : vendeur sans vente, égalité de produits, vendeur de passage, aucune vente, aucun vendeur.
- `>` et `diff` ne sont pas enseignés avant : l'énoncé explique les deux.
- Question sur la 4.4 : une seule réponse, 0,12 ms ((2,4 - 0,9) x 80 microsecondes). « Garder ou non » n'est pas notée.

## Contrôle

- Ordre : tests de l'apprenante (deux pytest imbriqués, en parallèle, `lancer_tests.py` copié tel quel), puis sept petits marchés
  calculés à la main, puis lectures et opérations sur 40 et 160 vendeurs (rapport vérifié aussi sur ces marchés).
- Second pytest imbriqué : `build_report` y renvoie un texte absurde, et un test qui reste vert est refusé. Ajouté après
  un défaut trouvé avec les versions altérées : un test vidé passait.
- Lectures : 2 au plus par fichier. On prend le plus grand de deux nombres : appels de `read_…`, ouvertures vues par
  `sys.addaudithook` (un `open` direct est donc compté).
- Opérations (`spies.py`) : valeur lue dans une vente, texte comparé ou haché, addition ou comparaison de montants. Un
  total reste un espion : refaire `sum(totals.values())` à chaque tour se voit.
- Jugé : le marché est 4 fois plus grand, les opérations 5 fois au plus. Aucune durée.
- `count_work.py` compte de la même façon, avec deux ventes par vendeur comme le contrôle. Une première version, avec
  toutes les ventes, affichait x 5,0 pour une réponse que le contrôle refusait : corrigé.

| Version | Opérations, 40 puis 160 vendeurs | Croissance |
| --- | --- | --- |
| départ | 33 056 / 516 224 | x 15,6 |
| une lecture, boucles gardées | 20 080 / 310 720 | x 15,5 |
| ventes filtrées pour chaque vendeur | 7 560 / 107 040 | x 14,2 |
| recherche dans une liste de vendeurs | 6 000 / 81 600 | x 13,6 |
| moyenne dans la boucle, montants extraits | 4 520 / 56 480 | x 12,5 |
| moyenne dans la boucle, somme des totaux | 3 400 / 32 800 | x 9,6 |
| justes (8 écritures) | 720 à 2 032 / 2 880 à 8 128 | x 4,0 |

## Variantes jouées (copies temporaires ; `variantes.py` du dossier d'essai)

- Avec le contrôle définitif, 3.12.16 : 59 variantes, 15 justes acceptées, 44 fausses refusées, aucun écart.
- Avec 3.14.8 et 3.15.0 : 56 variantes sans écart, **avant** l'ajout du second pytest imbriqué. Après cet ajout, un extrait
  de 17 rejoué en 3.14.8, sans écart. Le passage des deux pytest en parallèle a été rejoué en 3.12 (59 variantes) et en 3.15
  (10 passages de la solution).
- Justes : `Counter`, `defaultdict`, clé double, groupement puis double boucle du départ sur le petit groupe, deux
  lectures par fichier, tri et `groupby`, copie en tuples, chronomètre oublié ; tests fournis seuls ; test ajouté sur une
  fonction de l'apprenante ; `GAIN_MS` écrit en nombre ou en calcul.
- Fausses : départ, et chaque lenteur laissée seule (tableau), groupement refait dans la boucle, fichier relu ou ouvert à
  la main, lecture sans `market_data` ; total jamais remis à zéro, vendeur sans vente (3), égalité (2), `>=`, vendeur de
  passage ou vendeur sans vente hors moyenne, division par zéro, meilleure vente au lieu du produit, `None` remplacé, type
  du rapport (2), état gardé entre deux appels, fonction renommée, syntaxe, réponse en dur ; test supprimé, vidé, sans
  `assert`, attendu faux ; dix valeurs fausses de `GAIN_MS`.
- 92 versions altérées de `solution/` (fonctions `mutants` et `tricheries` de `check.py`, un échantillon pour le fichier
  de tests) : 91 refusées. La survivante, `totals.get(product, 1)`, est équivalente : chaque produit gagne 1, l'ordre reste.

## Mesures (27 décembre 2026)

- `check.py --cible solution`, 10 fois de suite, contrôle définitif : 10 réussites, 3,2 à 5,1 s, charge 8 à 17. Avant la mise
  en parallèle : 10 réussites, 4,0 à 22,8 s, charge 4 à 23.
- Programme de départ, 3.12, charge 7 : 1,24 à 1,32 s. Sous forte charge : 3,4 à 4,1 s.
- `ruff check` et `ruff format --check` : verts. Starter : 3 `failed`, aucun `passed`.
- Même rapport affiché par le départ et la solution, 80 lignes, en 3.12 et 3.14.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Énoncé non essayé sous Ubuntu.

## Limites

- Des données recopiées en `str` et `int` simples, puis des boucles imbriquées sur ces copies : non comptées.
- Un travail fait en C sur des copies simples n'est pas compté non plus.
- Le contrôle ne voit ni l'ordre suivi, ni la mesure, ni l'usage de `cProfile` : l'énoncé le dit pour l'ordre et les durées.
- Les cas cachés affichent la ligne attendue : l'apprenante peut corriger d'après le message, sans écrire de test.

