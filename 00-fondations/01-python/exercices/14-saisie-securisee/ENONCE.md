---
id: "0.1-ex14"
titre: "Saisie utilisateur sécurisée"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Saisie utilisateur sécurisée

**Objectif évalué** : O1 — lire une saisie avec `input()`, la nettoyer et la valider sans jamais utiliser `eval()`.

## Contexte

Quand Ibrahima demande une commande au clavier avec `input()`, Python renvoie toujours une chaîne de caractères (`str`), parfois vide ou mal formée. Pour éviter les plantages et les failles de sécurité, il valide chaque saisie étape par étape — sans jamais utiliser `eval()`.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Complète aussi les valeurs `None` indiquées. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `parse_order_input`

```python
def parse_order_input(raw_input: str) -> str:
```

- Nettoie `raw_input` avec `.strip()`. Si c'est vide, lève une `ValueError`.
- Découpe sur `":"` avec `.split(":")`. S'il n'y a pas exactement 2 morceaux, lève une `ValueError`.
- Nettoie le nom du produit avec `.strip().lower()`. S'il est vide, lève une `ValueError`.
- Convertit la quantité avec `int(...strip())` (en levant `ValueError` si ce n'est pas un entier valide ou si la quantité est `<= 0`).
- Renvoie `"<produit> x<quantité>"`, par exemple `"beignet x5"`.

### 2. `ask_product_name`

```python
def ask_product_name(prompt: str = "Produit : ") -> str:
```

- Appelle `input(prompt)` pour lire la saisie.
- Nettoie la chaîne obtenue avec `.strip().lower()`.
- Si elle est vide, lève une `ValueError`.
- Sinon, renvoie le nom nettoyé.

## Exemples

```python
>>> parse_order_input("  Beignet : 5 ")
'beignet x5'
>>> parse_order_input("Beignet : 0")
ValueError: La quantité doit être strictement positive, reçu 0
>>> ask_product_name("Produit : ")  # si l'utilisateur tape "  Bissap "
'bissap'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/14-saisie-securisee
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
