# Indices — Saisie utilisateur sécurisée

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`input(prompt)` affiche `prompt` et renvoie ce que l'utilisateur a tapé sous forme de `str`. Ensuite, tu appliques exactement les mêmes méthodes de nettoyage (`.strip()`, `.lower()`) que sur n'importe quelle autre chaîne.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `parse_order_input`, retire les espaces avec `.strip()`, découpe sur `":"` et vérifie `len(parts) == 2`.
2. Nettoie le premier morceau (`.strip().lower()`) et vérifie qu'il n'est pas vide.
3. Convertis le second morceau en entier dans un bloc `try/except ValueError` et vérifie qu'il est `> 0`.
4. Dans `ask_product_name`, appelle `input(prompt)`, nettoie avec `.strip().lower()`, et lève `ValueError` si la chaîne résultante est vide.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
morceaux = raw_input.strip().split(":")
if len(morceaux) != 2:
    raise ValueError("...")
nom = morceaux[0].strip().lower()
# Vérifier nom non vide, puis int(morceaux[1].strip()) > 0
```

</details>

<details>
<summary>Le test de <code>ask_product_name</code> échoue sur le prompt ?</summary>

Assure-toi d'appeler `input(prompt)` en lui passant bien le paramètre `prompt`, et non `input()` sans argument ou avec une chaîne fixe.

</details>
