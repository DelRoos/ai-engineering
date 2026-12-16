# Indices — Documenter et écrire un convertisseur FCFA

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Une docstring se place juste sous la ligne `def ...:` entre triples guillemets `"""..."""`. Pense à inclure les mots-clés exacts `Args:`, `Returns:` et `Raises:`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `convert_xof_to_eur` : `return round(amount_xof / rate, 2)`.
2. `allocate_budget` : utilise une compréhension de dictionnaire `{k: round(total_xof * r) for k, r in ratios.items()}`.
3. `format_fcfa` : `f"{amount:,}"` formate un entier avec des virgules (`15,000`), que tu peux remplacer par des espaces avec `.replace(",", " ")`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
texte_nombre = f"{amount:,}".replace(",", " ")
return f"{texte_nombre} {cleaned_currency}"
```

</details>

<details>
<summary>Les tests signalent une docstring incomplète ?</summary>

Vérifie que chaque fonction possède bien une docstring d'au moins 20 caractères et qu'elle contient exactement les trois titres `Args:`, `Returns:` et `Raises:` (avec le deux-points `:`).

</details>
