---
id: "0.2-ex12"
titre: "Alias et fichier ~/.bashrc"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Alias et fichier ~/.bashrc

**Objectif évalué** : O1 (analyser la syntaxe d'un `alias` Bash, simuler son expansion et l'enregistrer proprement dans `~/.bashrc` avec des guillemets simples).

## Contexte

Pour éviter de retaper `python3 -m pytest -v` dix fois par heure sur le projet de la coopérative de Kara, Koffi et Aïcha créent des alias dans leur `~/.bashrc`. Ils doivent éviter les espaces autour du `=`, contourner parfois un alias avec `\`, et choisir les guillemets simples pour ne pas figer `$PWD` trop tôt.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_alias_definition(line)`

Analyse une ligne de définition d'alias et renvoie `(nom, commande)` :

- La ligne (nettoyée) doit commencer par `"alias "` et contenir `"="` sans espace juste avant ni juste après `"="`.
- Le nom ne doit pas être vide ni contenir `/`, `$`, `=`, guillemets ou espaces.
- La valeur peut être entourée de guillemets simples `'...'` ou doubles `"..."` (retirés dans le retour), ou être un mot unique sans espace ni guillemet.
- Lève `ValueError` si la syntaxe est invalide.

### 2. `expand_alias_command(command_line, aliases)`

Simule l'expansion d'alias sur une commande simple :

- Si la ligne est vide après `.strip()`, renvoie `""`.
- Si le premier mot commence par `"\\"` (ex. `\ls -la`), retire le `"\\"` et ne développe pas l'alias.
- Si le premier mot est présent dans `aliases`, remplace-le **une seule fois** par `aliases[mot]` en conservant le reste des arguments.
- Sinon renvoie la ligne nettoyée telle quelle.

### 3. `upsert_bashrc_alias(bashrc_path, name, command)`

Ajoute ou met à jour `alias <name>='<command>'` dans `bashrc_path` :

- Lève `ValueError` si `name` est invalide ou si `command` contient une apostrophe simple `'`.
- Si une ligne commençant par `alias <name>=` existe déjà, remplace-la ; sinon ajoute la nouvelle ligne à la fin.
- Conserve toutes les autres lignes du fichier et renvoie la ligne écrite.

## Exemples

```python
>>> parse_alias_definition("alias tk='python3 -m pytest -v'")
('tk', 'python3 -m pytest -v')
>>> expand_alias_command("tk -q", {"tk": "python3 -m pytest -v"})
'python3 -m pytest -v -q'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/12-alias-et-bashrc
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
