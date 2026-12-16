---
id: "0.1-ex46"
titre: "Découper un bulletin de notes en fonctions"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Découper un bulletin de notes en fonctions

**Objectif évalué** : O4 (découper un problème en petites fonctions simples qui s'appellent entre elles).

## Contexte

À Lomé, Komi prépare un outil pour éditer les bulletins trimestriels de sa classe. Au lieu d'écrire une seule longue fonction difficile à lire et à tester, il découpe le traitement en quatre petites fonctions spécialisées : calcul de la moyenne, mention, admission et assemblage du bulletin.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les.

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `compute_average`

```python
def compute_average(grades: list[float]) -> float:
```

- Calcule la moyenne des notes de `grades` et arrondis-la à 2 décimales (`round(..., 2)`).

### 2. `determine_mention`

```python
def determine_mention(average: float) -> str:
```

- Renvoie la mention selon le barème :
  - `>= 16` : `"Très bien"`
  - `>= 14` : `"Bien"`
  - `>= 12` : `"Assez bien"`
  - `>= 10` : `"Passable"`
  - `< 10` : `"Insuffisant"`

### 3. `is_admitted`

```python
def is_admitted(average: float, passing_grade: float = 10.0) -> bool:
```

- Renvoie `True` si `average >= passing_grade`, et `False` sinon.

### 4. `build_report_card`

```python
def build_report_card(
    student_name: str,
    grades: list[float],
    passing_grade: float = 10.0,
) -> dict[str, object]:
```

- Appelle les trois fonctions précédentes pour renvoyer le dictionnaire :
  `{"student": student_name, "average": ..., "mention": ..., "admitted": ...}`

## Exemples

```python
>>> compute_average([12.0, 15.0, 14.0])
13.67
>>> determine_mention(13.67)
'Assez bien'
>>> is_admitted(13.67)
True
>>> build_report_card("Komi", [12.0, 15.0, 14.0])
{'student': 'Komi', 'average': 13.67, 'mention': 'Assez bien', 'admitted': True}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/46-decouper-bulletin-notes
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
