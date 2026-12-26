# Journal de production — `0.2/pourquoi-git`

## Plan

- **Décisions** :
  - Ancrage sur Koffi et Aïcha à Lomé construisant le site de la coopérative de karité de Kara, avec l'incident d'écrasement de `index.md` à cause des dossiers dupliqués (`site_v1`, `site_v2`, `site_v2_final`).
  - Rappel explicite des notions vues dans `vscode-git` (`staging area`, `untracked`) pour relier l'interface déjà vue à la mécanique interne de Git.
  - Exemples en bash exécutés dans Git Bash dans un dossier temporaire, montrant un historique horodaté avec `git log` et la présence locale de `.git` avec l'empreinte SHA-1 de 40 caractères.
- **Écarté** :
  - L'explication détaillée de `git init`, `git add` et `git commit`, qui appartient à la leçon `premier-commit`, ainsi que `git config` (`config-git`). On les mentionne uniquement dans les exemples pour observer le résultat dans l'historique.
- **Doutes** :
  - Aucun doute technique ; tous les faits s'appuient sur Pro Git (chapitres 1.1 et 1.3) et sur les sorties réelles relevées le 23 décembre 2026.

## Rédaction

- **Décisions** :
  - Analogie de l'album photo de l'atelier de la coopérative à Kara, avec sa limite explicite (taille des tirages papier et comparaison manuelle vs liens internes et calcul instantané des différences dans Git).
  - Schéma SVG en deux parties : flux d'instantanés avec liens vers les fichiers inchangés en haut, copie complète du dépôt sur les deux PC en bas.
- **Écarté** :
  - Détails sur les branches et la résolution de conflits (réservés au chapitre 7).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Recopier un dossier entier avant chaque changement semble simple… » | f2 |
| « Pourtant, cette habitude est la moins fiable… » | f2 |
| « On oublie vite dans quel dossier on est en train de travailler… » | f2 |
| « On finit par éditer `site_v2` en pensant modifier `site_v2_final`… » | f2 |
| « À chaque étape importante, l'outil enregistre l'état du projet… » | f1 |
| « **Un historique horodaté :** tu sais exactement qui a modifié… » | f1 |
| « **Un retour arrière sûr :** si une modification casse le site… » | f1 |
| « Un seul serveur central conservait tout l'historique du projet. » | f3 |
| « Si le serveur tombe en panne ou si ta connexion mobile coupe… » | f3 |
| « Pire encore : si le disque du serveur lâche sans sauvegarde… » | f3 |
| « Git suit un autre modèle : c'est un **DVCS**… » | f4 |
| « Chacun reçoit une copie complète de tout l'historique. » | f4 |
| « **Travail hors connexion :** presque toutes les opérations de Git sont locales… » | f7 |
| « **Vitesse :** lire l'historique sur ton propre disque est quasi instantané… » | f7 |
| « **Sécurité :** si le serveur distant disparaît… » | f4 |
| « La plupart des autres systèmes stockent l'historique comme une liste… » | f5 |
| « À chaque **commit** (…), Git prend un **instantané** (*snapshot*)… » | f5, f6 |
| « Si un fichier n'a pas changé entre deux commits, Git ne le recopie pas. » | f6 |
| « Il enregistre simplement un lien vers la version déjà stockée… » | f6 |
| « De plus, Git vérifie l'intégrité de chaque donnée avec une **somme de contrôle**… » | f8 |
| « Dans Git, cette signature est une empreinte SHA-1 de 40 caractères… » | f9 |
| « Grâce à elle, personne ne peut altérer un fichier ou son historique… » | f8 |
| « Et comme presque toutes les actions de Git se contentent d'ajouter… » | f10 |
| « Enfin, pour passer de tes brouillons à un instantané enregistré, Git s'appuie sur trois espaces… » | f11 |

## Correction après le test visuel — 2026-12-26

- `visuel.py 0.2 --chapitre 6` : bloquant `defilement-horizontal` sur téléphone. L'empreinte complète, citée en code dans une phrase entre parenthèses, est un bloc de 42 caractères qui ne passe pas à la ligne.
- Correction : la phrase renvoie à la ligne `commit` de la sortie juste au-dessus, qui montre déjà l'empreinte entière. Même correction dans `cours/06-git-sur-ton-pc.mdx`.
