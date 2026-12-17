# Indices — SMS Mobile Money et facturation exacte

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Raw string et fullmatch contre search</summary>

Écris toujours tes motifs avec `r"..."`. Utilise `re.fullmatch(r"CMD-\d{4}", ref)` pour valider toute la chaîne (même contre `\n` final), et `re.search(...)` pour trouver `REF-(\w+)` n'importe où dans un SMS.

</details>

<details>
<summary>Indice 2 — Construire Decimal depuis des chaînes et attraper InvalidOperation</summary>

Passe directement les chaînes (`Decimal(unit_price)`) sans jamais passer par `float()`. Encadre les conversions dans un bloc `try ... except InvalidOperation as exc:` et lève `ValueError(...) from exc`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur l'arrondi commercial</summary>

Par défaut, `quantize()` utilise `ROUND_HALF_EVEN` (qui arrondit `13.475` à `13.48` ici, mais `1.225` à `1.22`). Précise explicitement `rounding=ROUND_HALF_UP` dans `.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`.

</details>
