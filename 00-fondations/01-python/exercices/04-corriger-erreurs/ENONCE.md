---
id: "0.1-ex04"
titre: "Réparer le script du cahier de ventes"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-03
---

# Réparer le script du cahier de ventes

**Objectif évalué** : O1 — repérer et corriger une `SyntaxError` et une `NameError` dans un script Python.

## Contexte

Pour résumer les ventes de la journée à Sandaga, Ibrahima a écrit un premier brouillon de fonction :

```python
def compute_daily_report(vendor_name: str, morning_sales: int, afternoon_sales: int) -> str:
    total = mornin_sales + afternoon_sales
    return f"{vendor_name} : {total} FCFA (matin {morning_sales}, après-midi {afternoon_sales})
```

Quand il lance son script, Python refuse de l'exécuter : il y a d'abord une `SyntaxError`, puis une `NameError` cachée sur une variable mal orthographiée.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète la fonction :

```python
def compute_daily_report(vendor_name: str, morning_sales: int, afternoon_sales: int) -> str:
```

- Repère les deux erreurs dans le brouillon d'Ibrahima (une `SyntaxError` et une `NameError`).
- Écris la version corrigée qui additionne `morning_sales` et `afternoon_sales`, puis renvoie la chaîne exacte :
  `<vendor_name> : <total> FCFA (matin <morning_sales>, après-midi <afternoon_sales>)`

## Exemples

```python
>>> compute_daily_report("Fatou", 7000, 5500)
'Fatou : 12500 FCFA (matin 7000, après-midi 5500)'
>>> compute_daily_report("Ousmane", 3000, 2000)
'Ousmane : 5000 FCFA (matin 3000, après-midi 2000)'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/04-corriger-erreurs
```

Tous les tests doivent passer. Si Python signale encore une erreur, lis la dernière ligne du message pour savoir s'il s'agit d'une `SyntaxError` ou d'une `NameError`.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
