---
id: "0.1-ex73"
titre: "Station solaire et composition d'objets"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Station solaire et composition d'objets

**Objectif évalué** : O6 (concevoir plusieurs classes aux responsabilités claires et les assembler par composition).

## Contexte

À Ouagadougou, un centre de santé rural (CSPS) s'appuie sur une micro-station solaire autonome pour alimenter son réfrigérateur à vaccins. Une station *possède* une batterie et une liste de panneaux solaires : tu vas modéliser ces responsabilités séparées (`SolarPanel`, `Battery`, `SolarStation`) en utilisant la **composition** plutôt que l'héritage.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois classes :

### 1. `SolarPanel`

- `__init__(self, label, watt_peak)` : lève `ValueError` si `watt_peak <= 0`, puis stocke `self.label` et `self.watt_peak`.
- `produce_wh(self, sun_hours, efficiency=0.8)` :
  - Lève `ValueError` si `sun_hours < 0` ou si `efficiency <= 0.0` ou `efficiency > 1.0`.
  - Renvoie `round(self.watt_peak * sun_hours * efficiency, 2)`.

### 2. `Battery`

- `__init__(self, capacity_wh, charge_wh=0.0)` :
  - Lève `ValueError` si `capacity_wh <= 0` ou si `charge_wh < 0.0` ou `charge_wh > capacity_wh`.
  - Stocke `self.capacity_wh` et `self.charge_wh`.
- `charge(self, energy_wh)` :
  - Lève `ValueError` si `energy_wh < 0`.
  - Ajoute l'énergie sans dépasser `self.capacity_wh` (arrondi à 2 décimales) et renvoie l'énergie réellement stockée.
- `consume(self, energy_wh)` :
  - Lève `ValueError` si `energy_wh < 0` ou si `energy_wh > self.charge_wh`.
  - Déduit `energy_wh` de `self.charge_wh` (arrondi à 2 décimales) et renvoie `self.charge_wh`.
- Propriété `level_percent` : renvoie `round((self.charge_wh / self.capacity_wh) * 100, 1)`.

### 3. `SolarStation`

- `__init__(self, name, battery)` : vérifie `isinstance(battery, Battery)` (sinon lève `TypeError`), puis initialise `self.name`, `self.battery` et `self.panels = []`.
- `add_panel(self, panel)` : vérifie `isinstance(panel, SolarPanel)` (sinon lève `TypeError`), puis ajoute `panel` à `self.panels`.
- `total_watt_peak(self)` : renvoie la somme des `watt_peak` de `self.panels`.
- `run_day(self, sun_hours, consumption_wh, efficiency=0.8)` :
  - Calcule `produced_wh` (somme des `produce_wh` des panneaux, arrondie à 2 décimales).
  - Charge `self.battery` avec `produced_wh` et récupère `stored_wh`.
  - Appelle `self.battery.consume(consumption_wh)`.
  - Renvoie `{"produced_wh": produced_wh, "stored_wh": stored_wh, "battery_level_percent": self.battery.level_percent}`.

## Exemples

```python
>>> bat = Battery(2000.0)
>>> station = SolarStation("CSPS Gounghin", bat)
>>> station.add_panel(SolarPanel("P1", 300))
>>> station.run_day(sun_hours=5.0, consumption_wh=400.0)
{'produced_wh': 1200.0, 'stored_wh': 1200.0, 'battery_level_percent': 40.0}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/73-station-solaire-composition
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
