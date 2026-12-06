# Indices — Découper et recomposer une ligne CSV

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`raw_line.split(";")` te donne une liste de morceaux. Tu peux accéder à chaque morceau par son indice : `parts[0]`, `parts[1]`, `parts[2]`. Pour recoller des chaînes, on appelle `.join()` sur le séparateur voulu : `",".join([...])`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Découpe avec `parts = raw_line.strip().split(";")`.
2. Vérifie que `len(parts) == 3`, sinon lève `ValueError`.
3. Nettoie `parts[0].strip()`, `parts[1].strip()` et `parts[2].strip()`.
4. Dans `format_sale_summary`, convertis prix et quantité avec `int(...)` dans un bloc `try/except ValueError`, vérifie qu'ils sont `>= 0`, puis passe tous les éléments en `str(...)` avant d'utiliser `" | ".join(...)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
champs = raw_line.strip().split(";")
if len(champs) != 3:
    raise ValueError("...")
nom = champs[0].strip()
# Fais pareil pour price et quantity, puis :
return ",".join([nom, ...])
```

</details>

<details>
<summary>Tu obtiens <code>TypeError: sequence item 1: expected str instance, int found</code> ?</summary>

`.join()` n'accepte que des chaînes de caractères (`str`). Dans `format_sale_summary`, pense à convertir `price`, `quantity` et `total` avec `str(...)` avant de les passer à `" | ".join([...])`.

</details>
