# Indices — La facture du cahier d'Ibrahima

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Il y a deux opérations arithmétiques à enchaîner : une multiplication pour obtenir le montant brut, puis une soustraction pour appliquer la remise.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Range dans une variable le produit de `unit_price` par `quantity`.
2. Retire `discount` à cette valeur.
3. Renvoie le résultat final avec `return`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
gross = unit_price * quantity
net = gross - ...
```

Il ne te reste qu'à compléter la soustraction et renvoyer `net`.

</details>

<details>
<summary>Le résultat est trop grand au lieu d'être réduit ?</summary>

Vérifie que tu as bien utilisé le signe `-` pour la remise (`discount`) et non `+`. La remise diminue le montant à payer.

</details>
