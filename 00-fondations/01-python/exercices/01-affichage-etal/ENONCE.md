---
id: "0.1-ex01"
titre: "L'affiche de l'étal de Fatou"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-03
---

# L'affiche de l'étal de Fatou

**Objectif évalué** : O1 — écrire un script qui manipule des nombres et du texte.

## Contexte

Chaque matin au marché de Sandaga, à Dakar, Fatou prépare une petite affiche pour ses clients. Elle veut un programme Python qui génère un texte propre sur deux lignes avec le nom du produit, son prix en FCFA et le nombre de pièces en stock.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète la fonction :

```python
def format_stall_sign(product: str, price_fcfa: int, quantity: int) -> str:
```

- `product` est le nom du produit (texte).
- `price_fcfa` est le prix unitaire en FCFA (nombre entier positif ou nul).
- `quantity` est la quantité disponible (nombre entier positif ou nul).
- La fonction **renvoie** (avec `return`, pas `print`) une chaîne de deux lignes séparées par un retour à la ligne `\n` :
  - ligne 1 : `Produit : <product>`
  - ligne 2 : `Prix : <price_fcfa> FCFA | Stock : <quantity>`

Respecte exactement les majuscules, les espaces autour des deux-points et autour du caractère `|`.

## Exemples

```python
>>> print(format_stall_sign("Beignets de mil", 100, 25))
Produit : Beignets de mil
Prix : 100 FCFA | Stock : 25
>>> format_stall_sign("Fataya", 200, 12)
'Produit : Fataya\nPrix : 200 FCFA | Stock : 12'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/01-affichage-etal
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te montre le texte attendu et celui que tu as renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
