# Indices — Valider la saisie en caisse

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Une boucle `while True:` tourne jusqu'à ce qu'un `return` (ou un `break`) l'interrompe. Utilise `.isdigit()` avant `int(...)` pour rejeter les textes vides, les lettres et les signes `-` sans provoquer d'erreur.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `ask_positive_quantity`, commence par `if max_quantity < 1: raise ValueError(...)`.
2. Dans `while True:`, lis `raw = input(f"Quantité (1 à {max_quantity}) : ").strip()`.
3. Si `raw.isdigit()`, convertis `quantity = int(raw)` et renvoie `quantity` si `1 <= quantity <= max_quantity`.
4. Si la saisie n'est pas renvoyée, exécute `print(...)` pour prévenir l'utilisateur avant le tour suivant.
5. Dans `ask_yes_no`, lis `answer = input(prompt).strip().lower()` et renvoie `answer` si `answer in ("o", "n")`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
while True:
    texte = input(f"Quantité (1 à {max_quantity}) : ").strip()
    if texte.isdigit():
        nb = int(texte)
        if 1 <= nb <= max_quantity:
            return nb
    print("Saisie invalide...")
```

</details>

<details>
<summary>Tu obtiens une <code>ValueError</code> quand l'utilisateur tape des lettres ou <code>-3</code> ?</summary>

N'appelle `int(raw)` qu'à l'intérieur d'un `if raw.isdigit():`. La méthode `.isdigit()` renvoie `False` sur `""`, `"abc"` et `"-3"`.

</details>
