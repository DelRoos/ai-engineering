---
id: "0.1-ex69"
titre: "Billets de car et manifestes avec dataclasses"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Billets de car et manifestes avec `dataclasses`

**Objectif évalué** : O6 (modéliser des données avec `@dataclass`, `field(default_factory=...)`, `frozen=True` et `asdict()`).

## Contexte

Entre Cotonou et Lomé, une compagnie de transport interurbain émet des billets de car qui ne doivent plus être modifiés après impression, et regroupe chaque départ dans un manifeste exportable en dictionnaire. Tu vas utiliser le module `dataclasses` de la bibliothèque standard.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les méthodes des deux dataclasses `BusTicket` et `TripManifest` :

### 1. Dataclass figée `BusTicket` (`@dataclass(frozen=True)`)

Les champs sont déjà déclarés (`reference: str`, `route: str`, `price: int`, `express: bool = False`).
- Complète `label(self)` :
  - Si `self.express` est `True`, renvoie `"[Express] <reference> - <route> (<price> FCFA)"`.
  - Sinon, renvoie `"<reference> - <route> (<price> FCFA)"`.

### 2. Dataclass `TripManifest` (`@dataclass`)

Les champs sont déjà déclarés (`driver: str`, `route: str`, `tickets: list[BusTicket] = field(default_factory=list)`).
- `add_ticket(self, ticket)` : si `not isinstance(ticket, BusTicket)`, lève `TypeError` ; sinon ajoute `ticket` à `self.tickets`.
- `total_revenue(self)` : renvoie la somme des `price` des billets dans `self.tickets`.
- `to_dict(self)` : renvoie le dictionnaire produit par `asdict(self)`.

## Exemples

```python
>>> ticket = BusTicket("COT-014", "Cotonou-Lomé", 4500)
>>> ticket.label()
'COT-014 - Cotonou-Lomé (4500 FCFA)'
>>> manifest = TripManifest("Sénamé", "Cotonou-Lomé")
>>> manifest.add_ticket(ticket)
>>> manifest.total_revenue()
4500
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/69-billets-car-dataclasses
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
