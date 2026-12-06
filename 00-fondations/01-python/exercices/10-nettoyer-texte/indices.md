# Indices — Nettoyer du texte et créer un code

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, les méthodes de chaînes comme `.strip()`, `.replace()` et `.lower()` renvoient une nouvelle chaîne. Tu peux donc les enchaîner les unes après les autres avec un point.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `clean_product_name`, applique `.strip()`, puis `.replace("_", " ")`, puis `.lower()`.
2. Dans `make_code`, commence par nettoyer `label` avec `.strip()` et `.upper()`.
3. Vérifie que `len(cleaned) > 0` avant de lire les caractères.
4. Utilise l'indice `0` pour le premier caractère et `-1` pour le dernier.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
text = label.strip().upper()
if not text:
    raise ValueError("...")
first = text[...]
last = text[...]
return f"{first}{last}-{len(...)}"
```

</details>

<details>
<summary>Tu obtiens <code>IndexError: string index out of range</code> ?</summary>

Tu essaies de lire `cleaned[0]` ou `cleaned[-1]` alors que la chaîne est vide après `.strip()`. Vérifie d'abord `if len(cleaned) == 0:` et lève une `ValueError` avant d'accéder aux indices.

</details>
