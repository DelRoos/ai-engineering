# Indices — Bilan d'une livraison à Adjamé

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Traite le problème en trois temps bien séparés : d'abord les vérifications de type (qui lèvent `TypeError` si besoin), ensuite les deux calculs dans des variables intermédiaires, et enfin la construction de la chaîne de retour.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Contrôle `item_name` avec `isinstance(..., str)`.
2. Pour chacun des trois nombres (`unit_price`, `quantity`, `transport_fee`), rejette la valeur si elle est un `bool` **ou** si elle n'est pas un `int`.
3. Multiplie `unit_price` par `quantity`, retire `transport_fee`, puis assemble la phrase demandée avec une f-string.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour rejeter un mauvais entier, tu peux écrire un test de ce genre pour chaque paramètre numérique :

```python
if isinstance(valeur, bool) or not isinstance(valeur, int):
    raise TypeError("...")
```

Une fois les quatre paramètres vérifiés, calcule le montant brut, puis le montant net, et renvoie la f-string en vérifiant l'ordre : `quantity` apparaît avant `unit_price`.

</details>

<details>
<summary>Le test accepte <code>True</code> ou <code>False</code> au lieu de lever <code>TypeError</code> ?</summary>

En Python, `isinstance(True, int)` renvoie `True` parce que `bool` hérite de `int`. Pense à tester `isinstance(x, bool)` en plus de `not isinstance(x, int)` pour bloquer les booléens.

</details>
