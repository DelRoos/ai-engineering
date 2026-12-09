# Indices — Gérer les commandes avec des listes et du slicing

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, l'indice `0` désigne le premier élément d'une liste et l'indice `-1` désigne le dernier. Pour extraire une tranche avec un pas, la syntaxe est `liste[debut:fin:pas]`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `first_and_last`, teste d'abord `if not orders:` pour lever `ValueError`, puis renvoie `[orders[0], orders[-1]]`.
2. Dans `slice_orders`, vérifie `if start < 0 or end < 0:` avant de renvoyer `orders[start:end]`.
3. Dans `every_second_from`, vérifie `if start < 0:`, puis utilise `items[start::2]` (en laissant la borne de fin vide pour aller jusqu'au bout).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if not orders:
    raise ValueError("...")
return [orders[...], orders[...]]
```

Et pour un élément sur deux à partir de `start` :

```python
return items[start::...]
```

</details>

<details>
<summary>Une liste à un seul élément ou une borne négative pose problème ?</summary>

- Avec un seul élément `[750]`, `orders[0]` et `orders[-1]` valent tous les deux `750`, donc `[750, 750]` est bien renvoyé sans erreur.
- Vérifie bien l'opérateur de comparaison pour les bornes invalides : `< 0` lève une erreur, alors que `0` est un indice valide.

</details>
