# Journal de production — 0.2/droits

## Plan

### Décisions
- La leçon couvre uniquement les droits classiques Unix (`u`, `g`, `o` et `r`, `w`, `x`), `ls -l`, `chmod` symbolique et octal, la différence fichier/dossier pour `x`, la mention de `chown`, et l'erreur `Permission denied`.
- Les bits spéciaux (`setuid`, `setgid`, `sticky bit`) et les ACL sont volontairement écartés pour garder la leçon ciblée et accessible à Awa.
- Sous Git Bash (Windows NTFS), `chmod` ne reproduit pas fidèlement les droits POSIX (notamment `go-w` ou `644` sur un script avec shebang) : les exemples de sorties Linux seront donc formulés comme conformes aux pages officielles GNU Coreutils / Ubuntu lues via `lire_page.py`, avec mention explicite et datée avant chaque bloc `text`.

### Écarté
- Mode `=` de `chmod` et notation octale à 4 chiffres (`0755`, `4755`) : hors cible pour une introduction de niveau B1.
- `chgrp` détaillé : on mentionne `chown utilisateur:groupe` qui suffit pour changer propriétaire et groupe.

### Doutes
- Aucun doute technique : tous les faits sont sourcés dans `sources.yaml` (GNU Coreutils 9.12, Ubuntu Manpage `chmod(1)`, GNU C Library `Error-Codes`).
