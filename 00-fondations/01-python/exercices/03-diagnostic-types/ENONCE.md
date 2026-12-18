---
id: "0.1-ex03"
titre: "Vérifier le type d'une donnée"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Vérifier le type d'une donnée

**Objectif évalué** : O1 — identifier et vérifier le type d'une valeur avec `type()` et `isinstance()`.

## Contexte

Quand Ibrahima saisit les prix du jour dans le programme de Fatou, il lui arrive d'écrire `"100"` (du texte) au lieu de `100` (un nombre), ou de laisser passer une valeur booléenne (`True` / `False`). Avant de faire un calcul, son programme doit savoir reconnaître le type de chaque donnée.

## Ce que tu dois faire

Dans `starter/exercice.py`, remplace les deux `None`. Garde les lignes `return` qui transmettent les réponses.
Dans `kind`, mets le type de `value`. Dans `numeric`, teste si `value` est un entier ou un flottant.
Le cadre fourni extrait le nom du type et écarte les booléens.

```python
def get_type_name(value: object) -> str:
def is_valid_price(value: object) -> bool:
```

1. `get_type_name(value)` renvoie le nom du type de `value` sous forme de chaîne de caractères (`"int"`, `"float"`, `"str"`, `"bool"`, etc.). Astuce : l'objet renvoyé par `type(...)` possède un attribut `.__name__` qui contient exactement ce nom.
2. `is_valid_price(value)` renvoie `True` si `value` est un entier (`int`) ou un flottant (`float`), et `False` dans tous les autres cas — **y compris pour les booléens** `True` et `False`.

## Exemples

```python
>>> get_type_name(100)
'int'
>>> get_type_name("Sandaga")
'str'
>>> is_valid_price(100)
True
>>> is_valid_price(2.5)
True
>>> is_valid_price("100")
False
>>> is_valid_price(True)
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/03-diagnostic-types
```

Tous les tests doivent passer. Si un test échoue, lis son message pour repérer le type qui pose problème.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
