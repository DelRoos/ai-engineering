---
id: "0.1-ex35"
titre: "Filtrer et transformer avec des compréhensions"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Filtrer et transformer avec des compréhensions

**Objectif évalué** : O3 — transformer et filtrer une liste avec une compréhension de liste, et savoir quand garder une boucle pour valider les données.

## Contexte

Le matin au marché de Sandaga à Dakar, Fatou saisit rapidement les noms de ses produits avec des espaces ou des majuscules irrégulières, puis prépare les tarifs promotionnels de la journée. Ibrahima veut nettoyer ces noms, calculer les prix remisés en FCFA et extraire les produits adaptés à un budget donné.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `clean_product_names`

```python
def clean_product_names(raw_names: list[str]) -> list[str]:
```

- Nettoie chaque chaîne avec `.strip()` puis normalise la casse avec `.capitalize()`.
- Ignore les chaînes vides (ou ne contenant que des espaces).
- Renvoie la liste des noms nettoyés.

### 2. `discounted_prices`

```python
def discounted_prices(prices: list[int], discount_percent: int) -> list[int]:
```

- Si `discount_percent < 0` ou `discount_percent > 100`, lève une `ValueError`.
- Si un prix dans `prices` est strictement négatif, lève une `ValueError`.
- Renvoie une nouvelle liste contenant chaque prix réduit avec une division entière : `price * (100 - discount_percent) // 100`.

### 3. `affordable_products`

```python
def affordable_products(items: list[tuple[str, int]], max_price: int) -> list[str]:
```

- Si `max_price < 0`, lève une `ValueError`.
- `items` contient des tuples `(nom, prix)`.
- Renvoie la liste des noms dont le prix est inférieur ou égal à `max_price`, dans l'ordre d'origine.

## Exemples

```python
>>> clean_product_names(["  bissap ", "", "ATAYA"])
['Bissap', 'Ataya']
>>> discounted_prices([1000, 500], 10)
[900, 450]
>>> affordable_products([("Beignet", 100), ("Mangue", 400)], 200)
['Beignet']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/35-filtrer-transformer-comprehensions
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
