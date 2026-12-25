# Journal de production — 0.2 / annuler

## Plan

- **Décisions** :
  - Structure en 3 temps suivant l'ordre des zones Git : `git restore <fichier>` (working tree), `git restore --staged <fichier>` (staging area), puis `git revert <commit>` (historique des commits), avec mention de l'ancien `git checkout -- <fichier>`.
  - Analogie du carnet de brouillon (working tree), du carton d'expédition (staging area) et du registre relié (historique) à la coopérative de Kara.
  - Trois exemples bash exécutés en réel dans un dépôt temporaire via Git Bash : 1) `git restore` simple ; 2) `git restore --staged` puis vérification que le fichier reste modifié ; 3) `git revert --no-edit` sur un mauvais tarif de beurre de karité.
- **Écarté** :
  - `git reset` (--soft, --mixed, --hard) est traité dans la leçon suivante (`0.2/reset`), donc on ne le détaille pas ici pour garder un seul sujet.
  - `git restore --source` est mentionné brièvement comme option avancée sans en faire le cœur de la leçon.
- **Doutes** :
  - Aucun doute sur les faits ; toutes les sorties seront relevées le 23 décembre 2026 via Git Bash.

## Rédaction

- **Décisions** :
  - Rédaction en phrases courtes (<= 20 mots) au présent et au tutoiement, en gardant l'ancrage à Lomé et Kara.
  - Exemples bash exécutés en réel dans un dépôt temporaire sous Git Bash le 23 décembre 2026 ; les sorties ont été relevées mot pour mot.
  - Schéma SVG `annuler-schema.svg` conçu avec `viewBox="0 0 460 320"` et texte 18 px (soit > 14 px à 360 px de large) et couleurs moyennes lisibles sur fond clair et sombre.
- **Écarté** :
  - Pas de détail sur `git reset` (leçon suivante `0.2/reset`).
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Ce qui a déjà été enregistré dans un commit peut presque toujours être retrouvé » | f7 |
| « En revanche, une modification locale perdue avant tout commit ne peut pas être récupérée via Git » | f7 |
| « La commande `git restore <fichier>` remet le fichier du working tree dans l'état de la staging area » | f1 |
| « Si la staging area ne contient aucune nouvelle version, elle recopie celle du dernier commit (`HEAD`) » | f1, f2 |
| « Dans les deux cas, tes modifications locales sur le disque sont écrasées » | f6 |
| « C'est une action irréversible pour les édits non validés » | f6, f7 |
| « Si un fichier suivi manque dans la source de restauration, Git le supprime pour correspondre à cette source » | f5 |
| « Cette option restaure uniquement la staging area depuis `HEAD` » | f2, f3 |
| « Le working tree n'est pas touché » | f3 |
| « Git permet aussi de combiner `--staged` et `--worktree` avec `--source=HEAD` en une seule commande » | f3, f4 |
| « Elle servait à changer de branche (`git checkout <branche>`) ou à restaurer un fichier (`git checkout -- <fichier>`) » | f9 |
| « Depuis la version 2.23, Git propose `git restore` pour restaurer des fichiers de façon claire » | f8 |
| « Le livre officiel Pro Git recommande désormais `git restore` et `git restore --staged` » | f8 (Pro Git) |
| « Elle calcule ensuite l'opération inverse et enregistre un **nouveau commit** par-dessus `HEAD` » | f10 |
| « Par défaut dans un terminal, `git revert` ouvre ton éditeur de texte pour modifier le message du nouveau commit » | f13 |
| « Pour garder le message par défaut sans ouvrir l'éditeur, ajoute `--no-edit` » | f13 |
| « L'option `-n` (`--no-commit`) applique l'annulation dans le working tree et la staging area sans créer de commit » | f14 |
| « `git revert` exige un working tree propre, sans modification non validée par rapport à `HEAD` » | f11 |
| « De plus, si des commits récents ont touché les mêmes lignes, `git revert` peut provoquer un conflit de fusion » | f12 |
