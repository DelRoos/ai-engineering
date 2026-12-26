---
id: "0.2-ex41"
titre: "Publier un site et protéger ses secrets"
module: "0.2"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Publier un site et protéger ses secrets

**Objectif évalué** : O6 — publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions.

## Contexte

Koffi et Aïcha, à Lomé, publient le site de la coopérative de karité de Kara avec GitHub Pages. Un workflow prévient aussi la présidente par SMS. Avant chaque push, ils veulent répondre à trois questions.

- À quelle adresse le site s'ouvrira-t-il ?
- Le dossier choisi a-t-il une page d'entrée, ou la cliente verra-t-elle une erreur 404 ?
- Une clé est-elle écrite en clair dans un workflow public ?

Tu écris trois petites fonctions en Python, une par question. Elles lisent seulement du texte : pas de réseau, pas de compte GitHub. Les règles viennent des leçons « Publier un site gratuit : GitHub Pages » et « Protéger ton dépôt : branche protégée et secrets », du chapitre 10.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions du bas. Le haut du fichier est déjà écrit, n'y touche pas :

- `ENTRY_PAGES` : les trois noms de page d'entrée ;
- `SENSITIVE_WORDS` : les mots qui signalent une variable sensible ;
- `load_workflow(text)` : lit un workflow et le transforme en dictionnaire.

### 1. `build_pages_url(account, repository)`

```python
def build_pages_url(account: str, repository: str) -> str:
```

La fonction renvoie l'adresse du site d'un dépôt.

1. En général, l'adresse est `https://<compte>.github.io/<depot>/`, avec le `/` final.
2. Cas spécial : le dépôt s'appelle exactement `<compte>.github.io`, avec le compte en minuscules. L'adresse est alors `https://<compte>.github.io`, sans `/` final.
3. Le compte s'écrit toujours en minuscules dans l'adresse. Le nom du dépôt est recopié tel quel.
4. Si le compte ou le dépôt est un texte vide, la fonction lève une `ValueError`.

Un dépôt nommé d'après le compte de quelqu'un d'autre n'est pas un cas spécial : la règle 1 s'applique.

### 2. `has_entry_page(files, source)`

```python
def has_entry_page(files: list[str], source: str) -> bool:
```

- `files` est la liste des fichiers du dépôt. Chaque chemin part de la racine, sans `/` au début : `"index.md"`, `"docs/prix.md"`.
- `source` est le dossier choisi dans « Settings », puis « Pages » : `"/"` ou `"/docs"`.

La fonction renvoie `True` si un des fichiers de `ENTRY_PAGES` est au **premier niveau** du dossier source. Sinon, elle renvoie `False`.

- Avec `"/docs"`, il faut par exemple `docs/index.md`. Ni `index.md` ni `docs/fr/index.md` ne conviennent.
- Le nom doit être exact : `Index.html` ne marche pas.
- Si `source` n'est ni `"/"` ni `"/docs"`, la fonction lève une `ValueError`.

### 3. `find_plain_secrets(workflow_text)`

```python
def find_plain_secrets(workflow_text: str) -> list[tuple[str, str, str]]:
```

`workflow_text` est le texte complet d'un fichier de workflow. La fonction cherche les valeurs sensibles écrites en clair dans le bloc `env:` de chaque step.

**Lire le YAML.** PyYAML est un package Python qui transforme un texte YAML en dictionnaires et en listes. Il est déjà installé avec les outils de la formation (`outils/requirements.txt`). Tu ne l'appelles pas toi-même : `load_workflow(workflow_text)` le fait pour toi. Cette fonction corrige aussi un piège : PyYAML suit une ancienne règle de YAML, où `on` veut dire « vrai ». Il lit donc la clé `on:` comme `True`. Ton fichier est juste : `load_workflow` rend seulement son nom à la clé.

Voici un step, puis ce que tu reçois en Python :

```yaml
jobs:
  avertir:
    runs-on: ubuntu-latest
    steps:
      - name: Prévenir la présidente
        env:
          SMS_API_KEY: valeur-secrete-exemple
        run: bash avertir.sh
```

```python
{
    "jobs": {
        "avertir": {
            "runs-on": "ubuntu-latest",
            "steps": [
                {
                    "name": "Prévenir la présidente",
                    "env": {"SMS_API_KEY": "valeur-secrete-exemple"},
                    "run": "bash avertir.sh",
                }
            ],
        }
    }
}
```

**Quelle variable est sensible ?** Découpe son nom à chaque `_`. La variable est sensible si un de ces mots, en majuscules, est dans `SENSITIVE_WORDS`. `SMS_API_KEY` et `sms_token` sont sensibles. `MONKEY_NAME` ne l'est pas : `KEY` n'y est pas un mot entier.

**Quelle valeur est en clair ?** Une valeur est correcte si elle est, **en entier**, une lecture de secret : `${{ secrets.NOM }}`.

| Valeur | Résultat | Pourquoi |
| --- | --- | --- |
| `${{ secrets.SMS_API_KEY }}` | correcte | Elle lit un secret. |
| `${{secrets.CLE_SMS}}` | correcte | Les espaces sont facultatives, le nom est libre. |
| vide, ou `""` | ignorée | Il n'y a rien à cacher. |
| `valeur-secrete-exemple` | en clair | La valeur est dans le fichier. |
| `123456` | en clair | PyYAML donne un nombre (`int`), mais c'est bien une valeur. |
| `abc-${{ secrets.SMS_API_KEY }}` | en clair | Une partie est écrite dans le fichier. |
| `${{ SMS_API_KEY }}` | signalée aussi | Il manque `secrets.` : ce n'est pas une lecture de secret. |

**Ce que la fonction renvoie.** Une liste de tuples `(job, step, variable)`, dans l'ordre du fichier :

- `job` : la clé du job, comme `"avertir"` ;
- `step` : le `name` du step. S'il n'a pas de `name`, écris `"step 2"` pour le deuxième step du job. On compte à partir de 1, avec tous les steps ;
- `variable` : le nom de la variable, comme dans le fichier.

La fonction ne renvoie **jamais la valeur** : elle finirait affichée à l'écran. Si tout va bien, elle renvoie `[]`.

Trois cas ne doivent pas la faire planter :

- un step sans `env:` ;
- un step où `env:` est écrit sans rien dessous : Python reçoit alors `None` ;
- un job sans `steps:`.

**Les limites de ce contrôle.** Il regarde les noms, dans l'`env:` des steps seulement. Une clé écrite dans `run:`, ou une variable nommée `CODE`, lui échappe. Relis donc toujours ton workflow avant un push.

## Exemples

```python
>>> build_pages_url("koffi-kara-exemple", "site-karite")
'https://koffi-kara-exemple.github.io/site-karite/'
>>> build_pages_url("Aicha-Kara-Exemple", "aicha-kara-exemple.github.io")
'https://aicha-kara-exemple.github.io'
>>> has_entry_page(["commande.py", "index.md", "prix.md"], "/")
True
>>> has_entry_page(["index.md", "docs/prix.md"], "/docs")
False
```

Avec le workflow `avertir` montré plus haut, `find_plain_secrets` renvoie :

```python
[('avertir', 'Prévenir la présidente', 'SMS_API_KEY')]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/41-publier-et-proteger
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

Une vraie clé apparaît un jour dans un de tes workflows déjà poussés ? Corriger le fichier ne suffit pas. Révoque d'abord la clé, comme dans la leçon.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
