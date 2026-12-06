# Indices — Ticket de caisse avec les f-strings

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans une f-string, les deux-points `:` introduisent le format d'affichage :
- `:<12` aligne un texte à gauche sur 12 caractères ;
- `:>3` aligne à droite sur 3 caractères ;
- `:.2f` affiche 2 décimales ;
- `:,.0f` ajoute une virgule tous les 3 chiffres et enlève les décimales.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `format_amount_fcfa`, utilise `f"{amount:,.0f} FCFA"`.
2. Dans `format_receipt`, vérifie d'abord que `quantity >= 0` et `unit_price >= 0`.
3. Calcule le total puis prépare chacune des 3 lignes avec les bons spécificateurs de format.
4. Assemble les 3 lignes avec `"\n".join([...])` ou avec `\n` dans une f-string.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if quantity < 0:
    raise ValueError("...")
# Fais la même vérification pour unit_price
montant = quantity * unit_price
l1 = f"Produit : {product:<12} | Qté : {quantity:>3}"
l2 = f"Prix u. : {unit_price:.2f} FCFA"
l3 = f"Total   : {montant:,.0f} FCFA"
return "\n".join([l1, l2, l3])
```

</details>

<details>
<summary>Les colonnes ou les espaces ne correspondent pas exactement ?</summary>

Vérifie bien les espaces autour des `:` et de `|`, ainsi que les 3 espaces dans `"Total   : "` (pour que les deux-points soient alignés avec `"Produit : "` et `"Prix u. : "`). Vérifie aussi qu'il n'y a pas de `\n` à la toute fin de la troisième ligne.

</details>
