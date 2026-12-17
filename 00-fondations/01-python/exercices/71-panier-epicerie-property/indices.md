# Indices — Panier d'épicerie et attributs calculés avec property

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Éviter la récursion infinie dans un setter</summary>

Dans `@unit_price.setter`, écris `self._unit_price = value` (avec le tiret bas `_`), jamais `self.unit_price = value`, sinon le setter s'appelle lui-même en boucle jusqu'à `RecursionError`.

</details>

<details>
<summary>Indice 2 — Valider dès __init__</summary>

Dans `__init__`, écris `self.unit_price = unit_price` (sans tiret bas) afin que Python appelle automatiquement ton setter et bloque les valeurs invalides dès la création de l'objet.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les propriétés en lecture seule</summary>

Pour `subtotal` et `is_in_stock`, définis uniquement `@property` sans `@...setter`. Ainsi, toute tentative d'écriture (`item.subtotal = 0`) lèvera automatiquement `AttributeError`.

</details>
