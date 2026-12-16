# Indices — Éviter le piège des valeurs par défaut modifiables

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, on teste la valeur `None` avec `is None` (et non `== None`), puis on crée une nouvelle collection vide dans le corps de la fonction.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Pour un panier : `if basket is None: basket = []`, puis `basket.append(item)`.
2. Pour un dictionnaire : `if ledger is None: ledger = {}`, puis `ledger[product] = ledger.get(product, 0) + quantity`.
3. Pour un ensemble : `if existing is None: existing = set()`, puis `existing.update(new_tags)` (attention, `{}` crée un dictionnaire vide, pas un ensemble vide).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if registre is None:
    registre = {}
registre[article] = registre.get(article, 0) + quantite
```

</details>

<details>
<summary>TypeError ou dictionnaire au lieu d'un ensemble ?</summary>

- Dans `collect_tags`, écris `existing = set()` et jamais `existing = {}` : `{}` est un dictionnaire vide et n'a pas de méthode `.update(liste)` pour des chaînes simples.

</details>
