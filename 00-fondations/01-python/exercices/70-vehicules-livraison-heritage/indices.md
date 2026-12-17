# Indices — Véhicules de livraison et héritage

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Appeler le constructeur parent</summary>

Dans `Motorbike.__init__` et `RefrigeratedVan.__init__`, utilise `super().__init__(plate, max_load_kg)` pour initialiser `plate`, `max_load_kg` et `deliveries` sans recopier le code de `DeliveryVehicle`.

</details>

<details>
<summary>Indice 2 — Réutiliser la méthode du parent</summary>

Dans `RefrigeratedVan.delivery_fee`, appelle `super().delivery_fee(distance_km)` : cela gère déjà la vérification `distance_km < 0` et le calcul de base, il ne reste qu'à ajouter `1000`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec super()</summary>

N'écris pas `self` à l'intérieur de `super().__init__(...)` ou `super().delivery_fee(...)` : `super()` transmet déjà `self` automatiquement.

</details>
