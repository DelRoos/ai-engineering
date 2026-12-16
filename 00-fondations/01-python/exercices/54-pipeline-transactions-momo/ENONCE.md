---
id: "0.1-ex54"
titre: "Pipeline de générateurs Mobile Money"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Pipeline de générateurs Mobile Money

**Objectif évalué** : O4 (enchaîner des générateurs en pipeline pour traiter un flux de données sans tout charger en mémoire).

## Contexte

À Abidjan, Aya reçoit chaque soir un journal de transactions Mobile Money sous forme de lignes de texte : `"ID;VILLE;MONTANT;STATUT"`. Pour traiter des milliers de lignes sur son PC portable de 8 Go de RAM sans créer de listes intermédiaires, elle construit un pipeline de générateurs.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_transactions(lines)`

- Écris une **fonction génératrice** (`yield`) qui parcourt `lines`.
- Ignore les lignes vides (après `.strip()`).
- Découpe chaque ligne avec `.split(";")`, nettoie chaque morceau avec `.strip()` et produit un dictionnaire :
  `{"id": ..., "city": ..., "amount": int(...), "status": ...}`.

### 2. `filter_completed(transactions, min_amount=0)`

- Écris une **fonction génératrice** (`yield`) qui parcourt `transactions`.
- Produit uniquement les transactions dont `status == "OK"` et `amount >= min_amount`.

### 3. `total_by_city(lines, target_city, min_amount=0)`

- Enchaîne `parse_transactions(lines)`, puis `filter_completed(..., min_amount=min_amount)`.
- Utilise `sum(...)` avec une expression génératrice pour additionner `tx["amount"]` pour les transactions où `tx["city"] == target_city`.

## Exemples

```python
>>> lignes = ["T1;Abidjan;2500;OK", "T2;Abidjan;1000;ECHEC", "T3;Bouaké;4000;OK"]
>>> total_by_city(lignes, "Abidjan")
2500
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/54-pipeline-transactions-momo
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
