---
id: "0.1-ex40"
titre: "Fiches de récolte avec namedtuple et comparaison de séquences"
module: "0.1"
objectifs: [O3, O6]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Fiches de récolte avec namedtuple et comparaison de séquences

**Objectifs évalués** : O6 (importer `namedtuple` depuis `collections`) et O3 (structurer des fiches avec `namedtuple` et comparer des séquences élément par élément).

## Contexte

À Yaoundé et Bafoussam, Clarisse enregistre les lots de récolte de la coopérative avec des tuples nommés (`Harvest`) pour garder un code lisible. Elle doit aussi comparer des séries de mesures (listes ou tuples) et départager des équipes sportives locales selon leurs points et leur différence de buts.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py`. Le type `Harvest = namedtuple("Harvest", ["product", "kg", "price_per_kg"])` y est déjà défini. Complète les quatre fonctions suivantes :

### 1. `create_harvest`

```python
def create_harvest(product: str, kg: int, price_per_kg: int) -> Harvest:
```

- Si `product` est vide, ou si `kg < 0` ou `price_per_kg < 0`, lève une `ValueError`.
- Renvoie une instance `Harvest(product, kg, price_per_kg)`.

### 2. `total_harvest_value`

```python
def total_harvest_value(harvests: list[Harvest]) -> int:
```

- Renvoie la somme des montants `h.kg * h.price_per_kg` pour toutes les fiches de `harvests` (`0` si la liste est vide).

### 3. `compare_batches`

```python
def compare_batches(batch_a: list[int] | tuple[int, ...], batch_b: list[int] | tuple[int, ...]) -> int:
```

- Compare `batch_a` et `batch_b` élément par élément (ordre lexicographique), même si l'une est une `list` et l'autre un `tuple`.
- Renvoie `-1` si `batch_a < batch_b`, `0` si elles sont égales, `1` si `batch_a > batch_b`.

### 4. `best_ranked_team`

```python
def best_ranked_team(teams: list[tuple[int, int, str]]) -> tuple[int, int, str]:
```

- Si `teams` est vide, lève une `ValueError`.
- Chaque élément est un tuple `(points, goal_diff, name)`. Renvoie le meilleur tuple selon l'ordre lexicographique.

## Exemples

```python
>>> h = create_harvest("Cacao", 20, 1400)
>>> h.product
'Cacao'
>>> total_harvest_value([h])
28000
>>> compare_batches([10, 20], (10, 25))
-1
>>> best_ranked_team([(15, 2, "Bamboutos"), (15, 5, "Panthère")])
(15, 5, 'Panthère')
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/40-fiches-recolte-namedtuple
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
