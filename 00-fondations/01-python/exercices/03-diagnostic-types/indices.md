# Indices — Vérifier le type d'une donnée

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise `type()` pour obtenir le nom du type dans la première fonction, et `isinstance()` dans la seconde pour tester plusieurs types à la fois.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Pour `get_type_name`, appelle `type` sur le paramètre et lis son attribut `__name__`.
2. Pour `is_valid_price`, vérifie deux conditions reliées par `and` : la valeur est un `int` ou un `float`, **et** elle n'est pas un `bool`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Tu peux passer un tuple de types à `isinstance`, par exemple `isinstance(x, (int, float))`. Combine ce test avec `not isinstance(x, bool)` pour rejeter `True` et `False`.

</details>

<details>
<summary>Le test sur <code>True</code> échoue alors que tu as bien testé <code>(int, float)</code> ?</summary>

En Python, `bool` est un sous-type de `int` (`True` vaut `1` et `False` vaut `0`). Donc `isinstance(True, int)` renvoie `True` ! Il faut toujours exclure `bool` explicitement quand on vérifie qu'une valeur est un nombre.

</details>
