---
id: "0.2-ex40"
titre: "Lire un workflow et construire son badge"
module: "0.2"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Lire un workflow et construire son badge

**Objectif évalué** : O6 — publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions.

## Contexte

Koffi et Aïcha, à Lomé, ont maintenant plusieurs dépôts pour la coopérative de karité de Kara. Chacun a ses workflows. Koffi se pose toujours les mêmes questions. Quand ce workflow se lance-t-il ? Combien de jobs a-t-il ? Quelles actions utilise-t-il, et dans quelle version ?

Aïcha, elle, écrit les badges à la main. Elle se trompe souvent dans l'adresse, et l'image ne s'affiche pas.

Tu écris deux fonctions Python pour les aider. Elles lisent et produisent seulement du texte : tu n'as besoin ni de réseau, ni de compte GitHub. Les règles viennent de la leçon « GitHub Actions et le badge vert », du chapitre 10.

## Du YAML au dictionnaire Python

Python ne lit pas le YAML tout seul. **PyYAML** est une bibliothèque qui transforme un texte YAML en dictionnaires et en listes Python. Elle est installée avec les outils de la formation, et s'importe avec `import yaml`.

La fonction `load_workflow(text)`, déjà écrite dans `starter/exercice.py`, s'en sert pour toi. Ne la modifie pas. Prends ce workflow :

```yaml title=".github/workflows/verifier-site.yml"
name: Vérifier le site
on: push

jobs:
  verifier:
    runs-on: ubuntu-latest
    steps:
      - name: Récupérer le dépôt
        uses: actions/checkout@v7
      - name: Vérifier la page d'accueil
        run: cat index.md
```

`load_workflow` renvoie ce dictionnaire (présenté ici sur plusieurs lignes) :

```python
{
    "name": "Vérifier le site",
    "jobs": {
        "verifier": {
            "runs-on": "ubuntu-latest",
            "steps": [
                {"name": "Récupérer le dépôt", "uses": "actions/checkout@v7"},
                {"name": "Vérifier la page d'accueil", "run": "cat index.md"},
            ],
        }
    },
    "on": "push",
}
```

Chaque clé YAML est devenue une clé de dictionnaire. Chaque tiret est devenu un élément de liste.

**Pourquoi `on` est-il à la fin ?** Dans une ancienne version de YAML, `on` et `off` veulent dire « vrai » et « faux ». PyYAML suit cette règle : il lit la clé `on` comme `True`. `load_workflow` lui rend son nom, `"on"`, et la replace à la fin. Le fichier, lui, est juste : GitHub attend bien `on:`.

`load_workflow` lève `ValueError` si le YAML est invalide, par exemple à cause d'une tabulation. Elle fait de même si le texte ne contient pas de clés.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions.

### 1. `summarize_workflow(text)`

```python
def summarize_workflow(text: str) -> dict:
```

`text` est le contenu complet d'un fichier de workflow. La fonction renvoie un dictionnaire qui a exactement trois clés.

**`"events"`** : la liste des noms des events, dans l'ordre du fichier. La leçon montre `on: push`. GitHub accepte aussi deux autres écritures. Regarde ce que devient la valeur de `"on"` :

| Dans le fichier | Valeur de `"on"` en Python | `"events"` attendu |
| --- | --- | --- |
| `on: push` | un texte : `"push"` | `["push"]` |
| `on: [push, pull_request]` | une liste : `["push", "pull_request"]` | `["push", "pull_request"]` |
| `on:` puis, en retrait, `push:` et `pull_request:` | un dictionnaire, dont les **clés** sont les events | `["push", "pull_request"]` |

La troisième écriture sert à donner des réglages à un event, comme les branches à surveiller. Ignore ces réglages : seuls les noms des events comptent.

**`"jobs"`** : un dictionnaire. Chaque clé est l'identifiant d'un job, comme `"verifier"`. Sa valeur est le nombre de steps de ce job. Compte tous les steps, avec `uses` ou avec `run`. Dans les tests, chaque job a une liste `steps`.

**`"actions"`** : la liste des actions appelées par `uses`, dans l'ordre du fichier, tous jobs confondus.

- Chaque action est un tuple `(nom, version)`. `actions/checkout@v7` donne `("actions/checkout", "v7")`.
- Sans `@`, la version est `None`. C'est le cas d'une action rangée dans ton propre dépôt, comme `./outils/controle`.
- Le même couple nom et version n'apparaît qu'une fois, à sa première place. La même action dans deux versions donne deux tuples.
- Si aucun step n'utilise d'action, la liste est vide.

**Erreurs.** La fonction lève `ValueError` si `on` ou `jobs` est absent, ou présent sans valeur. Laisse aussi passer la `ValueError` de `load_workflow`.

### 2. `build_badge(account, repository, workflow_file, branch=None)`

```python
def build_badge(
    account: str, repository: str, workflow_file: str, branch: str | None = None
) -> str:
```

La fonction renvoie la ligne Markdown qui affiche le badge. Elle reçoit le compte, le dépôt, le nom du fichier de workflow et, en option, une branche.

- Le texte alternatif, entre crochets, est `État de` suivi d'une espace et du nom du fichier. Une personne qui ne voit pas l'image lit ce texte.
- L'adresse suit le modèle de l'exemple 3 de la leçon.
- Si une branche est donnée, ajoute `?branch=` et son nom à la fin de l'adresse. Si `branch` vaut `None`, n'ajoute rien.
- La ligne renvoyée ne finit pas par un saut de ligne.

**Erreurs.** `workflow_file` est un nom de fichier seul. La fonction lève `ValueError` dans deux cas :

- il contient un `/`, comme `.github/workflows/verifier-site.yml` ;
- il ne finit ni par `.yml`, ni par `.yaml`, comme `Vérifier le site`.

## Outils Python utiles

| Outil | Ce qu'il fait | Exemple |
| --- | --- | --- |
| `isinstance(valeur, str)` | Dit si une valeur est un texte | `isinstance("push", str)` donne `True` |
| `dico.get(cle)` | Donne la valeur, ou `None` si la clé manque | `{"a": 1}.get("b")` donne `None` |
| `dico.items()` | Donne les couples clé et valeur, pour une boucle | `list({"a": 1}.items())` donne `[('a', 1)]` |
| `list(dico)` | Donne la liste des clés | `list({"a": 1, "b": 2})` donne `['a', 'b']` |
| `texte.partition(sep)` | Coupe en trois au premier `sep` : avant, `sep`, après | `"a@b".partition("@")` donne `('a', '@', 'b')` |
| `texte.endswith(fins)` | Dit si le texte finit par une des fins du tuple | `"a.yml".endswith((".yml", ".yaml"))` donne `True` |

Si `sep` est absent, `partition` renvoie deux textes vides à la fin : `"a".partition("@")` donne `('a', '', '')`.

## Exemples

```python
>>> text = """
... on:
...   push:
...     branches: [main]
...   pull_request:
... jobs:
...   pages:
...     runs-on: ubuntu-latest
...     steps:
...       - uses: actions/checkout@v7
...       - run: cat index.md
...   prix:
...     runs-on: ubuntu-latest
...     steps:
...       - uses: actions/checkout@v7
...       - uses: ./outils/controle
...       - run: cat catalogue.md
... """
>>> summary = summarize_workflow(text)
>>> summary["events"]
['push', 'pull_request']
>>> summary["jobs"]
{'pages': 2, 'prix': 3}
>>> summary["actions"]
[('actions/checkout', 'v7'), ('./outils/controle', None)]
>>> build_badge("koffi-kara-exemple", "site-karite", "verifier-site.yml")
'![État de verifier-site.yml](https://github.com/koffi-kara-exemple/site-karite/actions/workflows/verifier-site.yml/badge.svg)'
>>> build_badge("koffi-kara-exemple", "site-karite", "verifier-site.yml", "page-contact")
'![État de verifier-site.yml](https://github.com/koffi-kara-exemple/site-karite/actions/workflows/verifier-site.yml/badge.svg?branch=page-contact)'
```

Les deux jobs utilisent `actions/checkout@v7`, mais ce couple n'apparaît qu'une fois.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/40-lire-un-workflow-et-son-badge
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

Tu vois `No module named 'yaml'` ? PyYAML manque. Active l'environnement virtuel de la formation, puis lance `python -m pip install -r outils/requirements.txt` (une connexion est nécessaire).

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
