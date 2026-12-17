---
id: "0.1-ex61"
titre: "Journal de caisse avec else et finally"
module: "0.1"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Journal de caisse avec else et finally

**Objectif évalué** : O5 (séparer le chemin nominal dans `else` et le nettoyage garanti dans `finally`).

## Contexte

À Abidjan, Fatou et son neveu Ibrahima utilisent un journal d'opérations pour suivre les encaissements Mobile Money. Ils veulent s'assurer qu'un message de succès n'est enregistré que si aucune erreur ne s'est produite (`else`), et qu'une étape de nettoyage s'exécute **toujours** (`finally`), même si une erreur inattendue interrompt le traitement.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `execute_with_cleanup(action, cleanup_log)`

- Exécute `result = action()` dans le bloc `try`.
- Si `ValueError` ou `ZeroDivisionError` survient, renvoie `("erreur", None)`.
- Dans `else` (si aucune exception n'a été levée), ajoute `"succes"` à `cleanup_log` et renvoie `("ok", result)`.
- Dans `finally`, ajoute `"nettoyage"` à `cleanup_log` (doit s'exécuter même en cas de `return` ou d'une autre exception comme `RuntimeError`).

### 2. `process_daily_file(file_path, status_log)`

- Ouvre `file_path` en lecture UTF-8 et additionne les entiers de chaque ligne non vide (après `.strip()`).
- Si `FileNotFoundError` ou `ValueError` survient, ajoute `"echec"` à `status_log` et renvoie `-1`.
- Dans `else`, ajoute `"valide"` à `status_log` et renvoie la somme calculée.
- Dans `finally`, ajoute `"termine"` à `status_log`.

## Exemples

```python
>>> log = []
>>> execute_with_cleanup(lambda: 1500, log)
('ok', 1500)
>>> log
['succes', 'nettoyage']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/61-journal-caisse-else-finally
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
