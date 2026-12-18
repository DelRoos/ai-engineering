# Outils

Les outils en ligne de commande qui permettent d'apprendre seul : passer les QCM, valider les exercices et les projets, suivre sa progression. Ils tournent sur un PC d'entrée de gamme, sans connexion.

> **État** (novembre 2026) : `check.py`, `contenu.py` et les QCM interactifs de `qcm.py` sont codés ; `progression.py` et `correcteur-ia/` restent à faire.
>
> Installation : `pip install -r outils/requirements.txt`. Outils de production du contenu : `outils/production/README.md`.

## Outils prévus

| Outil | Commande | Rôle |
| --- | --- | --- |
| `qcm.py` | `python outils/qcm.py <module>` (`--valider` pour les auteurs) | Fait passer le QCM d'un module dans le terminal. Tire `tirage` questions au hasard, mélange les choix, affiche l'explication de chaque réponse, valide à 80 %. Affiche le résultat de la séance. Pour choisir directement un chapitre, lance `python outils/qcm.py 0.1 --chapitre 1`. |
| `check.py` | `python outils/check.py <exercice, module ou projet>` | Valide un exercice, tous les exercices d'un module (chemin du module, ex. `00-fondations/01-python`) ou un projet : tests pytest, lint ruff, couverture minimale, absence de secrets, présence de la documentation, limites de temps et de mémoire. Affiche un résultat clair en français. Avec `--production` : la solution passe, le starter échoue proprement, les tests refusent les réponses bidon et attrapent au moins 80 % des versions fausses de la solution (tests par mutation), sans réseau, sans fuite de la solution dans l'énoncé ou les indices. |
| `contenu.py` | `python outils/contenu.py <module>` | Contrôle la fiche et les cours d'un module : format, MDX compilé comme la plateforme, structure, rédaction, code exécuté (`--executer`). Voir `docs/format-contenu.md` § 8. |
| `progression.py` | `python outils/progression.py` | Affiche les modules faits, les suivants et le temps estimé restant. Génère la page de portfolio à la fin du parcours. |
| `correcteur-ia/` | (voir son README) | Consignes de l'agent correcteur et de l'examen oral, avec un modèle local (gratuit) ou une API à bas coût. |

## Exigences communes

- Python 3.11+, uniquement la bibliothèque standard plus des dépendances légères et épinglées (PyYAML, pytest, ruff, jsonschema).
- Fonctionnent sous Linux, Windows (WSL et PowerShell) et macOS.
- Messages en français simple. En cas d'échec, l'outil dit quoi faire ensuite.
- Aucun accès réseau nécessaire.
- À terme, les résultats seront enregistrés dans un fichier du dépôt de l'apprenant (par exemple `progression.json`), pour rester entre ses mains et survivre à une pause.

## Conventions déjà fixées

- `check.py` choisit le code testé avec la variable `CHECK_TARGET` (`starter` par défaut, `solution` en CI), comme dans `templates/exercice/tests/conftest.py`. Il lance chaque exercice dans un processus pytest séparé, car tous les exercices utilisent le même nom de module (`exercice`).
- `qcm.py` valide chaque `qcm.yaml` contre `templates/qcm.schema.json`, puis vérifie les règles hors schéma (banque d'au moins 2 fois le tirage, chaque objectif couvert).
- Validation du contenu (MDX, front matter, images) : voir `docs/format-contenu.md` § 8.

### Travailler chapitre par chapitre

- `python outils/check.py 00-fondations/01-python --chapitre 1` ne teste que les cinq premiers exercices.
- `python outils/qcm.py 0.1 --chapitre 1` lance le tirage local. Le score de la séance est affiché sans enregistrer de données.
- `python outils/qcm.py 0.1 --valider --rediges` contrôle les banques et exige deux questions par notion rédigée pour un brouillon partiel.
- `python outils/qcm.py 0.1 --valider` vérifie tous les objectifs. Ce contrôle complet reste nécessaire avant validation du module.
