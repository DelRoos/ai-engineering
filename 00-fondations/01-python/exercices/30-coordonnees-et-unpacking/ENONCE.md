---
id: "0.1-ex30"
titre: "Fiches de livraison avec des tuples et unpacking"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Fiches de livraison avec des tuples et unpacking

**Objectif évalué** : O3 — représenter des données fixes avec des tuples et les extraire proprement par déballage (*unpacking*).

## Contexte

Chaque matin au marché de Sandaga, Fatou reçoit ses livraisons d'ingrédients. Une fois la livraison validée, la fiche d'un lot ne doit plus être modifiée par erreur : Ibrahima l'enregistre donc dans un **tuple** `(produit, quantite, prix_unitaire)`. Il veut ensuite calculer le coût de chaque lot et le bilan de toutes les livraisons.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `create_lot`

```python
def create_lot(product: str, quantity: int, unit_price: int) -> tuple[str, int, int]:
```

- Nettoie `product` avec `.strip()`. Si le résultat est vide, lève une `ValueError`.
- Si `quantity <= 0` ou `unit_price < 0`, lève une `ValueError`.
- Renvoie le tuple `(produit_nettoye, quantity, unit_price)`.

### 2. `lot_total`

```python
def lot_total(lot: tuple[str, int, int]) -> tuple[str, int]:
```

- Déballe `lot` en trois variables (`product, quantity, unit_price = lot`).
- Renvoie le tuple `(product, quantity * unit_price)`.

### 3. `unpack_summary`

```python
def unpack_summary(lots: list[tuple[str, int, int]]) -> tuple[int, int]:
```

- Parcourt la liste `lots` en déballant chaque tuple directement dans la boucle `for`.
- Renvoie un tuple `(quantite_totale, valeur_totale)` (ou `(0, 0)` si la liste est vide).

## Exemples

```python
>>> create_lot("  Farine  ", 10, 500)
('Farine', 10, 500)
>>> lot_total(("Farine", 10, 500))
('Farine', 5000)
>>> unpack_summary([("Farine", 10, 500), ("Sucre", 5, 600)])
(15, 8000)
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/30-coordonnees-et-unpacking
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
