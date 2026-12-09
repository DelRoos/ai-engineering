# Indices — Carnet des prix avec un dictionnaire

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`dico.get(cle, defaut)` évite l'erreur `KeyError`. `dico.setdefault(cle, defaut)` n'écrit dans le dictionnaire que si la clé est absente. `dico.copy()` crée un nouveau dictionnaire avant d'appeler `.update(...)`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `get_price`, vérifie `if default < 0:`, puis renvoie `catalog.get(product, default)`.
2. Dans `register_default_product`, vérifie `if not product.strip():` et `if price < 0:`, puis renvoie `catalog.setdefault(product, price)`.
3. Dans `apply_price_updates`, parcours `updates.values()` pour vérifier qu'aucun prix n'est `< 0`, puis fais `updated = catalog.copy()`, `updated.update(updates)` et renvoie `updated`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
copie = catalog.copy()
copie.update(updates)
return copie
```

</details>

<details>
<summary>Le dictionnaire d'origine est modifié ou un prix de 0 FCFA pose problème ?</summary>

- Si tu écris `updated = catalog`, tu modifies l'original ! Passe bien par `.copy()`.
- Un prix de `0` FCFA est valide (`< 0` lève `ValueError`, pas `<= 0`).
- N'utilise pas `catalog[product] or default` : si le produit vaut `0`, `0 or default` renverrait `default` à tort. `.get(product, default)` gère ce cas proprement.

</details>
