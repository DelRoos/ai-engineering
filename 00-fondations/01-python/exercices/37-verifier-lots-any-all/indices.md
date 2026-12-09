# Indices — Vérifier des lots avec any et all

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`all(...)` renvoie `True` si toutes les conditions sont vraies, et `any(...)` renvoie `True` si au moins une condition est vraie. Attention : en Python, `all([])` renvoie `True`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `all_lots_valid`, commence par `if not lots: return False`, puis renvoie `all(lot["quantity"] > 0 and lot["unit_price"] >= 0 for lot in lots)`.
2. Dans `has_urgent_order`, vérifie `threshold < 0`, puis utilise `any(bool(order.get("urgent")) and order["amount"] >= threshold for order in orders)`.
3. Dans `summarize_stock_alerts`, calcule `any(qty <= 0 for qty in stock.values())` et `sorted(name for name, qty in stock.items() if qty < min_qty)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if not lots:
    return False
return all(lot["quantity"] > 0 and ... for lot in lots)
```

</details>

<details>
<summary>Une erreur sur la liste vide ou sur l'inégalité stricte ?</summary>

- Pour `all_lots_valid([])`, Python renverrait `True` si tu ne testes pas `if not lots:` avant `all(...)`.
- Dans `summarize_stock_alerts`, `produits_bas` ne contient que les produits avec `qty < min_qty` (pas `<=`).

</details>
