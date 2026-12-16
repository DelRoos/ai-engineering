# Indices — Pipeline de générateurs Mobile Money

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. `parse_transactions` : commence par `stripped = line.strip()` et `if not stripped: continue`.
2. `filter_completed` : teste `if tx["status"] == "OK" and tx["amount"] >= min_amount:` puis `yield tx`.
3. `total_by_city` : passe le résultat de `parse_transactions(lines)` directement à `filter_completed(...)`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour découper une ligne proprement :
```python
tx_id, city, amount_text, status = (part.strip() for part in stripped.split(";"))
```
Puis construis le dictionnaire avec `"amount": int(amount_text)` et fais `yield`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `total_by_city`, enchaîne les deux générateurs sur une ligne ou en deux étapes :
```python
flux_valide = filter_completed(parse_transactions(lines), min_amount=min_amount)
```
Puis passe `(tx["amount"] for tx in flux_valide if ...)` à `sum(...)`.

</details>

<details>
<summary>Une erreur ValueError sur int(...) ou trop d'éléments à déballer ?</summary>

Vérifie que tu ignores bien les lignes vides (ou ne contenant que des espaces) avant d'appeler `.split(";")`.

</details>
