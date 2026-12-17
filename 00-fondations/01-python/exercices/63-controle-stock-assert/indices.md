# Indices — Contrôle de stock et invariants avec assert

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. `assert` sert à vérifier une condition interne qui ne devrait jamais être fausse (elle lève `AssertionError`), tandis que `raise ValueError(...)` sert à rejeter une entrée invalide.
2. Pour ne pas modifier `stock` sur place dans `transfer_stock`, utilise `updated = dict(stock)` ou `stock.copy()`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `merge_stock_batches`, commence par `assert isinstance(batches, list), "batches doit être une liste."`. Ensuite, dans la boucle, fais `cleaned = product.strip()` et vérifie `if not cleaned:` puis `if quantity < 0:` avant d'ajouter `quantity` à `totals[cleaned]`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `transfer_stock`, vérifie dans l'ordre : `if product not in stock: raise KeyError(...)`, `if quantity <= 0: raise ValueError(...)`, `if quantity > stock[product]: raise ValueError(...)`, puis `updated = dict(stock)`, `updated[product] -= quantity`, `assert updated[product] >= 0`, `return updated`.

</details>

<details>
<summary>Le dictionnaire d'origine est modifié dans transfer_stock ?</summary>

Écrire `updated = stock` ne copie pas le dictionnaire : les deux variables pointent vers le même objet en mémoire. Utilise `updated = dict(stock)` ou `updated = stock.copy()`.

</details>
