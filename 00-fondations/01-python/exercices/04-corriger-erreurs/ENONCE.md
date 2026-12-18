---
id: "0.1-ex04"
titre: "Réparer le script du cahier de ventes"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Réparer le script du cahier de ventes

**Objectif évalué** : O1 — repérer et corriger une `SyntaxError` et une `NameError` dans un script Python.

## Contexte

Ibrahima veut additionner les ventes du matin et de l’après-midi à Sandaga. Voici son brouillon.

```python
morning_sales = 7000
afternoon_sales = 5500
total = mornin_sales + afternoon_sales
print("Total", total
```

## Ce que tu dois faire

Teste le brouillon dans un fichier à part. Corrige d’abord la parenthèse manquante. Quel nom pose ensuite problème ?
Dans `starter/exercice.py`, remplace `total = None` par ton calcul corrigé. Garde les quatre espaces.
Le cadre fournit les données et prépare le texte final. Laisse la ligne `return` intacte.

## Exemple

Avec 7 000 FCFA le matin et 5 500 l’après-midi, le total vaut 12 500 FCFA.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/04-corriger-erreurs
```

Tous les tests doivent passer. Si Python signale encore une erreur, lis la dernière ligne du message pour savoir s'il s'agit d'une `SyntaxError` ou d'une `NameError`.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
