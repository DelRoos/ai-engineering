---
id: "0.1-ex22"
titre: "Filtrer et chercher dans une boucle"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Filtrer et chercher dans une boucle

**Objectif évalué** : O2 — ignorer des tours avec `continue`, sortir tôt avec `break` et gérer le cas sans interruption avec `else`.

## Contexte

Ibrahima relit une liste de montants encaissés séparés par des virgules : certaines cases sont vides ou négatives (erreurs de saisie) et un mot `STOP` marque la fin de la journée. Il vérifie aussi que les codes promo saisis ne contiennent aucun caractère interdit.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `sum_valid_amounts`

```python
def sum_valid_amounts(amounts_csv: str) -> int:
```

- Découpe `amounts_csv` sur `","` et nettoie chaque morceau avec `.strip()`.
- Ignore les morceaux vides (`""`) avec `continue`.
- Si un morceau vaut `"STOP"` (insensible à la casse), arrête la boucle immédiatement avec `break`.
- Convertis le morceau en entier avec `int(...)`. S'il est strictement négatif (`< 0`), ignore-le avec `continue`.
- Additionne tous les autres montants et renvoie le total.

### 2. `find_first_invalid_char`

```python
def find_first_invalid_char(code: str) -> str:
```

- Parcourt `code` caractère par caractère avec `for`.
- Un caractère est autorisé s'il est alphanumérique (`char.isalnum()`) ou égal à `"-"`.
- Dès qu'un caractère non autorisé apparaît, interromps la boucle avec `break` et renvoie `f"Caractère interdit : {char}"`.
- Utilise le bloc `else:` de la boucle `for` pour renvoyer `"Code valide"` lorsque tous les caractères sont autorisés.

## Exemples

```python
>>> sum_valid_amounts("500, -100, 0, 1200, STOP, 300")
1700
>>> find_first_invalid_char("TABASKI-10")
'Code valide'
>>> find_first_invalid_char("TABASKI#10")
'Caractère interdit : #'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/22-filtrer-chercher-boucles
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
