# Indices — Découper une boutique en paquet Python

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Imports relatifs entre modules du même paquet</summary>

Dans `pricing.py` et `reports.py`, utilise un import relatif avec un point : `from .models import Product` pour accéder à la classe définie dans le même dossier `sandaga_shop/`.

</details>

<details>
<summary>Indice 2 — Formater les milliers avec un espace</summary>

En Python, `f"{amount:,}"` formate un entier avec des virgules comme séparateurs de milliers (par exemple `"12,500"`). Il suffit ensuite de remplacer la virgule par une espace avant d'ajouter `" FCFA"`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur la réutilisation dans daily_summary</summary>

Ne recopie pas le calcul de prix dans `reports.py` : appelle directement `calculate_line_total(product, quantity)`. Tu profites ainsi automatiquement des vérifications sur le type de `product` et sur la quantité positive.

</details>
