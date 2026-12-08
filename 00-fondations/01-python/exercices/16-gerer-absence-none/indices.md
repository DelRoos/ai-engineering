# Indices — Gérer l'absence de valeur avec None

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, on teste toujours l'absence de valeur avec `is None` ou `is not None`, jamais avec `if not amount:` car `0` est considéré comme faux par `not`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `format_price`, commence par `if amount is None: return "Prix non fixé"`.
2. Sinon, renvoie `f"{amount} FCFA"`.
3. Dans `apply_discount`, écris un `if discount is None:` avec `pass`, puis un `else:` qui met à jour `price = max(0, price - discount)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if ... is None:
    pass  # rien à modifier
else:
    price = max(0, ... - ...)
return price
```

</details>

<details>
<summary>Tu obtiens <code>Prix non fixé</code> quand <code>amount</code> vaut <code>0</code> ?</summary>

Tu as probablement écrit `if not amount:` ou `if amount == False:`. En Python, `0` est évalué comme faux dans une condition, alors que `0 is None` vaut toujours `False`. Remplace par `if amount is None:`.

</details>
