# Indices — Facturation mobile money et arguments

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Quand un paramètre a déjà une valeur par défaut dans la signature (`rate: float = 0.015`), tu n'as pas besoin de la redéfinir dans la fonction : elle est déjà disponible sous le nom `rate`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `compute_commission`, utilise `max(min_fee, round(amount * rate))`.
2. Dans `build_transfer_label`, commence par `label = f"{sender} -> {receiver} ({currency})"`, puis teste `if urgent:`.
3. Dans `total_with_fees`, initialise `total = 0` et appelle `compute_commission(amount, rate=rate, min_fee=min_fee)` dans la boucle.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
somme = 0
for montant in liste_montants:
    somme += montant + compute_commission(montant, rate=..., min_fee=...)
return somme
```

</details>

<details>
<summary>total_with_fees ignore rate ou min_fee ?</summary>

Si tu appelles `compute_commission(amount)` sans transmettre `rate=rate` et `min_fee=min_fee`, la fonction utilise les valeurs par défaut (`0.015` et `100`) au lieu de celles passées à `total_with_fees`.

</details>
