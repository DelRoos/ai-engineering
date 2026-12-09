# Indices — Filtrer et chercher dans une boucle

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `sum_valid_amounts`, teste d'abord `part == ""` et `part.upper() == "STOP"` **avant** d'appeler `int(part)`, sinon `int("")` ou `int("STOP")` provoquera une `ValueError`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Parcours `for raw_part in amounts_csv.split(","):` puis `part = raw_part.strip()`.
2. Si `part == ""`, fais `continue`. Si `part.upper() == "STOP"`, fais `break`.
3. Convertis `amount = int(part)`, ignore si `amount <= 0` avec `continue`, sinon ajoute à `total`.
4. Pour `find_first_invalid_char`, garde le caractère trouvé dans une variable, fais `break`, et place `return "Code valide"` dans le `else:` aligné avec `for`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
mauvais_caractere = ""
for lettre in code:
    if not (lettre.isalnum() or lettre == "-"):
        mauvais_caractere = lettre
        break
else:
    return "Code valide"
return f"Caractère interdit : {mauvais_caractere}"
```

</details>

<details>
<summary>Tu obtiens une <code>ValueError</code> sur <code>int(...)</code> ?</summary>

L'ordre des tests dans la boucle compte : il faut éliminer `part == ""` et `part.upper() == "STOP"` **avant** d'exécuter `int(part)`.

</details>
