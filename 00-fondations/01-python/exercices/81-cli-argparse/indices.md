# Indices — Outil en ligne de commande avec argparse

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Déclarer les options avec argparse</summary>

Utilise `parser.add_argument("input_file", ...)` sans tirets pour l'argument positionnel obligatoire, et `parser.add_argument("--min-amount", type=int, default=0, ...)` pour l'option entière.

</details>

<details>
<summary>Indice 2 — Restreindre les valeurs de --currency et activer --verbose</summary>

Passe `choices=["FCFA", "XOF", "XAF"]` à `add_argument("--currency", ...)` pour qu'`argparse` refuse toute autre devise. Pour le drapeau `--verbose`, passe `action="store_true"`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec --min-amount</summary>

Dans le `Namespace` renvoyé par `parse_args(argv)`, le tiret de `--min-amount` est automatiquement converti en tiret bas : lis `namespace.min_amount` (et non `namespace.min-amount`).

</details>
