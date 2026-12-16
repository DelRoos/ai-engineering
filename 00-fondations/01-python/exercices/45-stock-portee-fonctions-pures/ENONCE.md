---
id: "0.1-ex45"
titre: "Fonctions pures et portée pour gérer un stock"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Fonctions pures et portée pour gérer un stock

**Objectif évalué** : O4 (écrire des fonctions pures qui travaillent uniquement avec leurs variables locales sans modifier leurs arguments ni dépendre de variables globales).

## Contexte

À Bamako, Seydou gère le stock d'une coopérative de céréales (mil, sorgho, niébé, maïs). Pour tester plusieurs scénarios de vente sans écraser les chiffres réels de la journée, il veut des fonctions **pures** : aucune variable globale, et les dictionnaires reçus en paramètre ne doivent jamais être modifiés.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `apply_restock`

```python
def apply_restock(stock: dict[str, int], product: str, quantity: int) -> dict[str, int]:
```

- Renvoie un **nouveau** dictionnaire contenant les mêmes produits que `stock`, avec `product` augmenté de `quantity` (ou créé à `quantity` s'il était absent).
- Le dictionnaire `stock` reçu en argument doit rester intact.

### 2. `filter_low_stock`

```python
def filter_low_stock(stock: dict[str, int], threshold: int) -> dict[str, int]:
```

- Renvoie un **nouveau** dictionnaire ne contenant que les produits dont la quantité est **strictement inférieure** (`<`) à `threshold`.

### 3. `simulate_sales`

```python
def simulate_sales(
    stock: dict[str, int],
    sales: list[tuple[str, int]],
) -> tuple[dict[str, int], int]:
```

- Travaille sur une copie de `stock` pour ne pas modifier l'original.
- Pour chaque couple `(product, requested)` de `sales` :
  - la quantité effectivement vendue est au maximum ce qui est disponible en stock (`min(available, requested)`), et `0` si le produit n'est pas dans `stock` ;
  - si `product` est présent dans le stock, diminue sa quantité de ce qui a été vendu ;
  - cumule les unités vendues dans `total_sold`.
- Renvoie le tuple `(nouveau_stock, total_sold)`.

## Exemples

```python
>>> s = {"Mil": 20, "Sorgho": 5}
>>> apply_restock(s, "Mil", 10)
{'Mil': 30, 'Sorgho': 5}
>>> s
{'Mil': 20, 'Sorgho': 5}
>>> filter_low_stock(s, 10)
{'Sorgho': 5}
>>> simulate_sales(s, [("Mil", 6), ("Sorgho", 8)])
({'Mil': 14, 'Sorgho': 0}, 11)
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/45-stock-portee-fonctions-pures
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
