---
id: "0.1-ex20"
titre: "Simuler le service avec while"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Simuler le service avec while

**Objectif évalué** : O2 — répéter une action tant qu'une condition reste vraie avec `while` et des accumulateurs.

## Contexte

Au marché de Sandaga, Fatou vend des sachets de beignets de taille fixe jusqu'à épuisement du plateau. Le soir, elle note aussi combien de jours d'économie il lui faut pour acheter un nouvel ustensile.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `serve_clients`

```python
def serve_clients(initial_stock: int, batch_size: int) -> int:
```

- Si `batch_size <= 0`, lève une `ValueError`.
- Tant que le stock restant est supérieur ou égal à `batch_size`, sers un client (retire `batch_size` du stock et ajoute `1` au compteur de clients).
- Renvoie le nombre de clients servis.

### 2. `days_to_reach_target`

```python
def days_to_reach_target(daily_profit: int, target: int) -> int:
```

- Si `target <= 0`, renvoie `0`.
- Si `daily_profit <= 0`, lève une `ValueError`.
- Avec une boucle `while`, cumule `daily_profit` chaque jour tant que l'épargne totale est strictement inférieure à `target`.
- Renvoie le nombre de jours nécessaires.

## Exemples

```python
>>> serve_clients(17, 5)
3
>>> serve_clients(3, 5)
0
>>> days_to_reach_target(2500, 10000)
4
>>> days_to_reach_target(2500, 0)
0
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/20-simuler-service-while
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
