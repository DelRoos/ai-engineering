---
id: "0.1-ex84"
titre: "Style PEP 8 et formatage façon ruff"
module: "0.1"
objectifs: [O7]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Style PEP 8 et formatage façon `ruff`

**Objectif évalué** : O7 (vérifier les conventions PEP 8 et nettoyer la mise en forme du code).

## Contexte

À Douala, Nadia relit les scripts Python de son équipe avant de les publier. En plus de lancer `ruff check` et `ruff format` dans son terminal, elle veut coder un petit vérificateur hors ligne capable de repérer les lignes trop longues, les espaces en fin de ligne, les noms contraires à PEP 8 et de normaliser l'indentation.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `check_line_lengths(source: str, max_length: int = 88) -> list[int]` :
   - Lève `ValueError` si `max_length <= 0`.
   - Renvoie la liste des numéros de ligne (à partir de `1`) dont la longueur dépasse strictement `max_length`.
2. `find_trailing_whitespace(source: str) -> list[int]` :
   - Renvoie la liste des numéros de ligne (à partir de `1`) qui se terminent par un espace (`" "`) ou une tabulation (`"\t"`).
3. `clean_whitespace(source: str) -> str` :
   - Si `source` est vide, renvoie `""`.
   - Pour chaque ligne, supprime les espaces et tabulations en fin de ligne, remplace chaque tabulation en début de ligne par 4 espaces, puis termine le texte par un unique `"\n"`.
4. `check_pep8_names(names: list[str]) -> dict[str, list[str]]` :
   - Classe chaque identifiant dans :
     - `"snake_case"` : uniquement minuscules `a-z`, chiffres `0-9` et `_`, ne commence pas par un chiffre, non vide ;
     - `"pascal_case"` : commence par une majuscule `A-Z`, suivi uniquement de lettres ou chiffres (sans `_`) ;
     - `"invalid"` : tout autre cas.

## Exemples

```python
>>> check_line_lengths("a = 1\n" + "x" * 90)
[2]
>>> clean_whitespace("def f():  \n\treturn 1")
'def f():\n    return 1\n'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/84-pep8-et-ruff
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
