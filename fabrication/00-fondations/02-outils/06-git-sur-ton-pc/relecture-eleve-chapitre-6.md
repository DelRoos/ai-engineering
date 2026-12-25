# Relecture élève (Awa) — Chapitre 6 : Git sur ton PC (`0.2`)

- **Fichier relu** : `00-fondations/02-outils/cours/06-git-sur-ton-pc.mdx`
- **Date** : 24 décembre 2026
- **Persona** : Awa, 19 ans, Bafoussam (Windows 10 + WSL, 8 Go RAM, forfait mobile 2 Go/semaine)

## Vérifications préalables

- **Images SVG dans `00-fondations/02-outils/assets/`** : les 8 schémas référencés sont présents et non vides (`pourquoi-git-schema.svg`, `config-git-schema.svg`, `premier-commit-schema.svg`, `historique-schema.svg`, `annuler-schema.svg`, `reset-schema.svg`, `gitignore-schema.svg`, `tags-schema.svg`).
- **Cohérence des exemples et sorties** : les commandes bash et les sorties affichées sont cohérentes entre elles et fidèles au comportement réel de Git.

## Constats classés par gravité

Aucun `[bloquant]` trouvé : le chapitre peut être suivi de bout en bout sans abandon.

- `[gênant]` `06-git-sur-ton-pc.mdx:1205` — La notation `HEAD~1` (puis `c4d5e6f~1` dans `reset-2`) apparaît sans avoir été définie. — **Corrigé** : ajout d'une phrase explicite indiquant que `~1` sur `HEAD~1` ou `<commit>~1` désigne le commit parent juste avant celui indiqué.
- `[confort]` `06-git-sur-ton-pc.mdx:113` — Option `-q` utilisée dans `git init -q -b main` avant son explication. — **Corrigé** : précision ajoutée que `-q` masque les messages habituels de Git pour garder l'exemple court.
- `[confort]` `06-git-sur-ton-pc.mdx:267` — Chemins Windows (`C:/Users/...`) affichés dans `config-git` alors qu'Awa travaille sous WSL (`/home/...`). — Signalé pour information.
- `[confort]` `06-git-sur-ton-pc.mdx:683` — Transition terminologique entre « dossier de travail (*working directory*) » et « *working tree* ». — **Corrigé** : rappel explicite au début de la leçon 4 que *working tree* et *working directory* / dossier de travail désignent la même zone.
- `[confort]` `06-git-sur-ton-pc.mdx:1197` — Mention de « ne détache pas `HEAD` » sans que le détachement de `HEAD` ait été enseigné. — **Corrigé** : reformulation directe sans mentionner le détachement de `HEAD`.
- `[confort]` `06-git-sur-ton-pc.mdx:1662` — Mention de « signature cryptographique (GPG) » sans explication. — **Corrigé** : précision qu'il s'agit d'une option facultative pour certifier l'auteur.

## Mini-exercices (16/16)

- **Réussis (16)** : `pourquoi-git-1`, `pourquoi-git-2`, `config-git-1`, `config-git-2`, `premier-commit-1`, `premier-commit-2`, `historique-1`, `historique-2`, `annuler-1`, `annuler-2`, `reset-1`, `reset-2`, `gitignore-1`, `gitignore-2`, `tags-1`, `tags-2`.
- **Ratés (0)** : aucun.

## Ce que l'apprenante sait faire maintenant

Configurer Git sur son PC, créer un dépôt local, trier et enregistrer ses modifications par commits, inspecter l'historique et les différences, annuler proprement des erreurs (`restore`, `revert`, `reset`), exclure ses fichiers temporaires et secrets avec `.gitignore`, et marquer ses versions stables avec des tags.
