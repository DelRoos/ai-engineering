---
id: "0.2-ex17"
titre: "Fonctions shell et accès distant SSH"
module: "0.2"
objectifs: [O1, O2]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Fonctions shell et accès distant SSH

**Objectifs évalués** : O1 (configurer `~/.ssh/config` et construire des commandes `scp`/`rsync`) et O2 (auditer des fonctions bash : accolades, `local` et `return`).

## Contexte

À Lomé, Koffi et Aïcha déploient le site de la coopérative de karité de Kara sur un serveur distant. Ils veulent vérifier leur fichier `~/.ssh/config`, générer des commandes de transfert `scp` et `rsync -avz` propres, et auditer leurs fonctions shell pour éviter d'écraser des variables globales ou de renvoyer du texte avec `return`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_ssh_config(config_text)`

Analyse le contenu d'un fichier `~/.ssh/config` (lève `ValueError` si vide, si une directive précède tout `Host`, si un port est hors `1..65535`, ou si `Hostname` ou `User` manque) :

- Renvoie un dictionnaire `{alias: {"hostname": ..., "user": ..., "port": int}}` (`port` vaut `22` par défaut).

### 2. `build_transfer_command(tool, source, target_path, host_alias, host_config=None, use_alias=True, recursive=False)`

Génère la commande `scp` ou `rsync` (lève `ValueError` si `tool` n'est pas `"scp"`/`"rsync"`, si un paramètre texte est vide, ou si `use_alias=False` sans `host_config` valide) :

- Si `use_alias` est `True` : utilise `host_alias:target_path` sans répéter l'utilisateur ni le port (`scp [-r] <source> <alias>:<cible>` ou `rsync -avz <source> <alias>:<cible>`).
- Si `use_alias` est `False` : utilise `user@hostname:target_path` et, si `port != 22`, ajoute `-P <port>` pour `scp` ou `-e "ssh -p <port>"` pour `rsync`.

### 3. `audit_shell_functions(script_text)`

Parcourt un script bash (lève `ValueError` si vide) et renvoie une liste de diagnostics `{"line": numero, "code": code, "content": ligne}` :

- `"missing_brace_space"` : accolade collée dans une déclaration sur une ligne (`f() {echo ok;}`) ;
- `"global_var_in_function"` : affectation `nom=...` dans une fonction sans `local` ;
- `"non_numeric_return"` : `return` suivi d'une valeur qui n'est ni un entier `0..255` ni `$?`.

## Exemples

```python
>>> build_transfer_command("rsync", "./site/", "/var/www/kara/", "kara-prod")
'rsync -avz ./site/ kara-prod:/var/www/kara/'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/17-fonctions-shell-et-ssh
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
