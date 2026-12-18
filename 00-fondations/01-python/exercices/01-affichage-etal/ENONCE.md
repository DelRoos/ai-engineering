---
id: "0.1-ex01"
titre: "L'affiche de l'étal de Fatou"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# L'affiche de l'étal de Fatou

**Objectif évalué** : O1 — écrire un script qui manipule des nombres et du texte.

## Contexte

À Dakar, Fatou veut afficher le produit, son prix et son stock. Les données changent à chaque essai.

## Ce que tu dois faire

Ouvre `starter/exercice.py`. Le cadre qui commence par `def` permet aux tests de changer les données.
Garde cette ligne. Remplace uniquement la ligne `print("Affiche à compléter")` par deux appels à `print()`.
Commence chaque ligne par quatre espaces. Le test te donne trois variables.

- `product` contient le nom du produit.
- `price_fcfa` contient le prix en FCFA.
- `quantity` contient le nombre de pièces disponibles.

Affiche le nom sur la première ligne, le prix et le stock sur la seconde.
Lance la commande de vérification pour voir le résultat. Le fichier seul attend que le test l’appelle.

## Exemple

Avec du bissap à 200 FCFA et 12 unités disponibles, le test attend ces deux lignes.

```text
Produit : Bissap
Prix : 200 FCFA | Stock : 12
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/01-affichage-etal
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te montre le texte attendu et celui que tu as renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
