---
id: "0.1-ex05"
titre: "Bilan d'une livraison à Adjamé"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-03
---

# Bilan d'une livraison à Adjamé

**Objectif évalué** : O1 — combiner variables, vérification de types (`isinstance`), calculs et mise en forme dans un script.

## Contexte

Kofi tient un petit dépôt de vivres au marché d'Adjamé, à Abidjan. À chaque livraison, il saisit le nom du produit, le prix unitaire, le nombre d'unités et les frais de transport en FCFA. Avant de calculer le bilan net, il veut que son programme vérifie le type de chaque donnée pour éviter les erreurs silencieuses.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète la fonction :

```python
def build_delivery_summary(
    item_name: str,
    unit_price: int,
    quantity: int,
    transport_fee: int,
) -> str:
```

1. **Vérifier les types** avec `isinstance()` :
   - `item_name` doit être un texte (`str`).
   - `unit_price`, `quantity` et `transport_fee` doivent être des entiers (`int`), **et pas des booléens** (`True` ou `False`).
   - Si un seul paramètre n'a pas le bon type, lève une erreur `TypeError` avec un message clair en français.
2. **Calculer** le montant brut (`unit_price * quantity`), puis le montant net en retirant `transport_fee`.
3. **Renvoyer** la ligne de bilan au format exact :
   `<item_name> | <quantity> x <unit_price> FCFA - <transport_fee> FCFA = <net_amount> FCFA`

## Exemples

```python
>>> build_delivery_summary("Sac de riz 25kg", 15000, 2, 1500)
'Sac de riz 25kg | 2 x 15000 FCFA - 1500 FCFA = 28500 FCFA'
>>> build_delivery_summary("Caisse de tomates", 8000, 1, 500)
'Caisse de tomates | 1 x 8000 FCFA - 500 FCFA = 7500 FCFA'
>>> build_delivery_summary("Sac de riz 25kg", "15000", 2, 1500)
TypeError: ...
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/05-bilan-premiers-pas
```

Tous les tests doivent passer. Si un test échoue, lis son message pour savoir s'il s'agit d'une vérification de type ou d'un détail de formatage.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
