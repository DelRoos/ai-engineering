---
id: "0.1-ex07"
titre: "Calcul de remise et frais de livraison"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Calcul de remise et frais de livraison

**Objectif évalué** : O1 — maîtriser la priorité des opérateurs et les parenthèses.

## Contexte

Pour les cérémonies à Dakar, Fatou vend des boîtes de beignets avec une remise en pourcentage sur le montant des boîtes. Le livreur en scooter prend ensuite des frais fixes qui ne sont jamais remisés. Ibrahima doit écrire la formule exacte sans se faire piéger par l'ordre des calculs.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille.

Ouvre le fichier `starter/exercice.py` et complète la fonction :

```python
def compute_order_total(
    unit_price: int,
    quantity: int,
    discount_percent: float,
    delivery_fee: int,
) -> float:
```

- `unit_price` est le prix d'une boîte en FCFA.
- `quantity` est le nombre de boîtes commandées.
- `discount_percent` est le pourcentage de remise sur les boîtes (par exemple `10` pour 10 %).
- `delivery_fee` est le montant fixe de la livraison en FCFA.
- La fonction calcule le sous-total (`unit_price * quantity`), lui applique la remise (`1 - discount_percent / 100`), puis ajoute `delivery_fee`, et **renvoie** le total.

## Exemples

```python
>>> compute_order_total(1000, 5, 10, 500)
5000.0
>>> compute_order_total(1200, 2, 0, 1000)
3400.0
>>> compute_order_total(1000, 3, 25, 0)
2250.0
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/07-priorite-remise
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
