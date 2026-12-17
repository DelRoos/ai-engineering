---
id: "0.1-ex78"
titre: "Expéditions de bissap : dates, heures et fuseaux"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Expéditions de bissap : dates, heures et fuseaux

**Objectif évalué** : O6 (manipuler `date`, `datetime`, `timedelta` et `ZoneInfo`).

## Contexte

À Dakar, Aminata gère les expéditions de bissap et de mangues vers Abidjan et Paris. Elle doit calculer les dates de livraison prévues, lire les bordereaux au format local et convertir les heures d'arrivée entre fuseaux horaires sans se tromper d'heure d'été.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `estimate_delivery_date(shipped_iso: str, transit_days: int) -> str` :
   - Lève `ValueError` si `transit_days < 0`.
   - Lit `shipped_iso` (format `AAAA-MM-JJ`) avec `date.fromisoformat(...)`, ajoute `timedelta(days=transit_days)`, et renvoie la date formatée en `"JJ/MM/AAAA"`.
2. `parse_local_bordereau(raw_text: str, tz_name: str = "Africa/Dakar") -> datetime` :
   - Analyse `raw_text` au format `"%d/%m/%Y %H:%M"` avec `datetime.strptime(...)`.
   - Attache le fuseau `ZoneInfo(tz_name)` avec `.replace(tzinfo=...)` sans modifier l'heure locale.
3. `convert_shipping_time(iso_timestamp: str, target_tz: str) -> str` :
   - Lit `iso_timestamp` avec `datetime.fromisoformat(...)`.
   - Lève `ValueError` si l'objet obtenu est naïf (`utcoffset() is None`).
   - Convertit vers `ZoneInfo(target_tz)` avec `.astimezone(...)` et renvoie la chaîne `.isoformat()`.
4. `transit_hours(departure_iso: str, arrival_iso: str) -> float` :
   - Lit les deux horodatages ISO et lève `ValueError` si l'un d'eux est naïf.
   - Calcule la durée en heures avec `total_seconds() / 3600`. Lève `ValueError` si la durée est négative.
   - Renvoie la durée arrondie à 2 décimales (`round(..., 2)`).

## Exemples

```python
>>> estimate_delivery_date("2026-02-26", 5)
'03/03/2026'
>>> convert_shipping_time("2026-07-15T14:00:00+00:00", "Europe/Paris")
'2026-07-15T16:00:00+02:00'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/78-dates-heures-livraisons
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
