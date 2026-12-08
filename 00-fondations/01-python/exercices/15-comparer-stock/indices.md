# Indices — Comparer le stock et décider

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, une comparaison comme `quantity >= minimum` produit déjà un booléen (`True` ou `False`). Pour `classify_stock`, enchaîne les conditions dans l'ordre croissant avec `if`, `elif` et `else`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `is_stock_sufficient`, tu peux écrire directement `return quantity >= minimum`.
2. Dans `classify_stock`, commence par `if quantity <= 0:`.
3. Ajoute ensuite `elif quantity < 20:`, puis `elif quantity < 50:`, et enfin `else:`.
4. Vérifie que chaque `return` est bien indenté de 4 espaces sous son `if`, `elif` ou `else`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if quantity <= ...:
    return "rupture"
elif quantity < ...:
    return "..."
elif ...:
    return "..."
else:
    return "..."
```

</details>

<details>
<summary>Tu obtiens une <code>IndentationError</code> ou des bornes fausses ?</summary>

Vérifie que tous les blocs sous `if`, `elif` et `else` ont exactement 4 espaces d'indentation, et que les deux-points `:` sont présents à la fin de chaque ligne de condition. Attention aussi à `<= 0` (et non `== 0`) pour la rupture.

</details>
