---
id: "0.1-ex11"
titre: "Découper et recomposer une ligne CSV"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Découper et recomposer une ligne CSV

**Objectif évalué** : O1 — découper une chaîne avec `.split()` et la recomposer avec `.join()`.

## Contexte

Fatou envoie ses ventes de la journée dans des lignes de texte séparées par des points-virgules (`;`), parfois avec des espaces en trop autour des valeurs. Ibrahima doit nettoyer ces lignes pour son tableur CSV (séparées par des virgules) et produire un résumé lisible avec le montant total.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `normalize_csv_line`

```python
def normalize_csv_line(raw_line: str) -> str:
```

- Découpe `raw_line` sur `";"` avec `.split(";")`.
- Si le découpage ne donne pas exactement 3 champs, lève une `ValueError`.
- Nettoie chacun des 3 champs (`produit`, `prix`, `quantite`) avec `.strip()`. Si l'un d'eux est vide, lève une `ValueError`.
- Recombine les 3 champs avec `",".join([...])`.

### 2. `format_sale_summary`

```python
def format_sale_summary(raw_line: str) -> str:
```

- Découpe `raw_line` sur `";"` (lève `ValueError` si ce n'est pas 3 champs ou si le nom du produit est vide).
- Convertit le prix et la quantité en entiers (`int`). Lève `ValueError` si la conversion échoue ou si l'un des deux est strictement négatif (`< 0`).
- Calcule `total = price * quantity`.
- Assemble les 4 valeurs (`produit`, `prix`, `quantite`, `total`) séparées par `" | "` grâce à `" | ".join([...])`.

## Exemples

```python
>>> normalize_csv_line("  beignet ; 100 ; 12 ")
'beignet,100,12'
>>> format_sale_summary("beignet;100;12")
'beignet | 100 | 12 | 1200'
>>> normalize_csv_line("beignet;100")
ValueError: Attendu 3 champs séparés par ';', obtenu 2 dans 'beignet;100'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/11-decouper-csv
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
