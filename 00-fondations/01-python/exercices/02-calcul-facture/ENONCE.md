---
id: "0.1-ex02"
titre: "La facture du cahier d'Ibrahima"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# La facture du cahier d'Ibrahima

**Objectif évalué** : O1 — manipuler des variables et effectuer des calculs simples.

## Contexte

Au marché de Sandaga, Ibrahima aide sa tante Fatou à tenir le cahier des comptes. Quand un client achète plusieurs beignets, Fatou fait parfois une petite remise fixe en FCFA. Ibrahima veut automatiser le calcul du montant net à payer.

## Ce que tu dois faire

Dans `starter/exercice.py`, remplace `total = None` par tes calculs. `None` marque une valeur encore absente.
Garde les quatre espaces et la ligne `return total` qui transmet ton résultat au test.
Le signe `*` multiplie deux nombres et `-` soustrait la remise.

```python
def compute_invoice_total(unit_price: int, quantity: int, discount: int) -> int:
```

- `unit_price` est le prix unitaire en FCFA (entier positif ou nul).
- `quantity` est le nombre d'articles achetés (entier positif ou nul).
- `discount` est la remise fixe en FCFA (entier compris entre `0` et `unit_price * quantity`).
- La fonction calcule le sous-total (`unit_price` multiplié par `quantity`), soustrait `discount`, et **renvoie** le total net en FCFA.

Utilise des variables intermédiaires avec des noms clairs en anglais, et ajoute un commentaire en français si tu veux expliquer ton calcul.

## Exemples

```python
>>> compute_invoice_total(100, 5, 50)
450
>>> compute_invoice_total(200, 4, 0)
800
>>> compute_invoice_total(100, 0, 0)
0
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/02-calcul-facture
```

Tous les tests doivent passer. Si un test échoue, lis son message : il t'indique le résultat attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
