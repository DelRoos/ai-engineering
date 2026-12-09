# Indices — Simuler le service avec while

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise une boucle `while` avec deux variables mises à jour à chaque tour : une qui suit la quantité restante (ou l'épargne cumulée) et un compteur qui augmente de `1` à chaque passage.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `serve_clients`, vérifie d'abord `if batch_size <= 0:` pour lever `ValueError`.
2. Initialise `stock = initial_stock` et `clients = 0`, puis écris `while stock >= batch_size:`.
3. Dans `days_to_reach_target`, traite `target <= 0` (retour `0`) puis `daily_profit <= 0` (`raise ValueError(...)`) avant la boucle.
4. Initialise `saved = 0` et `days = 0`, puis boucle tant que `saved < target`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
restant = initial_stock
clients = 0
while restant >= batch_size:
    restant -= ...
    clients += 1
return clients
```

</details>

<details>
<summary>Ton programme ne s'arrête pas ou renvoie un jour de trop ?</summary>

Vérifie deux choses :
- Tu modifies bien la variable testée dans la condition du `while` (sinon la boucle tourne à l'infini).
- Tu utilises `>=` pour `serve_clients` (un stock exact permet encore de servir) et `<` pour `days_to_reach_target` (dès que `saved == target`, on s'arrête).

</details>
