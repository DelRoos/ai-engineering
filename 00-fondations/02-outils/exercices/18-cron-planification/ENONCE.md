---
id: "0.2-ex18"
titre: "Planifier des tâches avec cron"
module: "0.2"
objectifs: [O1]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Planifier des tâches avec cron

**Objectif évalué** : O1 (valider les 5 champs d'une planification `cron`, repérer les pièges d'environnement `PATH`/chemins relatifs/redirections, et construire une entrée crontab fiable).

## Contexte

À Lomé, Koffi et Aïcha automatisent la sauvegarde nocturne et la vérification régulière du site de la coopérative de karité de Kara avec `cron`. Avant d'installer leurs tâches dans `crontab -e`, ils veulent valider leurs horaires et détecter les pièges classiques qui font échouer un script sous `cron`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_cron_schedule(expr)`

Analyse une expression de 5 champs (`minute hour day_of_month month day_of_week`) :

- Plages valides : `minute` (`0..59`), `hour` (`0..23`), `day_of_month` (`1..31`), `month` (`1..12`), `day_of_week` (`0..7`).
- Syntaxes supportées : `*`, `*/N` (`N >= 1`), `A-B`, `A-B/N`, listes séparées par `,` et entiers simples.
- Lève `ValueError` si `expr` n'a pas 5 champs ou contient une valeur hors plage ou invalide.
- Renvoie un dictionnaire `{"minute": [...], "hour": [...], "day_of_month": [...], "month": [...], "day_of_week": [...]}` avec les listes d'entiers triées et sans doublons.

### 2. `audit_crontab_line(line)`

Audite une ligne crontab complète (lève `ValueError` si vide, si c'est un commentaire `#`, s'il y a moins de 6 champs ou si l'horaire est invalide) et renvoie `{"schedule": ..., "command": ..., "issues": [...], "valid": bool}` :

- `"relative_path"` : la commande ne commence pas par `/` (ou un argument de script commence par `./` ou `~/`) ;
- `"missing_log_redirect"` : aucune redirection `>>` ou `>` vers un fichier log ;
- `"missing_stderr_redirect"` : `2>&1` absent ou placé **avant** la redirection `>>` / `>` ;
- `"inline_comment"` : présence d'un `#` dans la partie commande.

### 3. `build_crontab_entry(minute, hour, day_of_month, month, day_of_week, command, log_path)`

Valide les 5 champs, vérifie que `command` et `log_path` utilisent des chemins absolus (commençant par `/`) sans `#`, et renvoie la ligne complète terminée par `\n` avec `>> <log_path> 2>&1`.

## Exemples

```python
>>> parse_cron_schedule("0 2 * * 1-5")["hour"]
[2]
>>> audit_crontab_line("0 2 * * * ./backup.sh")["issues"]
['relative_path', 'missing_log_redirect', 'missing_stderr_redirect']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/18-cron-planification
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
