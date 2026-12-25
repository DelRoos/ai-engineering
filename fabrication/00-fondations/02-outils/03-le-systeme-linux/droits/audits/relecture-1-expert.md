# Relecture expert (passe 1) — `0.2/droits`

### Anomalies relevées (par gravité)

- [majeur] `lecon.mdx:127-144` — Incohérence entre le texte de l'Exemple 2 et les commandes/sorties, plus une commande redondante — La ligne 127 annonce « Koffi vérifie les droits du fichier `config.env` et du dossier `scripts/` », alors que les commandes (`lecon.mdx:130-134`) et la sortie (`lecon.mdx:140-143`) portent sur `config.env` et `deploy.sh` (aucun dossier `scripts/` n'apparaît). De plus, `chmod go-w config.env` (`lecon.mdx:131`) suivi immédiatement de `chmod 644 config.env` (`lecon.mdx:132`) sur un fichier en `-rw-rw-rw-` (`lecon.mdx:140`) est redondant sans explication (`go-w` produit déjà `644`). — Remplacer « du dossier `scripts/` » par « du script `deploy.sh` » à la ligne 127, et soit supprimer `chmod 644 config.env` (ou `chmod go-w config.env`), soit expliquer que les deux commandes donnent ici le même résultat.

- [majeur] `lecon.mdx:39` — Comportements de `x` et `r` sur un dossier non sourcés — Le paragraphe affirme que sans `x` sur un dossier on ne peut pas ouvrir un fichier connu dedans même avec `r` sur ce fichier, et qu'avec `x` sans `r` on peut ouvrir un fichier connu mais pas faire `ls`, sans aucun renvoi `[^...]` (`docs/guide-pedagogique.md` § 4.1). — Ajouter un renvoi vers une source officielle vérifiée (par ex. `gnu-mode-structure` ou documentation POSIX/Linux des permissions de répertoire) et l'extraire dans `sources.yaml`.

- [majeur] `lecon.mdx:43` — Règle de priorité d'évaluation des droits (`u` puis `g` puis `o`) non sourcée — Le paragraphe décrit l'ordre de vérification par le noyau (propriétaire d'abord, sinon groupe, sinon autres), fait technique vérifiable absent de `sources.yaml` et sans renvoi `[^...]`. — Sourcer cette règle depuis une documentation officielle (ex. `man 2 open` / `path_resolution(7)` / documentation GNU/POSIX) dans `sources.yaml` et ajouter le renvoi.

- [majeur] `lecon.mdx:49` — Règle « Seul le propriétaire du fichier ou le superutilisateur (`root`) peut changer ses droits » non sourcée — Fait vérifiable sans renvoi `[^...]` et absent de `sources.yaml`. — Sourcer depuis `man-chmod` (ou `chmod(2)`) dans `sources.yaml` et ajouter le renvoi.

- [majeur] `lecon.mdx:88` — Règle « Seul le superutilisateur (`root`, via `sudo`) peut transférer un fichier à un autre utilisateur » non sourcée — Fait vérifiable sans renvoi `[^...]` et absent de `sources.yaml`. — Sourcer depuis `gnu-chown` (ou `chown(2)`) dans `sources.yaml` et ajouter le renvoi.

- [mineur] `lecon.mdx:1-247` — Longueur de la notion légèrement supérieure au plafond de 2 000 mots — Le corps de `<Notion>` compte environ 2 032 mots hors blocs de code et notes de sources (`docs/guide-pedagogique.md` § 2 fixe une cible de 1 200 à 2 000 mots). — Alléger légèrement quelques formulations redondantes (par ex. dans l'analogie ou l'Exemple 2) pour repasser sous 2 000 mots.

- [mineur] `lecon.mdx:15` — Imprécision mineure sur les « dix caractères » de `ls -l` — En présence d'ACL (`+`) ou de contexte SELinux (`.`), `ls -l` affiche un 11e caractère ; de plus, `gnu-ls` mentionne le type et les bits de mode sans fixer le nombre 10. — Acceptable en 0.2, ou préciser « dix caractères dans le cas standard ».

- [mineur] `lecon.mdx:63,94,185,224,230,241-243` — Phrases dépassant légèrement 20 mots (`docs/guide-pedagogique.md` § 2) — Ces phrases comptent entre 21 et 27 mots (principalement dans `<Solution>` et `À retenir`). — Scinder les phrases de plus de 20 mots en deux phrases courtes.

- [mineur] `lecon.mdx:255` — Prononciation dans `<Vocabulaire>` — La ligne `droits` indique la prononciation `« peur-mi-cheunz »`, qui correspond au terme anglais *permissions* de la colonne « Se dit aussi » plutôt qu'au terme français de la colonne 1. — Préciser `« peur-mi-cheunz » (*permissions*)` ou laisser `—` pour le mot français.

### Conformité vérifiée (sans défaut)
- `outils/production/sources.py` : 0 bloquant, 0 alerte.
- `assets/droits-schema.svg` : schéma exact, contrasté, lisible sur écran 360 px (taille de texte >= 14 px après mise à l'échelle), `aria-label` conforme.
- Sécurité, licences (GPL-3.0-or-later / FDL-1.3-or-later, texte reformulé), syntaxe MDX, ancrage local (Lomé, Kara, Aïcha, Koffi), tutoiement et palier d'anglais étape 0 conformes.
- Les 3 termes en gras absents du glossaire (`droits`, `chmod`, `chown`) sont notés comme volontairement hors glossaire à ce stade.

### Faits non vérifiés
- Exécution réelle des commandes `bash` des Exemples 1, 2 et 3 sous Ubuntu 24.04 (les sorties ont été vérifiées par lecture et conformité à GNU Coreutils, mais non exécutées dans un shell Ubuntu 24.04 depuis cet environnement Windows).
- Les 4 faits non sourcés signalés ci-dessus (`lecon.mdx:39`, `43`, `49`, `88`), dont les citations primaires ne figurent pas dans `sources.yaml`.
