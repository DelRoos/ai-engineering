---
id: "0.2-ex31"
titre: "Vérifier ses messages de commit et ses noms de branche"
module: "0.2"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Vérifier ses messages de commit et ses noms de branche

**Objectif évalué** : O5 — travailler sur une branche selon les règles de l'équipe : bons noms de branche et bons messages de commit.

## Contexte

Koffi et Aïcha, à Lomé, construisent le site de la coopérative de karité de Kara. Ils ont adopté GitHub flow : une branche par tâche, puis la fusion dans `main`. Avant de proposer leur travail, ils veulent un petit contrôle automatique. Un script relit leurs messages de commit et leurs noms de branche.

Tu écris ce script en Python. Il ne lance pas Git : il lit seulement du texte. Les règles viennent de deux leçons du chapitre 7. La première est « Écrire de bons messages de commit ». La seconde est « Les façons de travailler avec des branches ».

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions. Les deux limites sont déjà écrites en haut du fichier : `MAX_TITLE_LENGTH = 50` et `MAX_BODY_LINE_LENGTH = 72`.

### 1. `check_commit_message(message)`

```python
def check_commit_message(message: str) -> list[str]:
```

`message` est le texte complet d'un message de commit. La fonction renvoie la liste des problèmes trouvés, sous forme de codes courts. Si le message respecte les règles, elle renvoie une liste vide `[]`.

Prépare d'abord les lignes :

- Découpe le message en lignes avec `splitlines()`.
- Comme Git, ignore les lignes vides au début et à la fin du message.
- Une ligne faite seulement d'espaces compte comme une ligne vide.
- Le **titre** est la première ligne qui reste. Les lignes suivantes forment la suite du message.

Puis cherche les problèmes, dans cet ordre :

| Code | Quand l'ajouter |
| --- | --- |
| `"message-vide"` | Il ne reste aucune ligne. Dans ce cas, renvoie `["message-vide"]` seul. |
| `"titre-trop-long"` | Le titre fait **plus de** 50 caractères. 50 caractères tout juste, c'est permis. |
| `"ligne-vide-manquante"` | Le message a une suite, et sa deuxième ligne n'est pas vide. |
| `"ligne-corps-trop-longue"` | Une ligne de la suite fait **plus de** 72 caractères. Ajoute ce code une seule fois, même si plusieurs lignes sont trop longues. |

Le titre n'est pas une ligne de la suite : la limite de 72 ne s'applique pas à lui. Un titre seul, sans suite, est permis.

`len()` compte les caractères : une lettre accentuée, comme `é`, compte pour un.

### 2. `parse_conventional(title)`

```python
def parse_conventional(title: str) -> dict[str, str | None]:
```

`title` est un titre de commit. S'il suit la convention Conventional Commits de la leçon, la fonction renvoie un dictionnaire à trois clés :

- `"type"` : le type, écrit avant les deux-points, comme `feat`, `fix`, `docs` ou `test` ;
- `"scope"` : l'étendue (*scope*) écrite entre parenthèses, ou `None` s'il n'y en a pas ;
- `"description"` : le texte après les deux-points, sans les espaces au bord.

Les deux formes acceptées sont `type: description` et `type(étendue): description`. Voici les règles précises :

- Le premier `": "` (deux-points suivi d'un espace) sépare l'en-tête de la description.
- La description ne doit pas être vide, ni faite seulement d'espaces.
- L'en-tête a une étendue s'il contient `(` et finit par `)`. Le type est avant la première `(`, l'étendue entre cette `(` et la `)` finale.
- Le type ne doit pas être vide, ni contenir d'espace ou de parenthèse.
- L'étendue, si elle existe, suit la même règle : non vide, sans espace ni parenthèse.
- Garde le type tel qu'il est écrit : la leçon dit que la casse est libre. `Fix` reste `Fix`.

Si une règle n'est pas respectée, lève une `ValueError`. Son message, en français, dit ce qui ne va pas.

### 3. `check_branch_name(name)`

```python
def check_branch_name(name: str) -> list[str]:
```

`name` est un nom de branche. La leçon conseille des minuscules, des tirets entre les mots, et aucun espace : Git refuse les espaces. La fonction renvoie la liste des problèmes, dans cet ordre :

| Code | Quand l'ajouter |
| --- | --- |
| `"nom-vide"` | Le nom est vide, ou fait seulement d'espaces. Dans ce cas, renvoie `["nom-vide"]` seul. |
| `"espace"` | Le nom contient au moins un espace `" "`. |
| `"majuscule"` | Le nom contient au moins une lettre majuscule, avec ou sans accent (`A`, `É`…). |

Les chiffres, les points, les tirets et les lettres accentuées minuscules sont permis. Si le nom est correct, la fonction renvoie `[]`.

## Exemples

```python
>>> check_commit_message("Ajoute la page des producteurs\n\nLes acheteurs veulent voir qui fabrique le beurre.\n")
[]
>>> check_commit_message("Ajoute la page des producteurs\navec leurs photos")
['ligne-vide-manquante']
>>> check_commit_message("")
['message-vide']
>>> parse_conventional("feat(catalogue): ajoute le savon liquide")
{'type': 'feat', 'scope': 'catalogue', 'description': 'ajoute le savon liquide'}
>>> parse_conventional("fix: répare le lien du menu")
{'type': 'fix', 'scope': None, 'description': 'répare le lien du menu'}
>>> parse_conventional("Ajoute la page contact")
ValueError: Le titre 'Ajoute la page contact' n'a pas la forme « type: description »…
>>> check_branch_name("ajout-page-producteurs")
[]
>>> check_branch_name("Ajout Page")
['espace', 'majuscule']
```

Ton message d'erreur peut être différent : les tests vérifient seulement qu'une `ValueError` est levée, avec un message non vide.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/31-messages-et-workflow
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
