---
id: "0.1-ex12"
titre: "Chercher dans un texte et contrôler des étiquettes"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Chercher dans un texte et contrôler des étiquettes

**Objectif évalué** : O1 — rechercher dans une chaîne avec `in`, `.find()`, `.count()`, `.startswith()` et `.endswith()`.

## Contexte

Fatou étiquette ses produits avec des codes de référence comme `"SND-BISSAP-XOF"`. De son côté, Ibrahima reçoit des messages de fournisseurs et veut repérer rapidement si un mot-clé apparaît, combien de fois, et à quel endroit.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Complète aussi les valeurs `None` indiquées. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `is_valid_reference`

```python
def is_valid_reference(reference: str) -> bool:
```

Renvoie `True` si et seulement si `reference` respecte **toutes** ces règles :
- commence par `"SND-"` (`.startswith(...)`) ;
- se termine par `"-XOF"` (`.endswith(...)`) ;
- ne contient aucun espace (`" " not in reference`) ;
- contient au moins 2 tirets `"-"` (`.count("-") >= 2`) ;
- a une longueur strictement supérieure à 8 (`len(reference) > 8`).

### 2. `analyze_message`

```python
def analyze_message(message: str, keyword: str) -> str:
```

- Si `keyword` est vide (`""`), lève une erreur `ValueError`.
- Si `keyword` n'est pas dans `message` (`in`), renvoie `"absent"`.
- Sinon, calcule le nombre d'occurrences (`.count()`) et l'indice de la première occurrence (`.find()`), et renvoie `"trouvé <N> fois (indice <I>)"`.

## Exemples

```python
>>> is_valid_reference("SND-BISSAP-XOF")
True
>>> is_valid_reference("DKR-BISSAP-XOF")
False
>>> analyze_message("Stock sucre ok, sucre commandé", "sucre")
'trouvé 2 fois (indice 6)'
>>> analyze_message("Stock farine ok", "sucre")
'absent'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/12-chercher-mot
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
