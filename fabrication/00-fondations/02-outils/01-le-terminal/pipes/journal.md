# Journal de production — `0.2/pipes`

## Plan

- **Décisions** : centrer la leçon sur le mécanisme des flux (`stdin`, `stdout`, `stderr`) et du pipe `|`, la comparaison claire `|` vs `>` / `>>`, le rôle de `tee` (et `tee -a`), et des enchaînements concrets (`ls`, `find`, `cat`, `grep`, `less`, `tee`) sur le site de la coopérative de karité de Kara.
- **Écarté** : les options avancées de `find -exec`, `xargs` ou `awk`/`sed` (vues dans d'autres notions du chapitre 1 et du chapitre 2).
- **Doutes** : aucun bloc Python dans cette leçon (commandes `bash` uniquement), toutes les sorties ont été relevées sur un dossier de test réel via Git Bash (GNU `ls`, `find`, `cat`, `grep`, `tee`) le 18 décembre 2026.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> Mécanisme en 5 étapes + analogie de la table de tri et sa limite -> Schéma SVG (`assets/pipes-schema.svg`) -> Tableau `|` vs `>` vs `>>` + `tee` -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `pipe` (catégorie A, déjà prévu dans `fiche.md`), `stdin` (catégorie A), `tee` (catégorie A).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le premier est l'entrée standard, notée stdin… » | f8 |
| « Le deuxième est la sortie standard, notée stdout… » | f9 |
| « Le troisième est la sortie d'erreur, notée stderr… » | f4 |
| « Mais quand tu places la barre verticale `\|` entre deux commandes… » | f1 |
| « Avant même d'appliquer d'éventuelles redirections de `commande1`… » | f3 |
| « Il branche la sortie `stdout` de `commande1` sur l'entrée `stdin`… » | f2 |
| « Le shell lance chaque commande du pipeline dans son propre sous-shell… » | f5 |
| « Si le pipeline n'est pas lancé en arrière-plan, le shell attend… » | f7 |
| « Crée le fichier ou écrase son contenu s'il existe déjà » | f10 |
| « Ajoute à la fin du fichier sans effacer l'existant » | f11 |
| « Elle lit `stdin` et copie le texte à la fois dans un ou plusieurs fichiers et sur `stdout` » | f12 |
| « avec l'option `-a`, elle ajoute les lignes à la fin sans rien effacer » | f13 |
| « Lorsqu'on ne lui donne aucun nom de fichier en mode non récursif, `grep` lit directement `stdin` » | f15 |
| « `grep` n'affiche que les deux lignes qui contiennent le motif » | f14 |
| « Koffi utilise `find` pour parcourir toute l'arborescence depuis le dossier courant `.` » | f17 |
| « `less` n'a pas besoin de charger toute l'entrée avant de s'ouvrir… » | f16 |
| « L'opérateur `\|` ne relie que `stdout` (flux 1) à `stdin` (flux 0) » | f2 |
| « le code de retour d'un pipeline est celui de sa dernière commande, sauf si l'option `pipefail` est activée » | f6 |
| « utilise l'opérateur `\|&`, qui est un raccourci de `2>&1 \|` » | f4 |
