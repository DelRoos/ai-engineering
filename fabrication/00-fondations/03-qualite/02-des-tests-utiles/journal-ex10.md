# Exercice 0.3-ex10 — Bilan : le test d'abord

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçons entraînées : `tdd`, avec `bons-tests`,
`pytest-raises` et `couverture`. Aucun réseau, aucune dépendance nouvelle.

## La règle

Moto-taxi à Cotonou, prix inventés : 150 FCFA de prise en charge, 100 par kilomètre entamé, 200 de supplément
de nuit (départ de 22 h inclus à 5 h exclu), de 1 à 15 000 m. Cinq sortes de bords. L'énoncé donne le nombre
de bords, pas leur liste. L'heure est supposée valable : un second refus aurait allongé l'exercice sans idée neuve.

## Conception

- **Ses tests** : un seul pytest imbriqué. `versions/ride.py` contient la règle juste et 15 versions fausses ;
  le plugin `versions/rejoue.py` (fixture `autouse` paramétrée) rejoue chaque test avec chaque version. Écart
  avec le modèle « un lancement par version » : moins cher, et les deux voisins de chaque bord sont exigés.
- Noms, nombre et forme des tests libres (classe, boucle, fixture, `import ride`). Seuls sont imposés les
  fichiers et `compute_fare`. Un test vert avec toutes les versions est refusé (« ne vérifie rien »).
- **Son code** : 21 prix calculés à la main et 6 refus, dans un fil à part, abandonné après 10 s (boucle sans fin).
  Il est jugé même si ses tests sont incomplets ; pas s'il n'y a aucun test (« commence par là »).
- Chaque message commence par `TES TESTS` ou `TON CODE`.
- L'ordre « test d'abord » n'est pas vérifiable : l'énoncé le dit.

## Versions fausses

Prise en charge, prix du kilomètre, supplément ; kilomètre entier compté en trop, premier mètre du kilomètre
suivant offert ; nuit dès 21 h, dès 23 h, finie à 4 h, finie à 6 h ; 1 m refusé, 0 m accepté, 15 000 m refusés,
15 001 m acceptés ; autre exception que `ValueError` ; tout faux (renvoie 0, ne refuse rien).

## Variantes jouées (copies temporaires, `check.py`)

40 variantes, toutes avec le résultat voulu.

- Acceptées (4) : fonctions séparées, classe, boucle `for`, arguments nommés, `math.ceil` et `not 5 <= h < 22` ;
  `import ride`, fixture, double `parametrize`, `try/except/else`, `% 1000` et liste d'heures ; boucle `while` ; `print` en plus.
- Refusées, tests (23) : un bord manquant (10) ; refus lointains ; `raises(Exception)` ; attendu faux ; `assert` oublié ;
  test vide ; `skip` ; imports oubliés (2) ; constante importée ; syntaxe ; noms différents ; ligne incomplète ; aucun test.
- Refusées, code (13) : non écrit ; `// 1000` ; `// 1000 + 1` ; `and` ; `<= 5` ; `> 22` ; 0 accepté ; `print` sans
  `return` ; `return` au lieu de `raise` ; syntaxe ; supplément par kilomètre ; boucle sans fin ; dictionnaire des cas testés.

Après la retouche de trois messages, seules les 4 acceptées et 7 refusées ont été rejouées.

## Contrôles

- `check.py --cible solution` : 9 réussis, 10,8 s (charge 82) , 12,9 s (charge 24 à 45), 16,3 s (charge 72), 8 cœurs ; 7,8 s de temps
  processeur. Jamais mesuré sur machine calme : l'objectif de 10 s reste à confirmer.
- Starter : 9 échecs, un seul message, aucun test réussi.
- Contrôles statiques de `check.py` (fuite, messages, secrets, documentation, ruff), appelés seuls : aucun constat.
- Mutants de `ride.py` joués en mémoire contre les seuls cas cachés : 24 sur 24 repérés.
- `ruff check` et `ruff format --check` : verts.
- Sorties de l'énoncé relevées avec Python 3.14.8, `COLUMNS=80`.

## Limites

- Un test qui appelle `compute_fare` hors d'une fonction de test ou dans une fixture de module ne voit que la
  version juste : il serait refusé. Classe `unittest.TestCase` : non essayée, non enseignée.
- La couverture demandée à l'étape 4 n'est pas contrôlée (pas de pytest-cov dans `check.py`).
- `check.py --production` : non lancé, à la demande de l'intégrateur. Mutants équivalents prévus dans
  `solution/test_ride.py` : 5 300 → 5 301, 1 200 → 1 201, et les heures de jour (10 → 11, 14 → 15).
  Dans `ride.py`, aucun prévu.
