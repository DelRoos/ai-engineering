# Journal de production — `0.2/se-reperer`

## Plan

- **Décisions** : Le module `0.0/naviguer` a déjà posé `pwd`, `ls`, `cd`, `cd ..`, `cd ~`, `cd /`, et la notion de chemin relatif/absolu. Cette leçon `0.2/se-reperer` reprend directement sous Linux/WSL avec le fil rouge de Koffi et Aïcha (site de la coopérative de karité de Kara).
- **Écarté** : Les droits détaillés (`chmod`) et la création/suppression (`mkdir`, `cp`, `mv`, `rm`) appartiennent aux leçons suivantes (`gerer-fichiers`, `droits`). On reste centré sur le repérage (`ls -la`, `.`, `..`, `cd -`, `find . -maxdepth 2`, `/home` vs `/mnt/c`, casse).
- **Doutes** : Aucun — toutes les commandes et sorties ont été relevées directement sur Ubuntu WSL le 18 décembre 2026.

## Rédaction

- **Structure** : Problème (projet `karite-kara`), analogie du bâtiment à étages + limite, mécanisme en 5 sous-sections (`.`/`..`, fichiers cachés/`ls -la`, `cd -`, `find`/`tree`, WSL `/home` vs `/mnt/c` et casse), schéma SVG, 3 exemples réels, 2 erreurs fréquentes, 2 mini-exercices avec solutions, « À retenir », 7 notes de bas de page.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu connais déjà `pwd`, `ls`, `cd`… » | règle de la formation (module 0.0) |
| « Sous Linux, chaque dossier contient deux entrées spéciales… » | f4 |
| « Les deux points `..` désignent toujours le dossier parent… » | f1, f4 |
| « Par exemple, tu verras plus loin la commande `find . -maxdepth 2`… » | f11, f12 |
| « Sous Linux, le séparateur est toujours la barre oblique `/`… » | f1 |
| « Par défaut, `ls` ignore tous les noms qui commencent par un point. » | f3 |
| « `ls -a` (*all*, tout) affiche chaque élément… » | f4 |
| « `ls -A` (*almost all*, presque tout) affiche les fichiers cachés… » | f5 |
| « `ls -l` (format long) affiche le type, les droits… » | f6 |
| « `ls -h` (*human-readable*, lisible) ajoute une lettre d'unité… » | f7 |
| « Elle vaut `d` pour un dossier… » | f6 |
| « `PWD` contient le dossier de travail actuel, et `OLDPWD`… » | f9 |
| « Quand tu tapes `cd -`, `bash` remplace `-` par `$OLDPWD`… » | f8, f10 |
| « L'outil `tree` dessine une liste indentée… » | f13, f14 |
| « `find . -maxdepth 2` : `find` part de `.` par défaut… » | f11, f12 |
| « `ls -R` : l'option `-R` (*recursive*)… » | f3, GNU ls-which |
| « Mais tu accèdes aussi à tes fichiers Windows via `/mnt/c/`… » | f16 |
| « Microsoft recommande de stocker tes projets Linux dans `/home/<utilisateur>/`… » | f15 |
| « Windows ignore la casse, alors que Linux y est sensible. » | f17 |
| « `bash: cd: Pages: No such file or directory` » | f18 |
