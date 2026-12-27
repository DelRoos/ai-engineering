# Exercice 0.3-ex02 — Choisir ses cas pour le tarif des bagages

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçon entraînée : `bons-tests`.
Tarif inventé, bibliothèque standard et pytest seulement, aucun réseau.

## Choix

- `luggage_fee(weight)` : gratuit jusqu'à 15 kg inclus, 2 000 FCFA au-dessus et à moins de 40 kg,
  5 000 FCFA à partir de 40 kg. Deux bords, avec deux formulations différentes (« inclus », « à moins de »).
- Pas de cas d'erreur : `pytest.raises` arrive dans la leçon suivante. L'énoncé le dit.
- Sept tests : trois cas normaux, quatre cas limites. Les noms disent le comportement, pas le poids.
- L'étape 4 fait abîmer `luggage.py` ; le contrôle refuse un fichier resté abîmé.

## Ce que les tests jugent (15 cas)

| Version | Rôle |
| --- | --- |
| `reference` | tous les tests réussissent, les sept noms sont là |
| `last_free_is_charged`, `first_standard_is_free`, `last_standard_is_heavy`, `first_heavy_is_standard` | un seul poids faux chacune (15, 16, 39, 40) : un seul test limite de référence l'attrape |
| `all_fees_wrong` | tous les prix faux : chacun des sept tests doit échouer (test vide, `assert` oublié) |

Un cas normal doit aussi rester vert sur les quatre versions de bord : sinon, son poids touche un bord.
Cette version `all_fees_wrong` remplace la règle « chaque test est le seul à attraper une version »
pour les cas normaux : un prix faux dans toute une tranche est aussi vu par les cas limites.

## Contrôles lancés

- `check.py --cible solution`, version finale : 15 réussis, 11,7 s, charge de 41.
- Starter : 15 échecs, un seul message, « Il te reste 7 test(s) à écrire ».
- `ruff format --check` : vert. `ruff check` : vert sur `solution/` et `tests/` ; F401 dans
  `starter/test_luggage.py` (import pas encore utilisé), normal pour un starter et hors du contrôle de production.
- Étape 4 de l'énoncé jouée : chaque dégât fait échouer un seul test, `test_last_free_weight` puis
  `test_first_weight_with_the_heavy_fee`.
- **`check.py --production` : non terminé.** Arrêté à la demande de l'intégrateur (charge de plus de 100).
  Aucun résultat de mutants, à lancer machine calme.
- Mutants équivalents prévus, non mesurés : dans les trois cas normaux, le poids augmenté de 1 (8, 25, 55).

## Variantes jouées

Acceptée : autre ordre, autres poids, `parametrize`, deux `assert`, `pytest.fail`, test en plus.
Refusées avec un message utile : tests vides, sans cas limites, `assert` oublié, cas normal posé sur un bord,
mauvais prix, nom en double, faute de syntaxe, 17 au lieu de 16, trois tests sur sept, code abîmé,
comparaison à la constante de `luggage.py`.
