# Indices — Combiner des itinéraires avec itertools

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Les fonctions de `itertools` renvoient des itérateurs paresseux : entoure le résultat avec `list(...)` pour obtenir une liste.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `list(chain.from_iterable(routes))` aplatit une liste de listes.
2. `list(combinations(drivers, 2))` produit tous les couples sans doublon ni permutation.
3. `list(product(vehicles, periods))` génère toutes les paires `(vehicule, creneau)`.
4. Dans `first_n_deliveries`, vérifie `n < 0`, puis utilise `list(islice(chain.from_iterable(routes), n))`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if n < 0:
    raise ValueError("n doit être positif ou nul.")
return list(islice(chain.from_iterable(...), ...))
```

</details>

<details>
<summary>Tu obtiens un objet `<itertools.chain ...>` au lieu d'une liste ?</summary>

Les outils de `itertools` produisent des itérateurs à la demande, pas directement des listes. Pense à convertir le résultat avec `list(...)` avant de le renvoyer.

</details>
