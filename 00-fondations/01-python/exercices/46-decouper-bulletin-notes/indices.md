# Indices — Découper un bulletin de notes en fonctions

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Chaque petite fonction a un seul rôle. Dans `build_report_card`, ne refais pas les calculs : appelle `compute_average`, `determine_mention` et `is_admitted`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `compute_average` : `round(sum(grades) / len(grades), 2)`.
2. `determine_mention` : teste les seuils du plus grand (`>= 16`) au plus petit (`>= 10`), et termine par `return "Insuffisant"`.
3. `is_admitted` : `return average >= passing_grade`.
4. `build_report_card` : stocke `average = compute_average(grades)`, puis passe `average` à `determine_mention` et `is_admitted`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
moy = compute_average(grades)
ment = determine_mention(moy)
adm = is_admitted(moy, passing_grade=passing_grade)
# Retourner le dictionnaire avec les 4 clés demandées
```

</details>

<details>
<summary>La mention est décalée ou la moyenne a trop de décimales ?</summary>

- Dans `determine_mention`, commence toujours par le seuil le plus élevé (`>= 16`). Si tu testes `>= 10` en premier, une moyenne de `17` renverrait `"Passable"`.
- Dans `compute_average`, pense au second argument de `round(..., 2)` pour arrondir à 2 décimales.

</details>
