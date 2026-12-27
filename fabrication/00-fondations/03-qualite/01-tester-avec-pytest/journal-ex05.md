# Exercice 0.3-ex05 — Bilan : tester et corriger les frais d'un collègue

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçons entraînées : tout le chapitre,
surtout `parametrize`, `bons-tests` et `pytest-raises`. Aucun réseau, aucune dépendance nouvelle.

## La grille et les deux bugs

Grille inventée (guichet de Garoua) : de 1 000 à 400 000 FCFA inclus ; forfait de 100 FCFA jusqu'à 10 000
inclus ; au-dessus, 1,5 % arrondi au FCFA supérieur ; plafond de 3 000 FCFA. Autre structure que celle du
cours (1,1 %, minimum de 50).

1. `amount < FLAT_LIMIT` : 10 000 FCFA paie 150 au lieu de 100.
2. Plafond oublié, `MAX_FEE` jamais utilisé : 300 000 FCFA paie 4 500 au lieu de 3 000.

Les deux montants essayés par le collègue (5 000 et 25 000) sont justes : c'est la leçon du bilan.
Le premier montant au plafond (199 934) n'est pas demandé : trop calculatoire. Les cas cachés le couvrent.

## Écart avec les consignes : une seule version fausse

Les consignes prévoient jusqu'à 6 versions fausses, une par lancement. Ici, `wrong.py` rend tout faux, et
`spy.py` note quel test demande quel montant (`PYTEST_CURRENT_TEST`). Un cas est « surveillé » si un test
devient rouge **à cause de** ce montant. C'est ce que dirait une version fausse pour ce seul montant, mais
pour neuf cas en un lancement. Total : deux pytest imbriqués. Les constantes de `wrong.py` changent aussi :
un test qui recopie la formule avec elles reste vert et se fait refuser.

Le nom des tests n'est pas contrôlé, et des fonctions séparées sont acceptées. Une boucle `for` est refusée :
l'énoncé demande un résultat par montant.

La correction est jugée sur 16 montants calculés à la main et 5 refus, seulement quand ses tests sont prêts.

## Variantes jouées (copie temporaire, `check.py`)

- Acceptées : solution ; fonctions séparées, classe, `import fees`, `excinfo`, `try/except/else` ; `fees.py`
  en flottants avec `math.ceil` et un `if` pour le plafond ; tuples simples, id accentué, cas en plus ; fixture.
- Refusées, correction : `fees.py` d'origine ; un seul bug corrigé (×2) ; `max` au lieu de `min` ; `round` ;
  limite déplacée à 10 001 ; refus supprimé ; erreur de syntaxe ; `return` oublié ; tests non écrits.
- Refusées, tests : 150 recopié du code faux ; un cas manquant (10 000, plafond, 400 001) ; `assert` oublié ;
  boucle ; formule avec les constantes ; import oublié ; ligne sans valeur ; noms différents (×2) ; syntaxe ;
  `skip` ; fichier vide ; `raise` à la place de l'appel ; boucle sans fin.

Après les dernières retouches de messages, toutes ces variantes n'ont pas été rejouées : seulement celles
que les retouches touchaient, plus deux acceptées.

## Contrôles

- `check.py --cible solution` : 14 réussis, 4,5 s (charge 21) ; 8 à 11 s avec une charge de 30 à 60.
- Starter : 14 échecs, un seul message, aucun test réussi.
- Mutants de `fees.py`, joués en mémoire contre les seuls cas cachés : 20 sur 20 repérés.
- `ruff format --check` : vert. `ruff check` : vert, sauf ISC004 dans `lancer_tests.py`, copié tel quel.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Mémoire, réponses bidon et mutants de
  `test_fees.py` non mesurés. Équivalents prévus : 5 000 et 300 000 augmentés de 1 (mêmes frais).

Sortie citée dans l'énoncé (`2 failed`) : relevée avec Python 3.15.0, pytest 9.0.3, `COLUMNS=80`.

## Limites

- `pytest.raises(Exception)` ou sans `match` est accepté pour les refus.
- Deux montants dans un même test sont refusés même si le test est juste. Le message dit de les séparer.
