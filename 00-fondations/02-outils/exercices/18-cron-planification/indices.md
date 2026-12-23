# Indices — Planifier des tâches avec cron

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_cron_schedule`, découpe `expr.strip().split()` pour obtenir exactement 5 champs, puis traite chaque champ selon sa plage `(min_val, max_val)` en séparant d'abord sur `,`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour un sous-élément contenant `/` (comme `*/15` ou `8-18/2`), sépare en `base, step` : `step` doit être un entier `>= 1`, et `base` vaut soit `*` (toute la plage), soit `A-B`. Utilise ensuite `range(start, end + 1, step)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `audit_crontab_line`, découpe avec `stripped.split(None, 5)` : les 5 premiers morceaux forment l'horaire, le 6e est la commande complète. Vérifie la position de `>>` (ou `>`) et celle de `2>&1` avec `.find()` : `2>&1` doit exister **et** apparaître après la redirection.

</details>

<details>
<summary>Attention au retour à la ligne final !</summary>

`cron` exige que la dernière ligne d'une crontab se termine par un retour à la ligne (`\n`). N'oublie pas `\n` à la fin de la chaîne renvoyée par `build_crontab_entry`.

</details>
