# Relecture élève — Chapitre 4 : Scripts shell (Module 0.2)

- **Persona** : Awa, 19 ans, à Bafoussam (PC Core i3, 8 Go RAM, Windows 10 avec WSL, forfait mobile 2 Go/semaine).
- **Fichier relu** : `00-fondations/02-outils/cours/04-scripts-shell.mdx`
- **Date** : 23 décembre 2026

## Liste des blocages classés par gravité

*(Aucun blocage critique `[bloquant]` détecté : j'ai pu suivre tout le chapitre et faire tous les mini-exercices.)*

- `[gênant]` `04-scripts-shell.mdx:110-112` — Dans l'Exemple 1, deux syntaxes inédites apparaissent d'un coup : `printf "lot,produit,kg\n..."` et `cat << 'EOF' > prep_karite.sh ... EOF`. Je ne sais pas ce que fait `<< 'EOF'` ni pourquoi on n'utilise pas simplement `nano` comme au chapitre 3. — Expliquer en une phrase ce que fait `cat << 'EOF' > fichier` (écrire plusieurs lignes d'un coup dans un fichier jusqu'au mot `EOF`).
- `[gênant]` `04-scripts-shell.mdx:383,502` — La commande `printf "[%s]\n"` (puis `printf "<%s>\n"` dans le mini-exercice `variables-shell-1`) utilise `%s` et `\n` sans avoir été expliquée. — Ajouter une courte note la première fois que `printf "[%s]\n"` est utilisé : « `printf` remplace `%s` par chaque argument reçu et ajoute un retour à la ligne (`\n`) ».
- `[gênant]` `04-scripts-shell.mdx:671` — Dans l'Exemple 2, la ligne `: > pages/savon.md` apparaît sans explication. Je ne sais pas ce que signifie `:` tout seul devant `>`. — Expliquer que `:` est une commande vide qui ne fait rien, donc `: > fichier` crée un fichier vide.
- `[gênant]` `04-scripts-shell.mdx:704` — Dans l'Exemple 3, `numero=$((numero + 1))` utilise des doubles parenthèses `$((...))`. La leçon 2 vient d'enseigner `$(...)` avec une seule parenthèse pour capturer une commande. — Préciser en une phrase sous l'exemple que `$((...))` sert à faire un calcul arithmétique en bash (différent de `$(...)`).
- `[confort]` `04-scripts-shell.mdx:86` — Le texte mentionne « les `&&` ou `||` intermédiaires » dès la leçon 1, avant leur explication. — Préciser « les enchaînements conditionnels `&&` ou `||` ».
- `[confort]` `04-scripts-shell.mdx:417,522` — L'Exemple 2 (ligne 417) et la solution de `variables-shell-2` (ligne 522) écrivent `#!/bin/bash` au lieu de `#!/usr/bin/env bash`. — Uniformiser avec `#!/usr/bin/env bash`.
- `[confort]` `04-scripts-shell.mdx:452` — L'Exemple 3 utilise `{ read -r PRODUIT; read -r PRIX; ... }` après un pipe `|` sans expliquer ce groupement. — Mentionner en une phrase que `{ ...; }` regroupe plusieurs commandes pour qu'elles lisent toutes le même pipe.
- `[confort]` `04-scripts-shell.mdx:852,888` — Les sigles `SFTP` et `TCP` sont utilisés sans définition courte. — Ajouter une courte parenthèse explicative.
- `[confort]` `04-scripts-shell.mdx:1111,1208` — La redirection `>&2` est utilisée pour écrire sur `stderr`, alors que les prérequis mentionnent `2>&1`. — Rappeler en une phrase que `>&2` envoie la sortie normale (`echo`) vers `stderr` (descripteur `2`).
- `[confort]` `04-scripts-shell.mdx:1164,1213,1287` — La leçon 5 utilise `[ ... ]` alors que la leçon 3 recommande `[[ ... ]]` en bash. — Uniformiser avec `[[ ... ]]`.
- `[confort]` `04-scripts-shell.mdx:1229` — L'Exemple 3 utilise `check_source "$src_dir" || return 1` sans avoir présenté `cmd || fallback`. — Expliquer brièvement `||` avant ou dans l'exemple.
- `[confort]` `04-scripts-shell.mdx:1361` — Doute sur le démarrage automatique de `cron` sous Windows 10 avec WSL. — Préciser que `cron` tourne en permanence sur un serveur Linux, alors que sous WSL il faut parfois le démarrer manuellement pour tester en local.

## Bilan des 12 mini-exercices

Tous faits **avant** de lire `<Solution>` :

1. `script-shell-1` — **Réussi**
2. `script-shell-2` — **Réussi**
3. `variables-shell-1` — **Réussi**
4. `variables-shell-2` — **Réussi**
5. `conditions-shell-1` — **Réussi**
6. `conditions-shell-2` — **Réussi**
7. `ssh-distant-1` — **Réussi**
8. `ssh-distant-2` — **Réussi**
9. `fonctions-shell-1` — **Réussi**
10. `fonctions-shell-2` — **Réussi**
11. `planifier-cron-1` — **Réussi**
12. `planifier-cron-2` — **Réussi**

- **Score : 12 réussis / 12** (0 raté).
- **Indices utilisés** : sans objet.

## Ce que je sais faire maintenant

Je sais écrire un script bash fiable avec `#!/usr/bin/env bash`, `set -euo pipefail`, des variables protégées par des guillemets doubles, des conditions `if [[ ... ]]`, des boucles `for`/`while` et des fonctions avec `local`/`return`/`$(...)`, puis le déployer sur un serveur Linux via `ssh`/`scp`/`rsync` et le planifier automatiquement dans `crontab` avec ses logs.
