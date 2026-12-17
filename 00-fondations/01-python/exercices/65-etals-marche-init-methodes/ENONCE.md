---
id: "0.1-ex65"
titre: "Étals de marché avec __init__ et méthodes"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Étals de marché avec `__init__` et méthodes

**Objectif évalué** : O6 (modéliser un problème avec une classe, initialiser chaque instance avec `__init__` et `self`, écrire des méthodes d'instance et tester le type avec `isinstance`).

## Contexte

À Dakar, au marché Sandaga, Fatou et son neveu Ibrahima gèrent plusieurs étals de beignets et de jus. Jusqu'ici, leurs scripts utilisaient des dictionnaires séparés des fonctions, ce qui provoquait des oublis de mise à jour du stock ou de la recette. Tu vas regrouper données et actions dans une classe `MarketStand`.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète la classe `MarketStand` et la fonction `count_valid_stands`.

### 1. Constructeur `MarketStand(product, unit_price, stock=0, tags=None)`

- Nettoie `product` avec `.strip()`. Si le texte nettoyé est vide, lève `ValueError`.
- Si `unit_price <= 0`, lève `ValueError`.
- Si `stock < 0`, lève `ValueError`.
- Enregistre `self.product` (nettoyé), `self.unit_price`, `self.stock`, `self.revenue = 0`.
- Pour `self.tags`, crée une nouvelle liste vide si `tags is None`, ou une copie `list(tags)` sinon (aucun partage entre instances ni avec la liste passée).

### 2. Méthode `sell(self, quantity)`

- Si `quantity <= 0` ou `quantity > self.stock`, lève `ValueError` sans modifier l'étal.
- Diminue `self.stock` de `quantity`.
- Calcule le montant `quantity * self.unit_price`, ajoute-le à `self.revenue` et renvoie ce montant.

### 3. Méthode `restock(self, quantity)`

- Si `quantity <= 0`, lève `ValueError`.
- Ajoute `quantity` à `self.stock` et renvoie le nouveau stock.

### 4. Méthodes `stock_value(self)` et `summary(self)`

- `stock_value()` renvoie `self.stock * self.unit_price`.
- `summary()` renvoie la chaîne : `"<product> : <stock> en stock, <revenue> FCFA encaissés"`.

### 5. Fonction `count_valid_stands(items)`

- Parcourt `items` et renvoie le nombre d'éléments qui sont des instances de `MarketStand` (avec `isinstance`).

## Exemples

```python
>>> stand = MarketStand("Beignets mil", 100, stock=30)
>>> stand.sell(5)
500
>>> stand.stock
25
>>> stand.summary()
'Beignets mil : 25 en stock, 500 FCFA encaissés'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/65-etals-marche-init-methodes
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
