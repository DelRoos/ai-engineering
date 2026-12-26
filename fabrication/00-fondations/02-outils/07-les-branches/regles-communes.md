# Règles communes du chapitre 7 « Les branches » (0.2)

Décidées par l'intégrateur le 25 décembre 2026, à partir des relectures expert des leçons écrites
en parallèle. Chaque rédacteur les applique en corrigeant sa leçon.

1. **Relevés dans un pseudo-terminal.** Chaque sortie montrée est relevée avec
   `script -q /dev/null <commande>` (macOS), pour avoir l'affichage du terminal d'Awa :
   décoration `(HEAD -> main)` de `git log`, ordre des lignes stdout et stderr, `ls` en colonnes.
   Couleurs coupées (`git -c color.ui=never …` ou `--no-color`), pas de pager (`git --no-pager …`),
   `\r` retirés du relevé.
2. **Preuve des relevés gardée.** Copie les transcriptions des relevés montrés dans
   `audits/releves/` de ta leçon (le scratchpad peut être effacé, et `traces/` n'est pas publié).
3. **Un dépôt d'essai neuf par leçon.** Ne suppose pas l'état du dépôt laissé par le chapitre 6
   (il a 3 commits et deux tags). Chaque leçon commence par un court bloc qui crée son dépôt
   d'essai depuis le dossier personnel : `cd ~`, un nom propre à la leçon
   (`kara-<id-de-la-notion>`, par exemple `kara-fusionner`), `git init -b main`, puis les
   2 ou 3 commits nécessaires. Dis quoi faire si le dossier existe déjà.
4. **Identités Git** : Koffi Mensah <koffi@example.com> et Aïcha Diallo <aicha@example.com>
   (celles du chapitre 6). Dis sous un exemple que le nom, l'adresse, la date et les
   identifiants seront ceux d'Awa.
5. **Vocabulaire** : « non enregistré(e)s dans un commit », jamais « non enregistré » seul
   (pour Awa, « enregistrer » est aussi Ctrl+S) ; jamais « commiter » ou « commité ».
   « **branche** (*branch*) » est en catégorie B (glossaire), « **HEAD** » en A.
6. **Version de Git et langue** : pas de long avertissement dans la leçon. Le cadre du chapitre
   dira une fois que la formation installe Ubuntu 26.04 (Git 2.53), que les relevés sont faits
   avec Git 2.54, que les lignes `hint:` peuvent manquer ou changer selon la version, et que
   les messages sont en français si Ubuntu est réglé en français. Une demi-phrase de rappel
   suffit là où c'est utile.
7. **Accents** dans la prose et dans les messages de commit (refais les relevés concernés).
8. **Perte de travail** : ne dis pas « perdu pour toujours » quand Git affiche encore un hash
   qui permet de rattraper l'erreur ; dis « n'est plus accessible par un nom de branche »,
   et garde l'avertissement de prudence.
9. **Longueur** : 1 200 à 2 000 mots de prose. Compense chaque ajout par une coupe ; si c'est
   impossible sans perdre le mécanisme, dis-le dans ton rapport.
10. **Journal** : partie « Corrections (relecture 1) — 2026-12-25 » avec la liste des changements,
    et chaque correction refusée avec sa preuve (page lue ou relevé). Copie la version d'avant
    dans `brouillons/v1.mdx`.


## Ajout après le pilote (25 décembre 2026)

11. **Dossier d'essai déjà présent** : ne propose jamais de le supprimer (`rm -r`). Dis de choisir un autre nom (`kara-<notion>-2`) et de le garder dans toute la suite.
12. **Commande qui efface** (`reset --hard`, `restore`, `clean`, `branch -D`, `stash drop`) : dis ce qui est effacé, et fais lancer `git status` avant.
13. **Chemins** : aucun chemin réel de la machine de relevé (`/Users/…`, `/private/tmp/…`) dans les fichiers gardés ; remplace-les par `/home/awa/…`.
