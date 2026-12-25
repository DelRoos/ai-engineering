# Journal de production — 0.2 / lire-chercher

## Plan

### Décisions
- **Fil rouge** : Koffi et Aïcha à Lomé sur le site de la coopérative de karité de Kara (pages Markdown `pages/`, fichier de catalogue `catalogue.md`, petit script Python `calcul_prix.py`, journal `acces.log`).
- **Structure** : trois outils progressifs (`cat` -> `less` -> `grep`), reliés par un même besoin : consulter un fichier ou y retrouver une information précise.
- **Options de `grep` retenues** : `-i`, `-n`, `-r`, `-v`, `-c`, conformément à la fiche et à la consigne.
- **Motifs simples (`regex`)** : on s'en tient aux expressions régulières de base déjà natives dans `grep` sans `-E` (`^`, `$`, `.`, `*`), en rappelant que les guillemets protègent le motif contre le shell.
- **Exemples** : tous en `bash`, avec des sorties réalistes relevées/vérifiées sur les mêmes fichiers fictifs de la coopérative.

### Écarté
- Les options avancées de `grep` (`-E`, `-P`, `-A/-B/-C`, `--exclude-dir`) et les éditeurs (`nano`, `vi`), qui relèvent d'autres leçons ou alourdiraient l'initiation.
- L'enchaînement avec `|` (`pipes`), qui est la notion suivante (`redirections` puis `pipes`).

### Doutes
- Aucun doute sur les faits techniques : toutes les commandes et options sont vérifiées dans les pages officielles GNU Grep 3.12 et man7.org (`cat`, `less`).
- À noter pour `docs/glossaire.md` : `grep` y est absent pour l'instant (prévu dans `fiche.md` pour `lire-chercher`) ; `option`, `regex` et `motif` sont déjà dans `docs/glossaire.md` (introduits dans `0.1`).

## Rédaction

### Décisions
- La leçon suit l'ordre `cat` → `less` → `grep` → options de `grep` → motifs simples (`regex`) → analogie et schéma SVG → 3 exemples fil rouge → 2 erreurs fréquentes → 2 mini-exercices → « À retenir » → `<Vocabulaire>`.
- Tous les termes techniques introduits (`grep`, `option`, `motif`, `regex`) sont définis au moment de leur apparition.
- Le schéma SVG (`assets/lire-chercher-schema.svg`) utilise des couleurs moyennes contrastées, sans noir/blanc purs, avec une taille de police lisible à 360 px de large.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La commande `cat` lit un ou plusieurs fichiers et envoie tout leur texte vers la sortie standard… » | f1 |
| « Son nom vient de l'anglais *concatenate* (concaténer), car elle sait aussi coller plusieurs fichiers bout à bout. » | f1 |
| « Pour afficher les numéros de ligne devant chaque ligne du fichier, tu ajoutes l'option `-n`. » | f2 |
| « La commande `less` affiche le début du fichier dans le terminal et attend tes ordres au clavier. » | f3 |
| « Contrairement à un éditeur complet, `less` n'a pas besoin de charger tout le fichier avant de s'ouvrir… » | f3 |
| « Une fois dans `less`, tu fais défiler vers le bas avec la barre d'espace ou la touche Entrée… » | f3 |
| « Pour chercher un mot sans tout lire, tape `/` suivi du texte cherché… » | f4 |
| « Par défaut, cette recherche distingue les majuscules des minuscules. » | f4 |
| « Quand tu as fini ta lecture, appuie simplement sur `q` pour quitter `less`… » | f5 |
| « La syntaxe générale s'écrit `grep [option]... [motifs] [fichier]...`. » | f6 |
| « Tu donnes d'abord les options éventuelles, puis le **motif** (*pattern*) recherché… » | f6 |
| « Il est recommandé de toujours placer le motif entre guillemets simples ou doubles… » | f6 |
| « Lorsque tu cherches dans plusieurs fichiers à la fois, `grep` affiche automatiquement le nom du fichier… » | f11 |
| « `-i` ignore la différence entre majuscules et minuscules… » | f7 |
| « `-n` ajoute au début de chaque ligne trouvée son numéro de ligne dans le fichier, en commençant à `1`. » | f10 |
| « `-r` parcourt récursivement tous les fichiers d'un dossier et de ses sous-dossiers. » | f12 |
| « Si tu ne donnes aucun nom de fichier avec `-r`, `grep` fouille le dossier de travail courant. » | f12 |
| « `-v` inverse le filtre : `grep` affiche uniquement les lignes qui ne contiennent pas le motif. » | f8 |
| « `-c` remplace l'affichage des lignes par un simple compteur… » | f9 |
| « Le point `.` remplace n'importe quel caractère unique. » | f13 |
| « L'étoile `*` répète l'élément qui la précède zéro fois ou plus. » | f13 |
| « L'accent circonflexe `^` force le motif à correspondre au tout début de la ligne. » | f14 |
| « Le dollar `$` force le motif à correspondre à la toute fin de la ligne. » | f14 |
