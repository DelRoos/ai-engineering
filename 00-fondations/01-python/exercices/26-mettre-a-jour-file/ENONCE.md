---
id: "0.1-ex26"
titre: "Mettre à jour la file des commandes"
module: "0.1"
objectifs: [O3]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Mettre à jour la file des commandes

**Objectif évalué** : O3 — ajouter, retirer et modifier des éléments dans une liste avec les méthodes de liste.

## Contexte

À l'étal de Sandaga, Ibrahima gère la file des clients qui attendent leurs beignets chauds. Il doit parfois placer une commande urgente tout devant, appeler le prochain client, ou annuler une commande si le client part avant d'être servi.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `add_urgent_order`

```python
def add_urgent_order(queue: list[str], client: str) -> None:
```

- Si `client` est une chaîne vide (`""`), lève une `ValueError`.
- Ajoute `client` au **début** de `queue` (modification sur place, la fonction ne renvoie rien).

### 2. `serve_next`

```python
def serve_next(queue: list[str]) -> str:
```

- Si `queue` est vide, lève une `ValueError`.
- Retire le premier client de `queue` et renvoie son nom.

### 3. `cancel_order`

```python
def cancel_order(queue: list[str], client: str) -> bool:
```

- Si `client` est présent dans `queue`, retire sa première occurrence et renvoie `True`.
- Sinon, ne modifie pas `queue` et renvoie `False`.

## Exemples

```python
>>> file = ["Awa", "Moussa"]
>>> add_urgent_order(file, "Fatou")
>>> file
['Fatou', 'Awa', 'Moussa']
>>> serve_next(file)
'Fatou'
>>> cancel_order(file, "Moussa")
True
>>> cancel_order(file, "Inconnu")
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/26-mettre-a-jour-file
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
