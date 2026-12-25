# Journal de production — 0.2 / `awk`

## Plan

- **Décisions** :
  - Rester strictement sur les notions prévues dans le programme : modèle `motif { action }`, `$0`, `$1`..`$3`, `NR`, `NF`, `$NF`, `-F`, filtre `$3 > 5000` (avec `NR > 1` pour sauter l'en-tête), agrégation `{ s += $3 } END { print s }` sur des ventes en FCFA.
  - Garder le fil rouge de la coopérative de karité de Kara (Koffi et Aïcha à Lomé) avec deux fichiers simples : `ventes.txt` (espaces) puis `ventes.csv` (points-virgules).
  - Illustrer deux erreurs classiques vérifiées en réel : l'oubli de `-F';'` (ou les guillemets doubles en bash) et l'oubli de `NR > 1` sur un filtre numérique (où la comparaison lexicographique d'une chaîne d'en-tête avec `5000` renvoie vrai).
- **Écarté** :
  - Les tableaux associatifs, `printf`, les fonctions intégrées et les scripts `awk -f` multi-lignes (hors périmètre de cette première leçon d'initiation).
- **Doutes** :
  - Aucun : tous les comportements et sorties ont été vérifiés directement sous Git Bash (`mawk`/GNU `awk` compatibles POSIX) le 23 décembre 2026.

## Rédaction

- **Décisions** :
  - Analogie du comptable à l'entrepôt de Kara qui lit le registre ligne par ligne avec sa calculatrice et annonce le total en bas de page (`END`).
  - Schéma SVG simple en 5 étapes verticales + boucle de lecture, couleurs contrastées lisibles sur fond clair et sombre.
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La commande `awk` lit un fichier passé en argument… » | f1 |
| « Elle avance ligne par ligne, du début jusqu'à la fin… » | f2 |
| « Par défaut, une ligne correspond à un enregistrement… » | f2 |
| « Un programme `awk` s'écrit comme une suite de règles… » | f1 |
| « On entoure ce programme d'apostrophes `'...'` dans le terminal… » | f1 |
| « Pour chaque ligne lue, `awk` vérifie si le `motif` est vrai… » | f2 |
| « Si tu ne mets aucun `motif`, `awk` considère la règle vraie… » | f3 |
| « Dès qu'`awk` lit une ligne, il place la ligne entière dans `$0`… » | f6 |
| « En même temps, il découpe cette ligne en morceaux appelés champs… » | f4, f5 |
| « `NR` (*Number of Records*) contient le numéro de la ligne… » | f8 |
| « `NF` (*Number of Fields*) contient le nombre de champs… » | f7 |
| « Par défaut, `awk` découpe sur toute suite d'espaces ou de tabulations… » | f4 |
| « Pour changer ce séparateur de champs, utilise l'option `-F`… » | f9 |
| « Tu n'as pas besoin de déclarer une variable avant de t'en servir… » | f10 |
| « Lorsqu'elle sert dans un calcul pour la première fois… » | f10, f12 |
| « Un bloc `BEGIN` s'exécute une seule fois avant la lecture… » | f11 |
| « À l'inverse, un bloc `END` s'exécute une seule fois après… » | f11 |
| « Enfin, la commande `print` affiche les expressions demandées… » | f13 |
| « Quand `awk` compare une chaîne et un nombre… » | f13 / man-mawk |
