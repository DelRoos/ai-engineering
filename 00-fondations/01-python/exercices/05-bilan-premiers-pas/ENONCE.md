---
id: "0.1-ex05"
titre: "Bilan d'une livraison à Adjamé"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Bilan d'une livraison à Adjamé

**Objectif évalué** : O1 — combiner variables, vérification de types (`isinstance`), calculs et mise en forme dans un script.

## Contexte

À Abidjan, Kofi veut connaître le montant net de chaque livraison après déduction des frais.

## Ce que tu dois faire

Dans `starter/exercice.py`, remplace seulement les deux `None`, en gardant les quatre espaces.
Les contrôles du début et le texte final sont déjà fournis.

1. Calcule le montant brut `gross_amount` en multipliant le prix unitaire `unit_price` par le nombre d’unités `quantity`.
2. Retire les frais de transport `transport_fee` du montant brut pour obtenir `net_amount`.
3. Lance les tests. Observe le résultat quand la quantité vaut zéro.

## Exemple

Pour deux sacs à 15 000 FCFA chacun et 1 500 FCFA de transport, le montant net est de 28 500 FCFA.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/05-bilan-premiers-pas
```

Tous les tests doivent passer. Si un test échoue, lis son message pour savoir s'il s'agit d'une vérification de type ou d'un détail de formatage.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
