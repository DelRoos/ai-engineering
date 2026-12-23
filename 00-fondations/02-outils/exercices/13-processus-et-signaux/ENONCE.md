---
id: "0.2-ex13"
titre: "Processus, signaux et éditeur nano"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Processus, signaux et éditeur nano

**Objectif évalué** : O1 (lire la sortie de `ps aux`, repérer un processus gourmand, choisir entre `SIGTERM` et `SIGKILL`, et maîtriser les raccourcis de `nano`).

## Contexte

À Lomé, l'ordinateur d'Aïcha ralentit et son ventilateur souffle fort pendant qu'un script d'import de la coopérative de Kara tourne en boucle. Elle inspecte les processus avec `ps aux`, tente d'abord un arrêt propre avant de forcer si besoin, puis modifie `config.env` avec `nano`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `parse_ps_aux(ps_output)`

Analyse la sortie texte de `ps aux` :

- Ignore les lignes vides et la ligne d'en-tête (`USER PID ...`).
- Découpe chaque ligne en 11 champs maximum (`line.split(None, 10)`) pour garder les espaces dans `COMMAND`. Lève `ValueError` si une ligne a moins de 11 champs.
- Renvoie une liste de dictionnaires `{"user": str, "pid": int, "cpu": float, "mem": float, "stat": str, "command": str}`.

### 2. `find_heavy_processes(processes, min_cpu=50.0, command_filter=None)`

Filtre les processus dont `cpu >= min_cpu` (et dont `command` contient `command_filter` s'il est fourni), triés par `cpu` décroissant (puis `pid` croissant en cas d'égalité).

### 3. `choose_kill_command(pid, attempts_with_sigterm=0)`

- Lève `ValueError` si `pid <= 0` ou `attempts_with_sigterm < 0`.
- Si `attempts_with_sigterm == 0`, renvoie `{"signal": "SIGTERM", "signal_number": 15, "command": f"kill {pid}", "force": False}`.
- Sinon (processus bloqué après au moins une tentative `SIGTERM`), renvoie `{"signal": "SIGKILL", "signal_number": 9, "command": f"kill -9 {pid}", "force": True}`.

### 4. `resolve_editor_command(action)`

Renvoie la séquence clavier exacte pour chaque action (lève `ValueError` si inconnue) :

- `"save_nano"` → `"Ctrl+O puis Entrée"`
- `"quit_nano"` → `"Ctrl+X"`
- `"search_nano"` → `"Ctrl+W"`
- `"cut_line_nano"` → `"Ctrl+K"`
- `"paste_nano"` → `"Ctrl+U"`
- `"quit_vim_force"` → `"Échap puis :q! puis Entrée"`

## Exemples

```python
>>> choose_kill_command(4812, attempts_with_sigterm=0)
{'signal': 'SIGTERM', 'signal_number': 15, 'command': 'kill 4812', 'force': False}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/13-processus-et-signaux
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
