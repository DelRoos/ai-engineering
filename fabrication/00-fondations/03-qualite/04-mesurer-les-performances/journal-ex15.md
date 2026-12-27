# Exercice 0.3-ex15 — Tenir en mémoire

Dossier : `00-fondations/03-qualite/exercices/15-tenir-en-memoire/` ; objectif O5 ; difficulté 2.
Rédigé le 27 décembre 2026. Leçon entraînée : `memoire-programme` (4.3). Aucun réseau, aucune dépendance.

## Choix

- Dix stations du Burkina Faso (noms de vraies villes), relevés inventés et annoncés comme tels.
- Le starter donne le bon résultat, mais garde tout à trois endroits : `read_readings` (deux listes), une liste de
  nombres par station, une liste de jours. Mettre seulement `yield` dans la lecture ne suffit donc pas.
- `make_rain.py` crée les données (83 Ko et 413 Ko) : rien de lourd dans le dépôt. Fichiers identiques en 3.12, 3.14, 3.15.
- `make_rain.py` et `measure.py` sont seulement dans `starter/` : la solution n'en a pas besoin, et ils ne sont pas jugés.
- Trace demandée : les deux pics de `total_by_station` avec le code de départ. Ils sont stables (tableau). Les pics
  d'après correction changent avec la version de Python (0,05 ou 0,18 Mo) : l'énoncé dit de ne pas les noter.

| Code de départ, Mo | 3.12.16 | 3.14.8 | 3.15.0 | Accepté |
| --- | --- | --- | --- | --- |
| 1 an | 1,12 | 1,25 | 1,25 | 1,0 à 1,45 |
| 5 ans | 5,54 | 5,66 | 5,66 | 5,0 à 6,3 |

Relevés identiques dans un pty et en sortie redirigée.

## Contrôle

- Chaque fonction : neuf petits fichiers calculés à la main, puis résultat et pic sur deux fichiers fabriqués
  (237 Ko, 12 001 relevés ; 1,2 Mo, 60 001 relevés). Le résultat est jugé d'abord, dans le même test.
- Jugé : la croissance du pic, 60 000 octets au plus. Ni la valeur, ni la durée.
- Pendant la mesure, `start`, `stop`, `reset_peak` et `clear_traces` ne font rien dans le code de l'apprenante : une
  mesure oubliée est acceptée, une remise à zéro du pic ne cache rien.
- Le petit fichier dépasse 128 Ko, la taille du buffer depuis la version 3.14.

| Pic en octets, petit puis grand fichier | 3.12.16 | 3.14.8 | 3.15.0 |
| --- | --- | --- | --- |
| solution, `total_by_station` | 39 813 / 39 797 | 166 721 / 166 705 | 166 610 / 166 594 |
| solution, `wettest_day` | 39 597 / 39 573 | 166 561 / 166 545 | 166 450 / 166 434 |
| départ, `total_by_station` | 3 682 921 / 18 422 609 | 3 763 558 / 18 422 253 | 3 763 439 / 18 422 134 |
| buffer de 1 Mio | 1 083 394 / 1 083 378 | 1 083 342 / 1 083 318 | 1 083 223 / 1 083 199 |
| triche la plus légère (entiers de Dori) | +199 518 | +199 518 | +199 518 |

Marge : lecture ligne par ligne, 24 octets d'écart au plus ; limite 60 000 ; triche la plus légère 199 518.

## Variantes jouées (copies temporaires ; `variantes.py` du dossier d'essai)

57 variantes, toutes conformes avec 3.12.16, 3.14.8 et 3.15.0 (solution en place, tests définitifs).

- Justes, 16 acceptées : `split`, boucle directe avec `DictReader` et `try/except`, `readline` dans un `while`, `Counter`
  et `max` d'un générateur, `defaultdict` et `csv.reader`, plusieurs passages, paquets de 1 000 lignes, `open` sans `with`,
  buffer de 1 Mio, `tracemalloc` oublié dans le code, `print` du bilan, un meilleur jour par station ; notes de 3.12,
  arrondies ou annotées d'un type.
- Fausses, 41 refusées : code de départ, `list` et `sorted` du générateur, générateur sur une liste, listes par station,
  jours en liste, `readlines`, `read`, `read_text`, `del` tardif, entiers seuls, dates gardées, pic remis à zéro, suivi
  arrêté ; zéro ignoré, égalité, négatif, panne (3), première ligne perdue, fichier vide, `strip` oublié, lecture
  tronquée, `best` à 0, totaux faux (2), station non filtrée, `return` dans la boucle, `yield` du total, générateur
  épuisé, syntaxe, fonction renommée, réponses vides (2) ; notes vides, avec virgule, en texte, prises après, inversées,
  illisibles.
- Défaut trouvé et corrigé : une note annotée (`PEAK_ONE_YEAR: float = 1.25`) était refusée.
- 50 versions altérées de la solution et réponses bidon (fonctions `mutants` et `tricheries` de `check.py`, dans le
  dossier d'essai, 3.15) : toutes refusées.

## Mesures

- `check.py --cible solution`, 10 fois de suite : 10 réussites, 5,4 à 9,1 s, charge 29 à 87. Pas de mesure machine calme.
- Starter : 4 `failed`, aucun `passed`. `ruff check` et `ruff format --check` : verts.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Énoncé non essayé sous Ubuntu.

## Limites

- Une boucle sans fin n'est arrêtée que par la limite de 120 s de `check.py`, sans message propre à l'exercice.
- `tracemalloc` ne voit pas la mémoire réservée hors de Python (`mmap`, bibliothèque externe).
- Les deux notes ne prouvent pas que `measure.py` a été lancé : l'énoncé le dit.
