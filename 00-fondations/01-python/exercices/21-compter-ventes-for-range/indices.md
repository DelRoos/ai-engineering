# Indices — Compter les ventes avec for et range

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`range(debut, fin, pas)` s'arrête **avant** `fin`. Pour inclure `max_ticket`, il faut donc passer `max_ticket + 1` comme deuxième argument. Pour parcourir une chaîne caractère par caractère, écris `for char in receipt_line:`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `sum_even_tickets`, initialise `total = 0`, puis parcours `range(2, max_ticket + 1, 2)` en ajoutant chaque valeur à `total`.
2. Si `max_ticket < 2`, la boucle `range(2, max_ticket + 1, 2)` ne fait aucun tour et `total` reste `0`.
3. Dans `count_digits_in_receipt`, initialise `digits = 0`, parcours `for char in receipt_line:`, et si `char.isdigit()` est vrai, fais `digits += 1`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
somme = 0
for numero in range(2, max_ticket + 1, 2):
    somme += ...
return somme
```

</details>

<details>
<summary>Il manque le dernier numéro pair dans ta somme ?</summary>

Rappelle-toi que la borne de fin de `range(2, max_ticket, 2)` est exclue. Si `max_ticket` vaut `8`, `range(2, 8, 2)` s'arrête à `6`. Il faut écrire `range(2, max_ticket + 1, 2)`.

</details>
