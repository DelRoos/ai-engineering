---
id: "0.1-ex44"
titre: "Éviter le piège des valeurs par défaut modifiables"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Éviter le piège des valeurs par défaut modifiables

**Objectif évalué** : O4 (utiliser `None` comme valeur par défaut à la place d'une liste, d'un dictionnaire ou d'un ensemble).

## Contexte

Au marché de Maképé à Douala, Nadine prépare des paniers de légumes et enregistre les ventes de ses clientes. Dans son ancien script, elle avait écrit `basket=[]` comme valeur par défaut : les articles d'une cliente apparaissaient dans le panier de la cliente suivante ! Elle réécrit ses fonctions proprement avec `None`.

## Ce que tu dois faire

Le cadre `def` fournit les signatures avec `= None`. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `add_item_to_basket`

```python
def add_item_to_basket(item: str, basket: list[str] | None = None) -> list[str]:
```

- Si `basket is None`, initialise `basket = []`.
- Ajoute `item` à `basket` et renvoie `basket`.

### 2. `register_sale`

```python
def register_sale(
    product: str,
    quantity: int,
    ledger: dict[str, int] | None = None,
) -> dict[str, int]:
```

- Si `ledger is None`, initialise `ledger = {}`.
- Ajoute `quantity` à la quantité existante de `product` dans `ledger` (ou initialise à `quantity` si le produit est absent) et renvoie `ledger`.

### 3. `collect_tags`

```python
def collect_tags(
    new_tags: list[str],
    existing: set[str] | None = None,
) -> set[str]:
```

- Si `existing is None`, initialise `existing = set()`.
- Ajoute toutes les étiquettes de `new_tags` dans `existing` et renvoie `existing`.

## Exemples

```python
>>> add_item_to_basket("Tomate")
['Tomate']
>>> add_item_to_basket("Oignon")
['Oignon']
>>> register_sale("Savon", 2)
{'Savon': 2}
>>> collect_tags(["frais", "local"])
{'frais', 'local'}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/44-panier-defaut-modifiable
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
