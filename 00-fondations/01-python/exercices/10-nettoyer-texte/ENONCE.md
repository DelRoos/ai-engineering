---
id: "0.1-ex10"
titre: "Nettoyer du texte et créer un code"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Nettoyer du texte et créer un code

**Objectif évalué** : O1 — manipuler des chaînes de caractères avec les indices, `len()`, `strip()`, `lower()`, `upper()` et `replace()`.

## Contexte

Au marché de Sandaga, Ibrahima reçoit des fiches produits tapées à la hâte, avec des espaces en trop, des majuscules irrégulières et des tirets bas (`_`). Avant de les ranger dans le cahier de Fatou, il veut uniformiser les noms et générer un petit code d'étiquette pour chaque produit.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `clean_product_name`

```python
def clean_product_name(raw_name: str) -> str:
```

- Enlève les espaces (et retours à la ligne) au début et à la fin avec `.strip()`.
- Remplace tous les tirets bas `"_"` par des espaces `" "` avec `.replace()`.
- Passe tout le texte en minuscules avec `.lower()`.

### 2. `make_code`

```python
def make_code(label: str) -> str:
```

- Nettoie `label` avec `.strip()` et mets-le en majuscules avec `.upper()`.
- Si le texte nettoyé est vide (longueur `0`), lève une erreur `ValueError`.
- Sinon, renvoie une chaîne de la forme `<première lettre><dernière lettre>-<longueur>`, par exemple `"BT-7"` pour `"beignet"`.

## Exemples

```python
>>> clean_product_name("  Beignet_Mil ")
'beignet mil'
>>> make_code("beignet")
'BT-7'
>>> make_code("   ")
ValueError: Le libellé du produit ne peut pas être vide.
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/10-nettoyer-texte
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
