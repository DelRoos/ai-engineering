---
id: "0.1-ex42"
titre: "Calculer des tarifs de livraison"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Calculer des tarifs de livraison

**Objectif évalué** : O4 (définir des fonctions avec `def`, recevoir des paramètres et renvoyer un résultat avec `return`).

## Contexte

À Dakar, Aïssatou gère un service de livraison à moto entre les quartiers (Plateau, Médina, Parcelles Assainies, Pikine). Jusqu'ici, elle recopiait les mêmes formules à plusieurs endroits de son script. Elle décide d'écrire des fonctions réutilisables pour calculer les frais de course, vérifier la gratuité et formater les reçus.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `calculate_delivery_fee`

```python
def calculate_delivery_fee(distance_km: float, rate_per_km: int) -> int:
```

- Multiplie `distance_km` par `rate_per_km` et arrondis à l'entier le plus proche avec `round(...)`.
- Le tarif minimum d'une course est de `500` FCFA : si le calcul donne moins de `500`, renvoie `500`.

### 2. `is_free_delivery`

```python
def is_free_delivery(order_amount: int, threshold: int) -> bool:
```

- Renvoie `True` si `order_amount` est supérieur ou égal à `threshold`, et `False` sinon.

### 3. `format_receipt`

```python
def format_receipt(client_name: str, amount: int) -> str:
```

- Renvoie (avec `return`, sans `print`) la chaîne exacte :
  `Client : <client_name> | Total : <amount> FCFA`

## Exemples

```python
>>> calculate_delivery_fee(3.0, 250)
750
>>> calculate_delivery_fee(1.0, 300)
500
>>> is_free_delivery(12000, 10000)
True
>>> format_receipt("Aïssatou", 750)
'Client : Aïssatou | Total : 750 FCFA'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/42-tarif-livraison-def-return
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
