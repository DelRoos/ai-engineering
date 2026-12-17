# Indices — Étals de marché avec __init__ et méthodes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `__init__`, vérifie toutes les conditions d'erreur (`ValueError`) avant d'affecter les attributs sur `self`.
Pour `tags`, n'écris jamais `tags=[]` dans la signature : utilise `tags=None` puis teste `if tags is None:`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `sell(self, quantity)`, pense à calculer le montant `quantity * self.unit_price` et à l'ajouter à `self.revenue` en plus de diminuer `self.stock`.
Vérifie `quantity <= 0` et `quantity > self.stock` avant de toucher aux attributs.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec isinstance</summary>

Si la liste passée à `count_valid_stands` contient la classe `MarketStand` elle-même (sans parenthèses) ou un dictionnaire, `isinstance(item, MarketStand)` renvoie `False`. Seules les vraies instances créées avec `MarketStand(...)` renvoient `True`.

</details>
