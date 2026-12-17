# Indices — Lire un journal de caisse en UTF-8

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Utilise `with open(file_path, "r", encoding="utf-8") as file:` pour garantir la fermeture du fichier.
2. Parcours `file` ligne par ligne avec `for raw_line in file:`.
3. Nettoie avec `cleaned = raw_line.strip()`, puis vérifie `if not cleaned or cleaned.startswith("#"): continue`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `compute_cash_total` et `count_keyword_entries`, tu peux découper chaque ligne ainsi :
```python
label, amount_text = line.split("|", maxsplit=1)
```
Pense à appeler `.strip()` sur `amount_text` avant `int(...)`, et `.strip().lower()` sur `label` avant de tester `needle in ...`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `count_keyword_entries`, nettoie d'abord `keyword` avec `.strip().lower()` et renvoie `0` s'il est vide. Ensuite, parcours `read_lines_utf8(file_path)` et incrémente un compteur si le mot-clé nettoyé est présent dans le libellé en minuscules.

</details>

<details>
<summary>Une erreur UnicodeDecodeError ou ValueError ?</summary>

- Si tu as `UnicodeDecodeError`, vérifie que tu as bien passé `encoding="utf-8"` à `open(...)`.
- Si tu as `ValueError` sur `split` ou `int`, vérifie que tu filtres bien les lignes vides et les lignes `#` avant de découper.

</details>
