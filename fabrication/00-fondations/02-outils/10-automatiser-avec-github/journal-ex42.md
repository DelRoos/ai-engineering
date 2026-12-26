# Exercice 0.2-ex42 — Contrôler un workflow de tests et un dependabot.yml

Rédigé le 26 décembre 2026, d'après `consignes-exercices.md` (chapitres 8, 9 et 10) et
`outils/production/consignes/exercice.md`. Leçons entraînées : `workflow-tests` et `dependabot`.
Aucun appel à Git, aucun réseau. Seule dépendance hors bibliothèque standard : PyYAML.

## Fonctions

- `read_yaml(path)` : donnée dans le starter. `yaml.safe_load`, puis la clé `True` redevient `"on"`.
- `find_workflow_defects(path) -> list[str]` : `checkout-absent`, `checkout-trop-tard`,
  `python-version`, `tests-absents`, `push-absent`, `pull-request-absent`, dans cet ordre.
- `find_dependabot_defects(path, ecosystems) -> list[str]` : `version`, `manque:<famille>` (ordre de
  `ecosystems`), `intervalle:<famille>` (ordre du fichier).

## Tests (48, dans 28 fonctions) et ce qu'ils attrapent

| Tests | Erreur attrapée |
| --- | --- |
| workflow correct, nom du job libre | position 0 traitée comme absente ; `get("pull_request")` qui vaut `None` ; job `tests` en dur |
| checkout absent, écrit dans `name`, autre action `checkout-rapide` | recherche ailleurs que dans `uses`, ou texte trop court |
| checkout trop tard (×3), en deuxième, après `--upgrade pip`, sans installation | comparaison inversée, installation en position 0, `pip install` au lieu de `pip install -r`, comparaison avec `None` |
| version sans guillemets (×3), entre apostrophes, non demandée (×3) | type non vérifié ; `KeyError` si le step, `with` ou la clé manque |
| tests absents (×4), un seul fichier de tests | `pip install pytest` ou `name` pris pour un lancement ; `==` au lieu de `in` |
| deux events présents (×3), `push` absent (×4), `pull_request` absent (×4) | une des trois écritures de `on:` oubliée ; branche filtrée nommée `push` ou `pull_request` prise pour un event |
| plusieurs défauts | arrêt au premier défaut, ordre |
| dependabot correct, version (×3) | ordre imposé, rythme imposé, `version` absente |
| écosystème manquant, liste demandée, nom exact, sans `updates` | liste en dur, `pip` trouvé dans `pipenv`, `KeyError` |
| intervalle absent (×2), deux dossiers, famille non demandée, tous les défauts | seul `schedule` vérifié, premier élément seulement, parcours d'`ecosystems` |

## Contrôles lancés

- Solution : 48 réussis. Starter : 48 échecs, avec les deux messages « À toi de jouer ».
- `ruff check` et `ruff format --check` : verts.
- Mémoire : 43 Mo au plus (relevé avec 39 tests, avant les derniers ajouts).
- Durée : pas de mesure valable. pytest a affiché environ 1 à 2 s, machine très chargée (charge de 62
  à plus de 200). Le contrôle de production fait foi.
- Fuite de solution, assert sans message, secrets, documentation (fonctions de `check.py` appelées
  seules) : aucun constat. `check.py --production` n'est pas lancé.
- Les exemples de l'énoncé ont été exécutés avec la solution : mêmes résultats.
- Mutants : les 35 de `check.py`, essayés dans un dossier temporaire, 34 tués. Et 17 écrits à la main, tous tués.

Survivant :

- `checkout > install` → `>=` : équivalent. Un step n'a jamais `uses` et `run`, donc les deux
  positions ne sont jamais égales.

## Choix faits

- L'installation est `pip install -r`, car seule cette forme lit un fichier du dépôt.
- `pytest` seul compte comme absent : la leçon demande `python -m pytest`. L'énoncé le dit.
- Une version de Python non demandée est un défaut : la leçon dit que le Python du runner peut changer.
- `ecosystems` est un argument, car un dépôt sans workflow n'a pas besoin de `github-actions`.
- `interval` est obligatoire pour chaque élément : page « Dependabot options reference », gardée dans
  `fabrication/pages/`.
- Demandes de l'intégrateur après le premier rapport : code `push-absent`, et trois écritures de `on:`
  (texte, liste, dictionnaire), comme ex40. La liste n'est pas dans les leçons : l'énoncé l'explique.
- Un push limité à une branche compte comme un `push`. L'énoncé le dit.
- Difficulté 3 : données imbriquées et deux fonctions.

## Doutes et limites

- Non traités, écartés par l'énoncé : plusieurs jobs, plusieurs `setup-python`.
- Non traités, sans mention dans l'énoncé : `setup-python` placé après les tests ; `version: "2"` entre guillemets.
- Si aucun step n'installe, un checkout placé après les tests n'est pas signalé. L'énoncé le dit.
