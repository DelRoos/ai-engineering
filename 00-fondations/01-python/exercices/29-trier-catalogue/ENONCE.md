---
id: "0.1-ex29"
titre: "Trier le catalogue et les ventes"
module: "0.1"
objectifs: [O3]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Trier le catalogue et les ventes

**Objectif évalué** : O3 — trier une liste avec `sorted()`, `reverse=True` et une clé `key` sans modifier la liste d'origine.

## Contexte

Fatou veut analyser ses meilleures ventes de la semaine au marché de Sandaga et afficher les noms de ses produits du plus court au plus long sur une petite ardoise, tout en gardant intact l'ordre de son cahier de caisse.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `sort_amounts_desc`

```python
def sort_amounts_desc(amounts: list[int]) -> list[int]:
```

- Renvoie une **nouvelle** liste contenant les montants triés du plus grand au plus petit, sans modifier `amounts`.

### 2. `sort_by_name_length`

```python
def sort_by_name_length(names: list[str]) -> list[str]:
```

- Renvoie une **nouvelle** liste contenant les noms triés par longueur croissante (`len`), sans modifier `names`.

### 3. `top_n_sales`

```python
def top_n_sales(amounts: list[int], n: int) -> list[int]:
```

- Si `n < 0`, lève une `ValueError`.
- Renvoie les `n` plus gros montants dans l'ordre décroissant (sans modifier `amounts`).

## Exemples

```python
>>> sort_amounts_desc([500, 2000, 1000])
[2000, 1000, 500]
>>> sort_by_name_length(["Beignet", "Eau", "Bissap"])
['Eau', 'Bissap', 'Beignet']
>>> top_n_sales([500, 2000, 1000, 1500], 2)
[2000, 1500]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/29-trier-catalogue
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
