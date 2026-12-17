# Indices — Station solaire et composition d'objets

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Plafonner la charge de la batterie</summary>

Dans `Battery.charge(self, energy_wh)`, l'espace disponible vaut `self.capacity_wh - self.charge_wh`. L'énergie réellement stockée est donc `min(energy_wh, self.capacity_wh - self.charge_wh)`.

</details>

<details>
<summary>Indice 2 — Déléguer dans SolarStation.run_day</summary>

`SolarStation` ne refait pas les calculs des panneaux ni de la batterie : elle appelle `panel.produce_wh(sun_hours, efficiency)` pour chaque panneau, puis `self.battery.charge(produced_wh)` et `self.battery.consume(consumption_wh)`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur la relation entre classes</summary>

`SolarStation` ne doit pas hériter de `Battery` ni de `SolarPanel`. Elle reçoit une `Battery` dans `__init__` et stocke des `SolarPanel` dans `self.panels` : c'est la composition (« a un » plutôt que « est un »).

</details>
