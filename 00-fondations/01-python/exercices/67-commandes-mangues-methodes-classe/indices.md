# Indices — Commandes de mangues avec @classmethod et @staticmethod

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `from_csv_line` et `from_dict`, appelle toujours `cls(...)` et jamais `MangoOrder(...)`. Sinon, `ExpressMangoOrder.from_csv_line(...)` créerait un `MangoOrder` au lieu d'un `ExpressMangoOrder`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

En Python, `bool` hérite de `int`, donc `isinstance(True, int)` vaut `True`. Pour refuser les booléens dans `is_valid_quantity`, écris `type(quantity) is int and quantity > 0`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec format_fcfa</summary>

L'expression `f"{amount:,}"` sépare les milliers par des virgules (`"13,500"`). Ajoute `.replace(",", " ")` puis `" FCFA"` pour obtenir `"13 500 FCFA"`.

</details>
