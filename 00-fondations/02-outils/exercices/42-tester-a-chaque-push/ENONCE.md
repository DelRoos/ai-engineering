---
id: "0.2-ex42"
titre: "Contrôler un workflow de tests et un dependabot.yml"
module: "0.2"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Contrôler un workflow de tests et un dependabot.yml

**Objectif évalué** : O6 — publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions.

## Contexte

À Lomé, Koffi et Aïcha ont maintenant plusieurs dépôts pour la coopérative de karité de Kara. Chacun a son workflow de tests et son fichier `dependabot.yml`. Ils les écrivent souvent par copier-coller, et des erreurs passent. Un step manque, un autre est mal placé, une version de Python perd ses guillemets.

Tu écris deux fonctions qui relisent ces fichiers avant le push. Elles lisent des fichiers sur ton PC : ni réseau, ni compte GitHub. Les règles viennent de deux leçons du chapitre 10, sur le workflow de tests et sur Dependabot.

## Lire du YAML en Python

PyYAML est un package Python qui lit le YAML. Il transforme un fichier en dictionnaires, listes, textes et nombres Python.

La fonction `read_yaml(path)` est déjà écrite dans le starter. Elle appelle `yaml.safe_load()`, qui lit les données sans jamais exécuter de code. Voici ce qu'elle renvoie pour un petit workflow :

```yaml
name: Tests
on:
  push:
  pull_request:
jobs:
  controle:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: ruff check
```

```python
{
    "name": "Tests",
    "jobs": {
        "controle": {
            "runs-on": "ubuntu-latest",
            "steps": [{"uses": "actions/checkout@v7"}, {"run": "ruff check"}],
        }
    },
    "on": {"push": None, "pull_request": None},
}
```

Observe trois choses.

- `steps` est une **liste** de dictionnaires. L'ordre des steps est gardé.
- Un step a la clé `uses` ou la clé `run`, pas les deux.
- `pull_request:` n'a rien après ses deux-points. La clé existe, mais sa valeur est `None`.

`read_yaml` règle aussi un piège. PyYAML suit une ancienne version de YAML, la 1.1, où `on` veut dire « vrai ». Il lit donc la clé `on:` comme le booléen `True`. La fonction lui rend son nom, `"on"`. Ton fichier est correct : GitHub, lui, attend bien `on:`.

Les outils de la formation installent déjà PyYAML. Tu lis `No module named 'yaml'` ? Active ton `.venv`, puis lance `python -m pip install -r outils/requirements.txt` à la racine du dépôt.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions. Tu peux ajouter de petites fonctions d'aide.

`path` est le chemin du fichier à lire, un objet `Path`. Passe-le tel quel à `read_yaml`.

### 1. `find_workflow_defects(path)`

```python
def find_workflow_defects(path: Path) -> list[str]:
```

La fonction renvoie la liste des codes des défauts trouvés, **dans l'ordre de ce tableau**. Sans défaut, elle renvoie `[]`.

| Code à renvoyer | Quand le renvoyer |
| --- | --- |
| `"checkout-absent"` | Aucun step n'a un `uses` qui contient `actions/checkout@` |
| `"checkout-trop-tard"` | Ce step existe, mais il est placé après l'installation |
| `"python-version"` | La version de Python n'est pas demandée, ou elle n'est pas un texte |
| `"tests-absents"` | Aucun step n'a un `run` qui contient `python -m pytest` |
| `"push-absent"` | Le workflow ne réagit pas à l'event `push` |
| `"pull-request-absent"` | Le workflow ne réagit pas à l'event `pull_request` |

Les précisions :

- **Le job.** Le workflow a toujours un seul job, avec des `steps`. Son nom est libre : `tests`, `controle`…
- **L'installation.** C'est le premier step dont le `run` contient `pip install -r`. Elle lit un fichier du dépôt, donc `checkout` doit passer avant. `pip install --upgrade pip` ne lit aucun fichier du dépôt : ce n'est pas l'installation. Si aucun step n'installe, `checkout` n'est jamais trop tard.
- **La version de Python.** Elle est dans le step dont le `uses` contient `actions/setup-python@`. Sous `with`, la clé `python-version` doit exister et sa valeur doit être un texte (`str`). Renvoie `"python-version"` si le step, `with` ou la clé manque, ou si YAML a lu un nombre. Il y a au plus un step `setup-python`.
- **Les tests.** On exige la forme de la leçon, `python -m pytest`. `pytest` tout seul ne compte pas. Des mots peuvent suivre, comme un nom de fichier.
- **Les events.** La clé `"on"` existe toujours. Elle a trois écritures, détaillées juste après.
- **La clé `name`** d'un step n'est qu'une étiquette. N'y cherche rien.

Les trois écritures de `on:` :

| Dans le fichier | Valeur de `"on"` en Python |
| --- | --- |
| `on: push` | un texte : `"push"` |
| `on: [push, pull_request]` | une liste : `["push", "pull_request"]` |
| `on:`, puis un event par ligne, décalé (l'exemple ci-dessus) | un dictionnaire : `{"push": None, "pull_request": None}` |

Dans un dictionnaire, les events sont les **clés**. Ce qui est écrit dessous, comme `branches: [main]`, est un réglage. Ici, un push limité à une branche compte comme un `push`.

### 2. `find_dependabot_defects(path, ecosystems)`

```python
def find_dependabot_defects(path: Path, ecosystems: list[str]) -> list[str]:
```

`ecosystems` est la liste des familles de dépendances que le fichier doit surveiller, par exemple `["pip", "github-actions"]`. Elle change d'un dépôt à l'autre : sans workflow, `github-actions` est inutile.

La fonction renvoie les codes dans cet ordre :

1. `"version"`, si la clé `version` est absente ou ne vaut pas le nombre `2` ;
2. `"manque:<famille>"`, pour chaque famille de `ecosystems` absente du fichier, dans l'ordre de `ecosystems` ;
3. `"intervalle:<famille>"`, pour chaque élément de `updates` sans `interval` sous `schedule`, dans l'ordre du fichier.

Les précisions :

- Remplace `<famille>` par le nom : `"manque:pip"`, sans espace.
- La clé `updates` peut manquer. Alors, toutes les familles demandées manquent.
- Chaque élément de `updates` a toujours un `package-ecosystem`. Le nom doit être exactement celui demandé.
- La clé `schedule` entière peut manquer : l'intervalle est alors absent.
- La règle 3 concerne **tous** les éléments, même ceux d'une famille que `ecosystems` ne demande pas. Une famille peut avoir deux éléments, un par dossier : contrôle chacun.
- N'importe quel rythme est accepté. La fonction ne vérifie pas `directory`.

## Outils Python utiles

Tu connais ces outils depuis le module 0.1.

| Outil | Ce qu'il fait | Exemple |
| --- | --- | --- |
| `d.get(cle, defaut)` | Lit une clé, ou renvoie `defaut` si elle manque | `{"run": "ls"}.get("uses", "")` donne `''` |
| `cle in d` | Dit si une clé existe, même si sa valeur est `None` | `"push" in {"push": None}` donne `True` |
| `morceau in texte` | Dit si un texte en contient un autre | `"ruff" in "ruff check"` donne `True` |
| `list(d.values())` | Donne les valeurs d'un dictionnaire, sans connaître les clés | `list({"a": 5}.values())` donne `[5]` |
| `enumerate(liste)` | Donne chaque position avec son élément, à partir de 0 | `list(enumerate(["x", "y"]))` donne `[(0, 'x'), (1, 'y')]` |
| `isinstance(valeur, str)` | Dit si une valeur est un texte | `isinstance(3.13, str)` donne `False` |

## Exemples

Aïcha a écrit ce fichier, `livraisons.yml` :

```yaml
name: Livraisons
on: push
jobs:
  controle:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: 3.14
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest
```

Et Koffi celui-ci, `dependabot.yml` :

```yaml
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
```

Voici les résultats :

```python
>>> from pathlib import Path
>>> find_workflow_defects(Path("livraisons.yml"))
['python-version', 'pull-request-absent']
>>> find_dependabot_defects(Path("dependabot.yml"), ["pip", "github-actions"])
['manque:pip', 'intervalle:github-actions']
>>> find_dependabot_defects(Path("dependabot.yml"), ["github-actions"])
['intervalle:github-actions']
```

Dans `livraisons.yml`, `3.14` est sans guillemets : YAML lit un nombre. Et `on: push` ne réagit pas aux pull requests.

Une liste vide ne prouve pas que GitHub acceptera le fichier. Elle dit seulement que ces défauts-là n'y sont pas.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/42-tester-a-chaque-push
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
