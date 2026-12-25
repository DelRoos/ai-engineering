# Relecture élève (Awa) — Chapitre 1 : Le terminal

Date : 2026-12-18  
Fichier relu : `00-fondations/02-outils/cours/01-le-terminal.mdx`

## Constats par gravité

### Bloquant
Aucun blocage bloquant la compréhension ou la réalisation des exercices : les explications sont progressives, tout fonctionne hors ligne sous WSL sans téléchargement ni compte externe, et les exemples sont clairs et ancrés dans un projet concret.

### Gênant
- [gênant] `01-le-terminal.mdx:80, 286, 519, 745, 984, 1196, 1397` — Les 7 schémas pointent vers `./assets/<nom>.svg`, alors que le dossier `assets/` est un niveau plus haut (`00-fondations/02-outils/assets/`).  
  → *Décision* : conservé en `./assets/<nom>.svg` car c'est le contrat de `docs/format-contenu.md` § 3 et de `plateforme/scripts/copier-assets.mjs` (vérifié sur `0.1`).
- [gênant] `01-le-terminal.mdx:88` — `path absolu` est utilisé sans être défini (contrairement à `path relatif` défini plus haut).  
  → *Corrigé* : ajout de `(le chemin complet depuis \`/\`)`.
- [gênant] `01-le-terminal.mdx:1485` — La phrase sur le code de retour et `pipefail` introduit deux notions non enseignées dans l'encadré `<Erreur>`.  
  → *Corrigé* : remarque retirée pour rester au niveau du chapitre.

### Confort
- [confort] `01-le-terminal.mdx:538` — « configurations système (locales) » prête à confusion avec l'adjectif « locales ».  
  → *Corrigé* : remplacé par « paramètres de langue du système (*locales*) ».
- [confort] `01-le-terminal.mdx:941` — « sortie standard » est utilisé dans la leçon 5 avant d'être expliqué dans la leçon 6.  
  → *Corrigé* : ajout de « (vue en détail à la leçon suivante) ».
- [confort] `01-le-terminal.mdx:943` — Le mot **option** est redéfini comme s'il était nouveau alors qu'il a déjà été défini à la leçon 2.  
  → *Corrigé* : allégé en un simple rappel.
- [confort] `01-le-terminal.mdx:1163` — Le titre de synthèse de la leçon 5 est `### À retenir` (niveau 3) alors que les 6 autres leçons utilisent `#### À retenir` (niveau 4).  
  → *Corrigé* : uniformisé sur `#### À retenir`.
- [confort] `01-le-terminal.mdx:1379` — La leçon 7 réexplique entièrement `stdin`, `stdout` et `stderr` juste après la leçon 6.  
  → *Corrigé* : raccourci en un rappel d'une phrase.
- [confort] `01-le-terminal.mdx:1387` — Les termes « sous-shell » et « processus séparé » ne sont pas expliqués.  
  → *Corrigé* : reformulé en « lance chaque commande du pipeline séparément, en parallèle ».
- [confort] `01-le-terminal.mdx:1430` — Le commentaire parle « des quatre fichiers de `pages/` », alors que l'exemple n'a pas listé le contenu de `pages/` auparavant.  
  → *Corrigé* : « quatre » retiré.
- [confort] `01-le-terminal.mdx:1537-1598` — La section `## Erreurs fréquentes` en fin de chapitre reprend 6 erreurs déjà vues dans les leçons (utile comme mémo, mais un peu répétitif à la lecture continue).

## Bilan des mini-exercices (14 / 14 réussis)
Tous réalisés avant de lire les solutions :
- `se-reperer-1`, `se-reperer-2` : réussis
- `gerer-fichiers-1`, `gerer-fichiers-2` : réussis
- `jokers-1`, `jokers-2` : réussis
- `trouver-fichiers-1`, `trouver-fichiers-2` : réussis
- `lire-chercher-1`, `lire-chercher-2` : réussis
- `redirections-1`, `redirections-2` : réussis
- `pipes-1`, `pipes-2` : réussis

## Ce que l'apprenante sait faire
Se déplacer vite dans les dossiers sous WSL, créer/copier/déplacer/supprimer des fichiers sans accident, cibler plusieurs fichiers avec des jokers ou `find`, lire et filtrer leur contenu avec `cat`, `less` et `grep`, puis rediriger ou enchaîner leurs flux avec `>`, `2>`, `/dev/null`, `|` et `tee`.
