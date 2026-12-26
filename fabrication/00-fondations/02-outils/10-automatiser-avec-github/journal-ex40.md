# Exercice 0.2-ex40 — Lire un workflow et construire son badge

Rédigé le 26 décembre 2026, d'après `consignes-exercices.md` (chapitres 8, 9 et 10) et
`outils/production/consignes/exercice.md`. Python et PyYAML, sans Git ni réseau.

Dossier : `00-fondations/02-outils/exercices/40-lire-un-workflow-et-son-badge/`.
Leçon entraînée : `github-actions`.

## Sources

- Leçon `github-actions` : un event, des jobs, des steps, `uses` et `run`, adresse du badge, `?branch=`.
- Page « Workflow syntax for GitHub Actions » (`fabrication/pages/f2dd021d3f474ca6.txt`) : liste
  d'events (`on: [push, fork]`, l. 779), action du même dépôt écrite sans `@` (l. 1304, 3142).
- La leçon ne montre que `on: push` : l'énoncé explique les deux autres écritures dans un tableau.

## Fonctions

- `load_workflow(text) -> dict` : donnée dans le starter. `yaml.safe_load`, clé `True` rendue à
  `"on"`, `ValueError` si le YAML est invalide ou n'est pas un dictionnaire.
- `summarize_workflow(text) -> dict` : `events` (liste), `jobs` (identifiant → nombre de steps),
  `actions` (tuples `(nom, version)`, ordre du fichier, sans doublon, `None` sans `@`).
- `build_badge(account, repository, workflow_file, branch=None) -> str` : texte alternatif
  `État de <fichier>` ; `ValueError` si le nom contient `/` ou ne finit pas par `.yml` ou `.yaml`.

## Tests (33) : ce que chacun attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_events` (×6) | `list("push")` découpé en lettres ; dictionnaire renvoyé tel quel ; branches prises pour des events ; ordre changé |
| `test_un_job_et_ses_steps`, `test_plusieurs_jobs` | steps `run` oubliés ; seul le premier job lu ; compte cumulé |
| `test_une_action` | version non séparée du nom |
| `test_actions_de_tous_les_jobs_sans_doublon` | doublon, tri, liste remise à zéro à chaque job |
| `test_meme_action_avec_deux_versions` | doublon jugé sur le nom seul |
| `test_action_sans_version` | `""` au lieu de `None` ; `IndexError` avec `split` |
| `test_uses_dans_une_commande_ou_un_commentaire` | recherche dans le texte au lieu des clés |
| `test_aucune_action` | `KeyError` sur `uses` |
| `test_texte_refuse` (×8) | `on` ou `jobs` absent ou vide, texte vide, phrase, liste, tabulation |
| `test_badge_sans_branche` (×2), `test_badge_avec_branche` (×3) | adresse fausse, extension `.yaml`, branche hors de l'adresse ou ajoutée sans raison |
| `test_nom_de_fichier_refuse` (×6) | chemin complet, valeur de `name`, mauvaise extension |

## Contrôles

- Solution : 33 tests au vert en 0,15 s, puis 0,30 s (charge de la machine : 5 à 240).
- Starter : 33 échecs propres (0,44 s), message « À toi de jouer ».
- `ruff check` : vert sur `solution/`, `starter/`, `tests/`.
- Mutants et réponses toutes faites de `check.py`, lancés dans une copie temporaire (pas
  `--production`) : 63 versions fausses, 0 survivante. Fuite de solution, documentation, secrets,
  `assert` sans message : aucun constat.
- Exemples de l'énoncé exécutés avec `doctest` : 7 sur 7. Le dictionnaire montré est bien celui de
  `load_workflow`, `on` en dernière position.

## Choix et limites

- `has_keys = isinstance(...)` dans une variable : évite la règle ruff TRY004 (elle voudrait
  `TypeError`), sans `noqa` à expliquer à Awa.
- Nombre de steps par job : ajouté à l'idée de départ, car la leçon insiste (« compte les tirets »).
- Non testés, hors leçon : branche vide `""`, caractères spéciaux dans la branche (`#`, `&`), job
  sans `steps` (workflow réutilisable). L'énoncé annonce que chaque job des tests a des `steps`.
