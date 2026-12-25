# Journal de production — `0.2/reset`

## Plan

- **Décisions** : structurer la leçon autour des 3 espaces de Git (`HEAD`/branche, `staging area`, `working tree`) pour expliquer pourquoi `--soft`, `--mixed` (défaut) et `--hard` agissent en cascade. Compléter avec `git reset <fichier>` (rappel de désindexation) et la comparaison `git reset` vs `git revert` sur l'historique partagé. Fil rouge de Koffi et Aïcha à Lomé / coopérative de karité de Kara (`accueil.md`, `catalogue.md`, `tarifs.md`).
- **Écarté** : les options avancées `--merge`, `--keep`, `--patch` (`-p`) et le détail du `reflog` (qui a sa propre leçon au chapitre 8).
- **Doutes** : aucun bloc Python dans cette leçon (commandes `bash` / `git` uniquement). Toutes les sorties ont été relevées sur un dépôt temporaire réel via Git Bash le 23 décembre 2026.

## Rédaction

- **Structure** : Problème (Koffi veut corriger un commit, Aïcha veut effacer un essai) -> Les 3 espaces de Git -> Mécanisme en 3 étapes (`--soft`, `--mixed`, `--hard`) + `<Attention>` sur `--hard` -> Cas d'un seul fichier (`git reset <fichier>`) -> Analogie des 3 ardoises à Kara et sa limite -> Schéma SVG (`assets/reset-schema.svg`) -> `git revert` vs `git reset` + tableau comparatif -> 3 exemples progressifs avec sorties réelles datées -> 2 erreurs fréquentes -> 2 mini-exercices -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `HEAD` (catégorie A), `revert` (catégorie A), `working tree` (catégorie A).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le pointeur **HEAD** (prononcé « hèd ») désigne la branche sur laquelle tu travailles… » | f1 |
| « La **staging area** (ou *index*) contient l'instantané préparé pour le prochain commit. » | f2 |
| « Le **working tree** (en français : dossier de travail) est le dossier réel sur ton disque. » | f3 |
| « C'est ton bac à sable où tu modifies tes fichiers dans VS Code. » | f3 |
| « La commande `git reset` fait le chemin inverse, par étapes. » | f4 |
| « Lorsque tu lances `git reset` vers un commit cible, Git suit toujours le même ordre… » | f5 |
| « Le mode choisi (`--soft`, `--mixed` ou `--hard`) dit simplement à Git à quelle étape il doit s'arrêter. » | f5 |
| « Avant de toucher à quoi que ce soit, Git note toujours l'ancienne position de la branche dans `ORIG_HEAD`. » | f13 |
| « La première action de `git reset <commit>` consiste à déplacer la branche pointée par `HEAD` vers le commit choisi. » | f4, f12 |
| « Il fait bien reculer (ou avancer) la branche courante elle-même. » | f4 |
| « Si tu ajoutes l'option `--soft`, Git s'arrête juste après cette première étape. » | f5 |
| « Ta staging area et ton working tree restent intacts. » | f14 |
| « C'est comme si tu avais annulé le dernier `git commit`, tout en gardant tes fichiers déjà prêts… » | f5 |
| « Si tu ne t'arrêtes pas à `--soft`, Git passe à la deuxième étape : il met à jour la staging area… » | f6, f15 |
| « En revanche, ton working tree sur le disque ne change pas. » | f15 |
| « C'est le mode par défaut de `git reset` : si tu tapes simplement `git reset HEAD~1` sans option… » | f7 |
| « Tu te retrouves exactement avant ton `git add` et ton `git commit`. » | f7 |
| « Avec l'option `--hard`, Git franchit la troisième et dernière étape : il aligne aussi ton working tree… » | f8, f16 |
| « Concrètement, Git remplace tous les fichiers suivis sur ton disque par leur version du commit cible. » | f16 |
| « S'il existait des fichiers suivis créés après ce commit cible, ils sont supprimés. » | f16 |
| « `--hard` est l'un des très rares cas où Git peut détruire des données de façon définitive. » | f9 |
| « Si tu as modifié un fichier suivi sans jamais en faire un commit, `git reset --hard` écrase ce fichier… » | f10 |
| « Dans ce cas, Git saute la première étape : `HEAD` et la branche ne bougent pas. » | f11 |
| « Git copie simplement la version du fichier depuis `HEAD` vers la staging area. » | f11 |
| « Sur ton PC, avec `--hard`, les modifications non commitées sur un fichier suivi sont remplacées… » | f10 |
| « En revanche, la documentation officielle prévient : il ne faut pas utiliser `git reset` pour effacer des commits déjà donnés… » | f17 |
| « Contrairement à `reset`, la commande **revert** ne touche pas aux anciens commits : elle crée un *nouveau* commit… » | f18, f19 |
| « Ton working tree doit être propre (sans modifications en cours) avant de lancer `git revert`. » | f18 |
