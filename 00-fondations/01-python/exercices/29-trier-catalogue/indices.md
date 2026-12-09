# Indices — Trier le catalogue et les ventes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Contrairement à `.sort()` qui modifie la liste sur place, la fonction `sorted()` renvoie une **nouvelle** liste triée. Elle accepte les paramètres `reverse=True` et `key=...`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `sort_amounts_desc`, appelle `sorted(amounts, reverse=True)`.
2. Dans `sort_by_name_length`, appelle `sorted(names, key=len)` (sans parenthèses après `len`).
3. Dans `top_n_sales`, vérifie `if n < 0:`, puis trie par ordre décroissant et prends les `n` premiers éléments avec le slicing `[:n]`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if n < 0:
    raise ValueError("...")
return sorted(amounts, reverse=True)[:...]
```

</details>

<details>
<summary>Tu obtiens TypeError ou la liste d'origine est modifiée ?</summary>

- N'écris pas `key=len()`, passe la fonction sans parenthèses : `key=len`.
- Utilise `sorted(...)` au lieu de `.sort()`, car `.sort()` modifie la liste d'origine et renvoie `None`.

</details>
