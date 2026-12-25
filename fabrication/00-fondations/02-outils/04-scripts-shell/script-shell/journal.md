# Journal de production — 0.2/script-shell

## Plan

- **Décisions** :
  - Un seul sujet : écrire, sécuriser et exécuter un premier script bash (`.sh`, commentaires `#`, shebang, `chmod +x` vs `bash`, `set -euo pipefail`, `$?` et `exit`).
  - Les exemples n'utilisent pas `if/then` ni de variables d'arguments (`$1`) car ces notions appartiennent aux leçons suivantes (`variables-shell`, `conditions-shell`).
  - Toutes les commandes bash des exemples ont été exécutées sous Git Bash le 23 décembre 2026 ; le cas `Permission denied` sous Linux/WSL s'appuie sur la documentation officielle de bash (`Exit Status`, code `126`).
- **Écarté** :
  - Les boucles, conditions `if` et arguments `$1` (reportés aux leçons suivantes du chapitre 4).
- **Doutes** :
  - Aucun.

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un script shell est un simple fichier texte… » | f1 |
| « Quand tu lances ce fichier avec bash… » | f1 |
| « Dès que bash rencontre le caractère #… » | f7 |
| « Lorsque la première ligne commence par #!… » | f2 |
| « #!/bin/bash suppose que bash… » | f3 |
| « #!/usr/bin/env bash demande à l'outil env… » | f3 |
| « La seconde forme est plus portable… » | f3 |
| « Taper bash prep_karite.sh : tu appelles… » | f1 |
| « Pour que ./prep_karite.sh fonctionne… » | f4 |
| « Tu l'ajoutes une seule fois avec chmod… » | f5 |
| « L'opérateur + ajoute le droit choisi… » | f5 |
| « Une fois ce droit activé, ./prep_karite.sh… » | f6 |
| « set -e arrête immédiatement le script… » | f8 |
| « set -u considère toute variable non définie… » | f9 |
| « set -o pipefail fait en sorte qu'un pipe… » | f10 |
| « Chaque commande Linux renvoie à sa fin… » | f11 |
| « La convention du shell est simple : 0… » | f12 |
| « Il existe une seule façon de réussir… » | f12 |
| « Bash stocke toujours le code de sortie… » | f14 |
| « Par défaut, il renvoie le code de sa… » | f15 |
| « Tu peux aussi choisir ce code… » | f15 |
| « Tu lances ./prep_karite.sh sous Linux… code de sortie 126 » | f13 |
| « Le fichier existe, mais son bit d'exécution… » | f4, f13 |
| « Sans option stricte, bash ignore… » | f8, f9 |
