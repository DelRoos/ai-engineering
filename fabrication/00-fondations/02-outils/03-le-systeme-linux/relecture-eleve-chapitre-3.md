# Relecture élève (Awa) — Chapitre 3 : Le système Linux

Fichier relu : `00-fondations/02-outils/cours/03-le-systeme-linux.mdx` (1 783 lignes, 7 leçons, 14 mini-exercices).

## Vérification des images

Les 7 fichiers `./assets/*.svg` mentionnés dans le cours existent tous dans `00-fondations/02-outils/assets/` :
- `droits-schema.svg` (ligne 144)
- `sudo-apt-schema.svg` (ligne 349)
- `path-schema.svg` (ligne 585)
- `alias-config-schema.svg` (ligne 832)
- `processus-schema.svg` (ligne 1079)
- `nano-schema.svg` (ligne 1291)
- `archives-schema.svg` (ligne 1475)

## 1. Points relevés par gravité

**Bloquant :**
Aucun point bloquant : tout le cours est progressif, bien illustré et adapté à un PC Windows 10 + WSL avec un forfait de 2 Go/semaine.

**Gênant :**
- [gênant] 03-le-systeme-linux.mdx:134 — `sudo` et `root` sont utilisés pour `sudo chown aicha:karite deploy.sh` avant d'être expliqués à la leçon 2 (ligne 294) — ajouter un court renvoi « (tu verras `sudo` et `root` à la leçon suivante) ».
- [gênant] 03-le-systeme-linux.mdx:201 — `ls -ld archives_kara` utilise l'option `-d` sans l'expliquer (au chapitre 1, seul `ls -l` était vu, et sans `-d` la commande liste le contenu du dossier au lieu du dossier lui-même) — préciser en une phrase que `-d` affiche les droits du dossier lui-même.
- [gênant] 03-le-systeme-linux.mdx:595 — La variable spéciale `$?` apparaît dans l'Exemple 1 (puis à la ligne 629) sans avoir été présentée dans la leçon (la ligne 531 parle de « code de sortie » sans montrer `$?`) — indiquer entre parenthèses que `$?` contient le code de sortie de la dernière commande.
- [gênant] 03-le-systeme-linux.mdx:654-655 — L'Exemple 3 enchaîne `$(mktemp -d)`, `printf` et `#!/bin/bash` sans les expliquer — ajouter un mot rapide sur `$(mktemp -d)` et `#!/bin/bash` (ou simplifier la création du script) pour ne pas perdre une débutante qui essaie de reproduire l'exemple.
- [gênant] 03-le-systeme-linux.mdx:1447 — Sur une installation Ubuntu WSL fraîche, `zip` et `unzip` ne sont pas toujours préinstallés — signaler qu'en cas de `command not found`, il suffit de les installer avec `sudo apt install zip unzip`.

**Confort :**
- [confort] 03-le-systeme-linux.mdx:330 — Le texte dit que `pip` a été croisé « au module 0.0 », alors que `<Prerequis>` (ligne 26) le rattache au « module `0.1` » — harmoniser le numéro de module.
- [confort] 03-le-systeme-linux.mdx:596 — `bash -c` est utilisé pour lancer un sous-shell sans expliquer l'option `-c` — ajouter une courte précision (« `bash -c` exécute une commande dans un nouveau shell »).
- [confort] 03-le-systeme-linux.mdx:1086 — Lorsqu'un serveur tourne avec `&`, son message de démarrage s'affiche après l'invite de commande ; préciser qu'il suffit d'appuyer sur `Entrée` pour retrouver une invite propre éviterait de croire que le terminal est bloqué.
- [confort] 03-le-systeme-linux.mdx:1116 — Dans la sortie de `ps aux | grep python3`, la ligne `grep --color=auto python3` apparaît sans explication — mentionner en une demi-phrase que `grep` se trouve lui-même dans la liste des processus.

## 2. Bilan des 14 mini-exercices

Tous les **14 mini-exercices ont été réussis** du premier coup sans ambiguïté :
1. `droits-1` : réussi (fichier ordinaire `-`, `koffi` `rw-`, `karite` `r--`, autres `---`).
2. `droits-2` : réussi (`chmod ug+x backup.sh` et `chmod 754 backup.sh`).
3. `sudo-apt-1` : réussi (`sudo apt update`, `apt show curl`, `sudo apt install curl`).
4. `sudo-apt-2` : réussi (`sudo apt install nano` pour l'outil système, `pip install pytest` dans le `venv` sans `sudo`).
5. `path-1` : réussi (`printenv` n'affiche rien et renvoie `1` car non exportée ; `echo` affiche le numéro ; corriger avec `export COOP_TEL="+22890000000"`).
6. `path-2` : réussi (oubli de `:$PATH` qui écrase les dossiers système ; corriger avec `export PATH="$HOME/.local/bin:$PATH"`).
7. `alias-config-1` : réussi (`alias ll='ls -la'`, `type -t ll`, `unalias ll`).
8. `alias-config-2` : réussi (ligne 2 `alias ou='echo $PWD'` avec guillemets simples, puis `source ~/.bashrc`).
9. `processus-1` : réussi (`jobs -l` puis `kill %1`).
10. `processus-2` : réussi (`SIGTERM` ignoré par le script bloqué ; dernier recours `kill -9 6240`).
11. `nano-1` : réussi (`Ctrl+O`, `Entrée`, `Ctrl+X`).
12. `nano-2` : réussi (`Échap`, `:q!`, `Entrée`).
13. `archives-1` : réussi (`curl -sL -o kara.tar.gz https://exemple.org/releases/v2/export.tar.gz`).
14. `archives-2` : réussi (`unzip -l donnees_kara.zip` puis `unzip -d import_kara donnees_kara.zip`).

## 3. Conclusion

Je sais maintenant lire et modifier les droits d'accès sur Ubuntu (`ls -l`, `chmod`, `chown`), installer ou nettoyer des logiciels système sans gaspiller mon forfait (`sudo`, `apt`), configurer mon `$PATH` et mes `alias` durablement dans `~/.bashrc`, surveiller et arrêter proprement des processus (`ps`, `top`, `kill`, `&`, `jobs`, `fg`), éditer un fichier dans le terminal avec `nano` (et sortir de Vim avec `:q!`), et télécharger ou décompresser des archives en sécurité (`curl`, `zip`, `tar`).
