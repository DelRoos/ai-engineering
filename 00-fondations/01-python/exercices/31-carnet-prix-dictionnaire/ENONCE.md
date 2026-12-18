---
id: "0.1-ex31"
titre: "Carnet des prix avec un dictionnaire"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Carnet des prix avec un dictionnaire

**Objectif évalué** : O3 — lire et mettre à jour un dictionnaire sans erreur avec `get`, `setdefault`, `copy` et `update`.

## Contexte

Ibrahima tient le carnet des prix de Fatou au marché de Sandaga dans un dictionnaire `{produit: prix_fcfa}`. Pour éviter que le programme ne plante avec `KeyError` sur un produit inconnu, pour ajouter un produit sans écraser un prix existant et pour appliquer une nouvelle grille tarifaire sans modifier l'ancienne, il utilise les méthodes dédiées des dictionnaires.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `get_price`

```python
def get_price(catalog: dict[str, int], product: str, default: int = 0) -> int:
```

- Si `default < 0`, lève une `ValueError`.
- Renvoie le prix de `product` dans `catalog`, ou `default` s'il n'y figure pas (avec `.get()`).

### 2. `register_default_product`

```python
def register_default_product(catalog: dict[str, int], product: str, price: int) -> int:
```

- Si `product.strip()` est vide ou si `price < 0`, lève une `ValueError`.
- Ajoute `product: price` dans `catalog` **uniquement** si `product` n'y est pas encore (avec `.setdefault()`).
- Renvoie le prix final du produit dans `catalog`.

### 3. `apply_price_updates`

```python
def apply_price_updates(catalog: dict[str, int], updates: dict[str, int]) -> dict[str, int]:
```

- Si un prix dans `updates` est strictement négatif, lève une `ValueError`.
- Crée une copie de `catalog`, applique `updates` avec `.update()`, et renvoie la copie sans modifier `catalog`.

## Exemples

```python
>>> catalog = {"Beignet": 100, "Bissap": 250}
>>> get_price(catalog, "Ataya", 150)
150
>>> register_default_product(catalog, "Beignet", 200)
100
>>> apply_price_updates(catalog, {"Bissap": 300, "Bouye": 400})
{'Beignet': 100, 'Bissap': 300, 'Bouye': 400}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/31-carnet-prix-dictionnaire
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
