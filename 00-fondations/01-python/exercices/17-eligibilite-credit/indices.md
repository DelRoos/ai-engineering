# Indices — Décider l'éligibilité au crédit

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, `not`, `and` et `or` ont un ordre de priorité (`not` d'abord, puis `and`, puis `or`). Utilise des parenthèses dès que tu mélanges `and` et `or` pour que le sens reste clair.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `can_buy_on_credit`, assemble les 4 conditions avec `and` : `is_regular`, `not has_unpaid_debt`, `amount > 0` et `amount <= 5000`.
2. Dans `needs_manager_approval`, regroupe les deux cas de montant entre parenthèses avec `or`, puis relie le tout avec `not is_vip and (...)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
return not is_vip and (amount > 20000 or (is_weekend and amount >= ...))
```

</details>

<details>
<summary>Un client VIP se voit quand même demander une validation ?</summary>

Sans parenthèses autour du `or`, Python évalue `(not is_vip and amount > 20000) or (is_weekend and amount >= 10000)`. Le week-end, `not is_vip` est alors ignoré ! Ajoute des parenthèses autour de la partie `or`.

</details>
