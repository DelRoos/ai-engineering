# Indices — Style PEP 8 et formatage façon ruff

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Numéroter les lignes à partir de 1</summary>

Utilise `enumerate(source.splitlines(), start=1)` pour obtenir directement les numéros de ligne en commençant à `1` et sans compter les caractères `\n`.

</details>

<details>
<summary>Indice 2 — Remplacer les tabulations en début de ligne</summary>

Après `line = raw_line.rstrip(" \t")`, compte les tabulations initiales avec `leading_tabs = len(line) - len(line.lstrip("\t"))`, puis construis `("    " * leading_tabs) + line[leading_tabs:]`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les noms PEP 8</summary>

Un nom comme `Client_Boutique` contient un `_` tout en commençant par une majuscule : ce n'est ni du `snake_case` ni du `PascalCase` pur, il doit donc aller dans `"invalid"`.

</details>
