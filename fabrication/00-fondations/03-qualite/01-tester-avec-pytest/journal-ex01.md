# Exercice 0.3-ex01 — Écrire tes premiers tests

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçons entraînées : `pourquoi-tester`,
`premier-test`, `lancer-pytest`. Aucun réseau, aucune dépendance nouvelle.

## Le code donné

`compute_payout(members, contribution)`, règle inventée : rien n'est retenu sous 20 000 FCFA de cagnotte ;
sinon 2 %, arrondis au FCFA inférieur, 5 000 FCFA au plus. Trois cas, donc trois tests, chacun
indispensable. Les bornes exactes (20 000 et 250 000) ne sont pas demandées : c'est l'objet de l'ex02.

## Versions fausses et test de référence qui les attrape

| Version | Changement | Attrapée par |
| --- | --- | --- |
| `wrong_percent` | `FEE_PERCENT = 3` | `test_usual_payout` seul |
| `small_pot_charged` | `FREE_POT = 0` | `test_small_pot` seul |
| `cap_too_high` | `MAX_FEE = 50_000` | `test_fee_cap` seul |
| `fee_added` | `pot + fee` | `test_usual_payout`, `test_fee_cap` |
| `member_forgotten` | `(members - 1) * contribution` | les trois |

Trois versions changent une constante exprès : un test qui importe `FEE_PERCENT` pour refaire la
formule reste vert, et il est refusé.

## Choix faits (utiles aux ex02 à ex05)

- Les tests sur les versions fausses exigent d'abord que tout soit vert sur le code juste. Le starter
  échoue donc partout, avec un seul message, et aucun test ne passe sur le starter.
- « Vrai résultat faux » : le même test réussit sur le code juste et a le statut `failed`, pas `error`.
- `raise AssertionError(message)` et non `assert` : `check.py` affiche alors le message seul, sans les
  lignes de comparaison de pytest.
- Les raisons d'échec sont lues dans `report.xml` : le résumé de pytest est coupé à 80 colonnes.
- Le code donné est comparé avec `ast.dump` : un commentaire ajouté est accepté.
- Awa écrit elle-même l'import. Il ferait aussi un import inutilisé dans le starter (ruff F401).
- L'étape 5 de l'énoncé lui fait casser `tontine.py`, puis le remettre : elle voit son test échouer.

## Relevés

Python 3.14.8, pytest 9.0.3, `COLUMNS=80` : starter (`FFF`), et `FEE_PERCENT = 3` avec la solution
(`assert 58200 == 58800`, `1 failed, 2 passed`). Extraits sans chemin ni plateforme.

## Variantes jouées (copie temporaire, avec `check.py`)

- Acceptées : solution ; autre écriture (`import tontine`, autres montants, arguments nommés, ordre
  inversé, plusieurs `assert`, un test en plus) ; formule recopiée avec les nombres en dur ;
  commentaire ajouté dans `tontine.py`.
- Refusées : starter ; tests vides ; appels sans `assert` ; `assert … > 0` ; fonction comparée à
  elle-même ; un seul des trois tests vide (×3) ; formule avec les constantes importées ; import oublié
  ou faux ; erreur de syntaxe ; un seul test écrit ; test renommé ; mauvais calcul ; boucle sans fin ;
  `pytest.skip` ; fichier absent ; `tontine.py` modifié ou cassé.

## Doutes et limites

- La formule recopiée avec les nombres en dur est acceptée : elle attrape toutes les versions fausses,
  et on ne juge que le comportement. L'indice 2 dit pourquoi l'éviter.
- Une cagnotte d'exactement 250 000 FCFA dans `test_usual_payout` n'attrape pas `wrong_percent`
  (2 % valent déjà le maximum). Le message demande de revoir la cagnotte ordinaire.

## Contrôles

- `check.py --cible solution` : 6 réussis. Starter : 6 échecs, un seul message. `ruff check` et
  `ruff format --check` : verts, avec le `lancer_tests.py` corrigé par l'intégrateur (`check=False`).
- `check.py --production` : lancé une fois, **arrêté avant la fin** à la demande de l'intégrateur
  (charge de la machine au-dessus de 100). Aucun résultat : mutants, alertes et mémoire restent à relever.
