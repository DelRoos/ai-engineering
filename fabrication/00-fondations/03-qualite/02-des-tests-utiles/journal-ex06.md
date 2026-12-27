# Exercice 0.3-ex06 — Trouver les oublis

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçon entraînée : `couverture`. Aucun réseau
pendant les tests. pytest-cov sert à l'apprenante, jamais à la vérification.

## Conception

- `compute_payment(weight, grade, moisture)`, coopérative de San-Pédro, règle et prix inventés : quatre `if`,
  dont un refus. Les deux tests donnés prennent des sacs secs et lourds, un par qualité.
- Au départ : 80 %, `Missing` vaut `13, 18, 20->22`. Deux lignes et un chemin, donc `--cov-branch` est
  nécessaire. 80 % est aussi le seuil de l'exercice clé : le chiffre semble bon malgré trois oublis.
- Pas de `raise NotImplementedError` dans le starter : des tests vides nommés donneraient la réponse avant la
  lecture de `Missing`. Les noms arrivent à l'étape 3 de l'énoncé, après le travail sur papier.
- Étape 5 : `MOISTURE_CUT = 10` laisse 100 % et fait échouer le seul `test_moist_sack`.
- Les cas limites (12 %, 8 %, 60 kg) ne sont pas exigés : question finale, non notée.

## Versions fausses

| Version | Changement | Test jugé |
| --- | --- | --- |
| `wet_accepted` | refus retiré, et les deux prix faux | `test_too_wet_sack`, et les deux tests donnés |
| `wrong_cut` | `MOISTURE_CUT = 50` | `test_moist_sack` |
| `bonus_for_all` | prime sans condition | `test_light_sack` |

Chaque test est jugé à part, par son nom. Les prix faux de `wet_accepted` évitent un cinquième lancement : ils
montrent si un test donné a été vidé. Quatre pytest imbriqués : le code juste, puis les trois versions ensemble.
Si le code juste pose problème, les versions fausses ne sont pas lancées et un seul message s'affiche.

## Variantes jouées (copie temporaire, `check.py`)

- Acceptées (4) : `import cocoa`, classe, arguments nommés et `excinfo` ; `parametrize` et cas limites ;
  `try/except/else` et fixture ; commentaire ajouté dans `cocoa.py`.
- Refusées (18) : `assert` oublié (humide, léger) ; `assert … > 0` ; refus vide ; `pytest.raises(Exception)` avec un
  appel faux ; constante de `cocoa.py` reprise dans le calcul ; sac à 8 % ; sac de 60 kg ; sac humide à 13 % ;
  refus essayé à 12 % ; mauvais calcul ; `import pytest` oublié ; test renommé ; test donné vidé ; test donné
  supprimé ; `skip` ; erreur de syntaxe ; `cocoa.py` modifié.

## Relevés

Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0, `COLUMNS=80`. La sortie de l'énoncé est un extrait sans chemin ni
plateforme. Vérifié aussi : le test humide seul enlève `18`, le test léger seul enlève `20->22` ; avec le
`assert` de `test_moist_sack` retiré et `MOISTURE_CUT = 10`, tout reste vert à 100 %.

## Contrôles

- `check.py --cible solution` : 6 réussis, 6,0 s (charge 12) ; 15,6 s (charge entre 65 et 110).
- Starter : 6 échecs, un seul message, aucun test réussi, 1,4 s (charge 12).
- `ruff check` et `ruff format --check` : verts.
- **Non mesuré** : `check.py --production` (mutants, réponses bidon, mémoire), laissé à l'intégrateur ; durée sur
  machine calme.
- Mutants équivalents prévus dans `solution/test_cocoa.py` : le poids et la qualité du sac refusé, et 15 % changé
  en 16 % (le refus reste le même). Dans les autres tests, une humidité augmentée de 1 peut ne rien changer.

## Limites

- `pytest.raises(Exception)` avec un appel correct est accepté : le type n'est pas jugé ici (objet de l'ex03).
- `test_light_sack` accepte un calcul avec les constantes de prix, car sa version fausse ne les change pas.
- La vérification ne sait pas si l'apprenante a lancé `--cov`.
