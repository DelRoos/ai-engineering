# Indices — Clients et stocks avec des ensembles

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un ensemble vide s'écrit `set()` (attention : `{}` crée un dictionnaire vide !). Les opérateurs sur deux ensembles `a` et `b` sont `a & b` (intersection), `a - b` (différence) et `a | b` (union).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `unique_items`, crée `result = set()`, puis pour chaque `item` de `items`, fais `cleaned = item.strip()` et `if cleaned: result.add(cleaned)`.
2. Dans `loyal_and_new_clients`, convertis `set1 = set(day1)` et `set2 = set(day2)`, puis renvoie `(set1 & set2, set2 - set1)`.
3. Dans `combined_catalog`, renvoie `sorted(market_a | market_b)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
ens_a = set(jour_1)
ens_b = set(jour_2)
return (ens_a & ens_b, ...)
```

</details>

<details>
<summary>Une erreur sur la différence ou sur l'ensemble vide ?</summary>

- L'ordre de la différence compte : `set2 - set1` donne les éléments dans `day2` qui ne sont pas dans `day1` (les nouveaux du jour 2). `set1 - set2` donnerait ceux qui ne sont pas revenus.
- `sorted(...)` renvoie toujours une `list`, même si on lui passe un `set`.

</details>
