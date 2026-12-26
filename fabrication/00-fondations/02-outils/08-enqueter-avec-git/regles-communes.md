# Règles communes du chapitre 8 « Enquêter avec Git » (0.2)

Décidées par l'intégrateur le 26 décembre 2026. Elles reprennent les règles du chapitre 7
(`../07-les-branches/regles-communes.md`), issues des relectures de ce chapitre, et en ajoutent
trois propres à l'enquête dans l'historique (14 à 16). Chaque rédacteur les applique dès la
première version.

1. **Relevés dans un pseudo-terminal.** Chaque sortie montrée est relevée avec
   `script -q /dev/null <commande>` (macOS), pour avoir l'affichage du terminal d'Awa :
   décoration `(HEAD -> main)` de `git log`, ordre des lignes stdout et stderr, `ls` en colonnes.
   Couleurs coupées (`git -c color.ui=never …` ou `--no-color`), pas de pager (`git --no-pager …`),
   `\r` retirés du relevé.
2. **Preuve des relevés gardée.** Copie les transcriptions des relevés montrés dans
   `audits/releves/` de ta leçon (le scratchpad peut être effacé, et `traces/` n'est pas publié).
3. **Un dépôt d'essai neuf par leçon.** Chaque leçon commence par un court bloc qui crée son dépôt
   d'essai depuis le dossier personnel : `cd ~`, un nom propre à la leçon
   (`kara-<id-de-la-notion>`, par exemple `kara-blame`), `git init -b main`, puis les commits
   nécessaires. Ne suppose pas l'état des dépôts des chapitres 6 et 7.
4. **Identités Git** : Koffi Mensah <koffi@example.com> et Aïcha Diallo <aicha@example.com>.
   Dis sous un exemple que le nom, l'adresse, la date et les identifiants seront ceux d'Awa.
5. **Vocabulaire** : « non enregistré(e)s dans un commit », jamais « non enregistré » seul
   (pour Awa, « enregistrer » est aussi Ctrl+S) ; jamais « commiter » ou « commité ».
   « **branche** (*branch*) » est en catégorie B (glossaire), « **HEAD** » en A. Vérifie chaque
   terme en gras dans `docs/glossaire.md` ; propose les absents dans « Glossaire proposé ».
6. **Version de Git et langue** : pas de long avertissement dans la leçon. Le cadre du chapitre
   dira une fois que la formation installe Ubuntu 26.04 (Git 2.53), que les relevés sont faits
   avec Git 2.54, que les lignes `hint:` peuvent manquer ou changer, et que les messages sont en
   français si Ubuntu est réglé en français. Une demi-phrase de rappel suffit là où c'est utile.
7. **Accents** dans la prose et dans les messages de commit.
8. **Perte de travail** : ne dis pas « perdu pour toujours » quand Git peut encore le retrouver ;
   dis « n'est plus accessible par un nom de branche », et garde l'avertissement de prudence.
9. **Longueur** : 1 200 à 2 000 mots de prose.
10. **Journal** : parties Recherche, Plan, Rédaction, table des affirmations, « Glossaire
    proposé » ; plus tard « Corrections (relecture 1) — <date> », avec chaque correction refusée
    et sa preuve. Copie la version d'avant dans `brouillons/v1.mdx` avant toute correction.
11. **Dossier d'essai déjà présent** : ne propose jamais de le supprimer (`rm -r`). Dis de choisir
    un autre nom (`kara-<notion>-2`) et de le garder dans toute la suite.
12. **Commande qui efface** (`reset --hard`, `restore`, `clean`, `branch -D`, `stash drop`) : dis
    ce qui est effacé, et fais lancer `git status` avant.
13. **Chemins** : aucun chemin réel de la machine de relevé (`/Users/…`, `/private/tmp/…`) dans
    les fichiers gardés ; remplace-les par `/home/awa/…`.

## Propres au chapitre 8

14. **Un historique sur plusieurs jours.** Pour que dates, auteurs et filtres aient un sens, le
    dépôt de l'exemple principal peut être construit avec des dates fixées
    (`GIT_AUTHOR_DATE` et `GIT_COMMITTER_DATE`, fuseau `TZ=Africa/Lome`, soit `+0000`), entre
    le 1er et le 20 décembre 2026. Dis-le au journal. **Ne demande jamais à Awa de régler ces
    variables** : dans la leçon, présente cet historique comme celui du dépôt de Koffi et Aïcha,
    et préviens que chez elle, les dates seront celles du jour. Les mini-exercices doivent
    marcher sur un dépôt qu'Awa crée elle-même en quelques minutes (par exemple
    `--since="1 hour ago"` plutôt qu'une date de décembre).
15. **Hash courts dans la prose.** Dans les phrases, cite un commit par ses 7 premiers caractères
    (`a1b2c3d`), jamais par son empreinte complète : 40 caractères en code ne passent pas à la
    ligne sur un téléphone. L'empreinte complète reste permise dans un bloc de code.
16. **Enquêter sans accuser.** Quand la leçon montre qui a écrit une ligne ou quel commit a cassé
    quelque chose, le ton reste neutre : on cherche à comprendre et à réparer, pas un coupable.
    Une phrase suffit, là où c'est naturel (surtout dans `blame` et `bisect`).

17. **Documentation de la bonne version** (ajoutée le 26 décembre 2026 après la relecture de
    `blame`). La page `git-scm.com/docs/<commande>` décrit la **dernière** version de Git
    (2.98 en décembre 2026), pas celle d'Awa (2.53) ni celle des relevés (2.54). Pour tout
    comportement ou affichage précis, lis la page versionnée
    `git-scm.com/docs/<commande>/2.53.0` (ou la plus proche qui existe) avec `lire_page.py`,
    et cite-la. Si les deux pages diffèrent, la leçon suit 2.53 et le dit au journal.
    Exemple : jusqu'à Git 2.55, `git blame` affiche toujours 8 caractères de hash (une colonne
    réservée au `^`) ; la règle « 7, et 8 seulement avec un `^` » ne vaut qu'à partir de 2.56.

## Périmètres des leçons (à ne pas empiéter)

| Leçon | Contient | Ne contient pas (renvoie en une phrase) |
| --- | --- | --- |
| 8.1 `blame` | `git blame <fichier>`, lire ses colonnes (hash, auteur, date, numéro de ligne, `^` pour le commit de départ), `-L` pour une plage de lignes, `git show <hash>` pour ouvrir le commit trouvé, une option pour ignorer les changements d'espaces si la source la décrit | filtres de `git log` (8.4), recherche de texte dans tout le dépôt (8.5) |
| 8.2 `bisect` | le principe de la recherche par moitiés, `git bisect start`, `bad`, `good <commit>`, tester, répondre, `git bisect reset` ; `git bisect run` avec un petit script Python ou shell qui renvoie 0 ou 1 ; `skip` en une phrase | blame (8.1), reflog (8.3) |
| 8.3 `reflog` | ce que note le reflog (chaque déplacement de `HEAD` et des branches), `git reflog`, `HEAD@{n}`, retrouver un commit après `git reset --hard` ou après `git branch -D`, le remettre sous un nom (`git branch <nom> <hash>`) ; le reflog est local et ses entrées expirent (durées seulement si la source les donne) | `stash` (chapitre 7), filtres de `log` (8.4) |
| 8.4 `git-log-avance` | filtres de `git log` : `--author`, `--since`/`--until`, `--grep`, `-S` (et `-G` si utile), `-- <chemin>`, `--follow` ; `--stat` et `-p` ; un format personnalisé (`--pretty=format:` ou `--format`) ; `git show <commit>:<fichier>` pour lire un fichier tel qu'il était | `--oneline`, `-n`, `git show <hash>` et `--graph --all --decorate` sont déjà enseignés (chapitres 6 et 7) : rappelle-les en une phrase, n'y reviens pas |
| 8.5 `git-grep` | `git grep <motif>`, options `-n`, `-i`, `-c`, `-l`, `-w`, limiter à des fichiers (`-- '*.md'`), chercher dans un commit ou un tag passé (`git grep <motif> <commit>`), différence avec `grep -r` (déjà vu au chapitre 2) : fichiers suivis seulement, `.git` ignoré | `log -S` (8.4), `blame` (8.1) |
