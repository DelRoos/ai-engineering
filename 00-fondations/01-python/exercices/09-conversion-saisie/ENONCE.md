---
id: "0.1-ex09"
titre: "Conversion de saisies et ticket"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Conversion de saisies et ticket

**Objectif évalué** : O1 — convertir entre `str`, `int` et `float`, et gérer `ValueError` sur une saisie invalide.

## Contexte

Quand Ibrahima tape un prix ou une quantité dans son programme, Python reçoit toujours du texte (`str`). Avant de faire une multiplication, il doit convertir ces textes en nombres, refuser proprement les saisies incorrectes avec `ValueError`, puis retransformer le résultat en texte pour l'afficher sur un ticket.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Complète aussi les valeurs `None` indiquées. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `parse_quantity`

```python
def parse_quantity(raw_quantity: str) -> int:
```

- `raw_quantity` est un texte saisi par l'utilisateur (éventuellement entouré d'espaces).
- La fonction le convertit en `int`.
- Si le texte ne représente pas un entier valide (par exemple `"abc"`, `""`, `"3.5"`) ou si l'entier obtenu est négatif (`< 0`), la conversion ou le contrôle fourni lève une `ValueError`.

### 2. `format_line_total`

```python
def format_line_total(raw_price: str, raw_quantity: str) -> str:
```

- `raw_price` est un prix unitaire saisi en texte (entier ou décimal, positif ou nul).
- `raw_quantity` est une quantité saisie en texte.
- La fonction convertit `raw_price` en `float` (en levant `ValueError` si le texte est invalide ou négatif), convertit `raw_quantity` avec `parse_quantity`, calcule le total arrondi à 2 décimales (`round(..., 2)`), et le renvoie converti en `str`.

## Exemples

```python
>>> parse_quantity(" 15 ")
15
>>> parse_quantity("abc")
ValueError: ...
>>> format_line_total("250.5", "2")
'501.0'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/09-conversion-saisie
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
