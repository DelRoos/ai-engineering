# Indices — Conversion de saisies et ticket

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`int()` et `float()` acceptent déjà les espaces autour d'un nombre, mais `.strip()` rend l'intention encore plus claire. Si le texte n'est pas un nombre, Python lève automatiquement `ValueError` : tu peux l'attraper avec `try ... except ValueError` pour renvoyer un message en français, et vérifier ensuite que le nombre est bien `>= 0`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `parse_quantity`, convertis `raw_quantity.strip()` avec `int(...)` dans un bloc `try/except ValueError`.
2. Vérifie que `quantity >= 0`, sinon lève `ValueError`.
3. Dans `format_line_total`, fais la même chose avec `float(raw_price.strip())`, appelle `parse_quantity(raw_quantity)`, multiplie, arrondis à 2 décimales avec `round(..., 2)` et convertis en texte avec `str(...)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
try:
    value = int(raw_text.strip())
except ValueError:
    raise ValueError("...")
# Vérifier ensuite que value est >= 0
```

</details>

<details>
<summary>La conversion de <code>"3.5"</code> en <code>int</code> ou les nombres négatifs passent sans erreur ?</summary>

`int("3.5")` lève bien `ValueError`, mais `int("-2")` réussit et renvoie `-2`. Pense à ajouter une condition `if quantity < 0:` pour lever une `ValueError` sur les nombres négatifs.

</details>
