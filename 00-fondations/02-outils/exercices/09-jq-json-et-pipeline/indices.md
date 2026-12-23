# Indices — Lire du JSON avec jq et enchaîner un pipeline

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Écris une petite fonction `_format_jq_value(value, raw_output)` : si `raw_output and isinstance(value, str)`, renvoie `value` ; sinon renvoie `json.dumps(value, ensure_ascii=False)`.
2. `json.dumps(None)` renvoie directement `"null"`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `jq_extract`, si `index is not None`, vérifie `index >= len(data) or index < -len(data)` pour renvoyer `"null"` sans déclencher d'`IndexError`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `process_cooperative_pipeline`, appelle `jq_select(raw, "ville", equals_value=ville)` puis `jq_select(..., "poids_kg", min_value=min_poids)`. Trie ensuite les codes avec `sorted(...)` et compte les produits en parcourant `sorted(str(lot["produit"]) for lot in filtres)`.

</details>

<details>
<summary>Attention aux indices négatifs et aux booléens en Python !</summary>

- En Python, `isinstance(True, int)` vaut `True`. Vérifie `not isinstance(val, bool)` avant de comparer un nombre dans `jq_select`.
- L'indice `-1` est valide pour accéder au dernier élément : la borne inférieure est `-len(data)`.

</details>
