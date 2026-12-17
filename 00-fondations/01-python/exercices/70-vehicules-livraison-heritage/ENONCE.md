---
id: "0.1-ex70"
titre: "Véhicules de livraison et héritage"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Véhicules de livraison et héritage

**Objectif évalué** : O6 (structurer une hiérarchie de classes avec l'héritage, `super()` et la redéfinition de méthodes).

## Contexte

À Abidjan, une coopérative de livraison urbaine exploite plusieurs types de véhicules : des véhicules standards, des motos-cargos pour les livraisons rapides et des camionnettes réfrigérées pour les produits frais et les médicaments. Tu vas modéliser cette flotte avec une classe parente `DeliveryVehicle` et deux sous-classes spécialisées.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois classes suivantes :

### 1. Classe de base `DeliveryVehicle`

- `__init__(self, plate, max_load_kg)` :
  - Lève `ValueError` si `max_load_kg <= 0`.
  - Stocke `self.plate`, `self.max_load_kg` et initialise `self.deliveries` à une liste vide `[]`.
- `can_carry(self, weight_kg)` :
  - Lève `ValueError` si `weight_kg < 0`.
  - Renvoie `True` si `weight_kg <= self.max_load_kg`, sinon `False`.
- `delivery_fee(self, distance_km)` :
  - Lève `ValueError` si `distance_km < 0`.
  - Renvoie `round(500 + 150 * distance_km)` (tarif en FCFA).
- `register_delivery(self, destination)` :
  - Nettoie `destination` avec `.strip()`. Si la chaîne résultante est vide, lève `ValueError`.
  - Sinon, ajoute la chaîne nettoyée à `self.deliveries`.

### 2. Sous-classe `Motorbike(DeliveryVehicle)`

- `__init__(self, plate, max_load_kg, helmet_included=True)` :
  - Appelle `super().__init__(plate, max_load_kg)` et stocke `self.helmet_included`.
- `delivery_fee(self, distance_km)` :
  - Lève `ValueError` si `distance_km < 0`.
  - Redéfinit le tarif à `round(300 + 100 * distance_km)`.

### 3. Sous-classe `RefrigeratedVan(DeliveryVehicle)`

- `__init__(self, plate, max_load_kg, min_temp_c)` :
  - Appelle `super().__init__(plate, max_load_kg)` et stocke `self.min_temp_c`.
- `delivery_fee(self, distance_km)` :
  - Réutilise `super().delivery_fee(distance_km)` et ajoute un supplément de `1000` FCFA pour la chaîne du froid.

## Exemples

```python
>>> moto = Motorbike("AB-321-CI", 100)
>>> moto.can_carry(80)
True
>>> moto.delivery_fee(5)
800
>>> van = RefrigeratedVan("FR-102-CI", 1200, -5.0)
>>> van.delivery_fee(5)
2250
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/70-vehicules-livraison-heritage
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
