# Indices — Grouper des colis avec defaultdict

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`defaultdict(list)`, `defaultdict(int)` et `defaultdict(set)` créent automatiquement une liste vide, `0` ou un ensemble vide dès qu'une nouvelle clé est lue.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `group_parcels_by_city`, crée `grouped = defaultdict(list)`, parcours `for city, parcel_id in parcels:` et appelle `grouped[city].append(parcel_id)`.
2. Dans `sum_weights_by_category`, utilise `totals = defaultdict(int)`, vérifie `if weight < 0: raise ValueError(...)`, puis fais `totals[category] += weight`.
3. Dans `unique_senders_by_city`, utilise `senders = defaultdict(set)` et `senders[city].add(sender)`.
4. Renvoie `dict(...)` à la fin de chaque fonction.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
grouped = defaultdict(list)
for ville, colis in parcels:
    grouped[ville].append(...)
```

</details>

<details>
<summary>Une erreur sur defaultdict(list()) avec des parenthèses ?</summary>

On passe la **fonction fabrique** sans parenthèses : `defaultdict(list)`, `defaultdict(int)`, `defaultdict(set)` — jamais `defaultdict(list())`, car `defaultdict` attend un objet appelable qui fabriquera une nouvelle valeur à chaque clé absente.

</details>
