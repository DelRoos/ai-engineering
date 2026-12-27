# Exercice 0.3-ex03 — Tester les refus de la caisse d'entraide

Dossier : `00-fondations/03-qualite/exercices/03-tester-les-erreurs/` ; objectif O1 ; difficulté 1.
Rédigé le 27 décembre 2026. Leçon entraînée : `pytest-raises`.

## Choix

- `savings.py`, donné et juste : `withdraw(fund, amount)`, règles fictives, caisse d'un atelier de couture
  à Ouagadougou. Trois refus : deux `ValueError` (montant nul ou négatif ; pas un multiple de 500) et
  `NotEnoughMoneyError`.
- Les deux `ValueError` ont le même début (« montant refusé ») et la même fin (« 0 FCFA ») : seul un morceau
  du milieu prouve la raison.
- Le starter ne donne pas les imports : les écrire fait partie de l'exercice, l'énoncé dit lesquels.
- Quatre tests à écrire, noms fixés. Chacun est jugé **séparément** : la version fausse doit faire échouer
  le test chargé de ce comportement, pas « au moins un test ». Un test vidé est donc toujours repéré.

## Versions fausses

| Version | Erreur | Tests qui doivent la repérer |
| --- | --- | --- |
| `accepts_all` | aucun refus | les trois premiers |
| `swapped_types` | types d'erreur inversés | les trois premiers |
| `swapped_reasons` | messages des deux `ValueError` inversés | positif, multiple |
| `balance_changed` | solde baissé avant le contrôle | caisse inchangée |
| `withdrawal_recorded` | retrait noté avant le contrôle | caisse inchangée |

Six lancements de pytest par contrôle : la version juste d'abord, puis les fausses par trois. Si aucun test
ne réussit sur la version juste, les fausses ne sont pas lancées. Un contrôle dont le test échoue déjà sur
la version juste est `skipped`, pour ne pas passer à tort sur le starter.

Les messages passent par `check()`, qui lève `AssertionError` : un `assert` ajoutait des lignes comme
`assert not True` dans les cinq messages affichés par `check.py`.

## Variantes jouées (copies temporaires, `check.py`)

- Acceptées : `excinfo` au lieu de `match` (dont message entier comparé et montant négatif) ; `try`/`except`/`else`
  écrit correctement ; caisse comparée en entier ; premier test paramétré.
- Refusées, avec le bon message : starter tel quel ; tests vides ; `pytest.raises(Exception)` sans `match` ;
  bon type sans `match` ; `match` sur un morceau commun ; `assert` dans le bloc `with` ; `before = fund`
  (même dictionnaire) ; imports oubliés ; import faux ; erreur de syntaxe ; test renommé ; `savings.py` modifié.
- Limite acceptée : dans le quatrième test, `pytest.raises(Exception)` passe ; ce test juge l'état de la caisse,
  et le type est déjà jugé par le troisième.

## Contrôles

Machine très chargée ce jour (plusieurs contrôles en même temps, 8 cœurs) : les durées sont majorées.

- `check.py --cible solution` : vert, 14 contrôles, 5,8 s (charge 6 à 14) puis 7,2 s (charge 17).
- `check.py` sur le starter : 4 `failed`, 10 `skipped`, aucun `passed`, 1,9 à 2,2 s.
- Contrôles statiques de `check.py --production` (messages, fuite, documentation, secrets, lint), appelés
  seuls : 0 bloquant, 0 alerte. `ruff check` et `ruff format --check` : verts.
- **`check.py --production` complet : pas encore mené à terme.** Deux lancements arrêtés à cause de la charge ;
  l'intégrateur le lance, machine calme.
- Mutants attendus (raisonnement, à confirmer) : 28, dont 4 équivalents, dans `solution/test_savings.py` :
  `8000 → 8001` dans les trois premiers tests (le solde de départ n'y est pas relu, et le refus reste le même)
  et `1250 → 1251` (toujours pas un multiple de 500).
- À charge 68, la variante `excinfo` a été refusée à tort : des pytest ont dépassé les 15 s de `TIME_LIMIT`.
  Ce cas a maintenant son message (« Tes tests n'ont pas fini à temps… »). La même variante passe à charge plus
  basse. Conséquence : sous forte charge, un dépassement compte aussi comme un mutant détecté.
- `conftest.py` : copie du modèle, une ligne coupée par `ruff format`.
