# Indices — Écarts de caisse et arrondis

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Python possède `abs()` pour obtenir la valeur absolue (toujours positive ou nulle), `round(nombre, nb_decimales)` pour arrondir, et `math.isclose(a, b)` dans le module `math` pour comparer deux flottants sans erreur d'arrondi binaire.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `cash_gap`, calcule la différence `actual_amount - expected_amount`, prends sa valeur absolue avec `abs()`, puis arrondis à 2 décimales avec `round(..., 2)`.
2. Importe le module `math` tout en haut du fichier (`import math`).
3. Dans `is_cash_balanced`, renvoie directement le résultat de `math.isclose(expected_amount, actual_amount, rel_tol=1e-9, abs_tol=1e-9)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
import math

difference = abs(actual_amount - ...)
return round(difference, ...)
```

Et pour `is_cash_balanced` : `return math.isclose(expected_amount, actual_amount, rel_tol=1e-9, abs_tol=1e-9)`.

</details>

<details>
<summary>L'écart est négatif quand il manque de l'argent ?</summary>

Si `actual_amount < expected_amount`, la soustraction `actual_amount - expected_amount` est négative. Entoure cette différence avec `abs(...)` pour obtenir une valeur positive.

</details>
