# Indices — Menu de caisse avec match / case

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Avec `match valeur:`, tu peux regrouper deux valeurs qui donnent le même résultat sur une seule ligne avec `|`, par exemple `case "orange_money" | "om":`. Le cas par défaut s'écrit `case _:`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `get_payment_fee`, fais `match method.strip().lower():`.
2. Traite les 4 moyens de paiement avec `case ...:`, et termine par `case _:` qui lève `ValueError(...)`.
3. Dans `describe_beignet_pack`, fais `match pack_code.strip().upper():` puis les 3 formats `"S"`, `"M"`, `"L"` et `case _:`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
match ...:
    case "especes" | ...:
        return ...
    case "wave":
        return ...
    ...
    case _:
        raise ValueError(...)
```

</details>

<details>
<summary>Une saisie en majuscules comme <code>"OM"</code> ou <code>"m"</code> échoue ?</summary>

Pense à normaliser la chaîne avant le `match` : `.strip().lower()` pour `method`, et `.strip().upper()` pour `pack_code`.

</details>
