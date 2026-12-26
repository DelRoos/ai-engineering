# Relecture expert (étape 8) — `0.2/git-grep` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes : 615e864525366c12.txt (git-grep), ac695b55e830c17f.txt (Pro Git, Recherche), 88f1fb2f3ba59882.txt (gitglossary : pathspec, tree-ish, commit object), da156786b90eb783.txt (GNU grep, File and Directory Selection), b35d1f77ce26cd5f.txt (git-config, `core.pager`, lu le 23 décembre 2026 par une autre leçon).

## Contrôles relancés par le relecteur

- `contenu.py` sur la leçon seule : 16 bloquants, tous sur le front matter et les sections du cadre (`Objectifs`, `Prerequis`, `Pourquoi`, `Resume`), attendus pour une leçon isolée ; 1 alerte (2 `<Erreur>`, 3 attendues : voir mineur 1).
- `sources.py` : 0 bloquant, 16 alertes (prix inventés du fil rouge, dates de relevé) : rien à corriger.
- Tous les relevés rejoués avec Git 2.54.0 dans un dossier temporaire, avec `run.sh` et les fichiers `commandes-*.txt` du dossier `audits/releves/`, sous `script -q /dev/null`, `LANG=C` : dépôt, exemples 1 à 3, comparaison `grep -rn`, les deux `<Erreur>`, `fatal: not a git repository`, mini-exercices 1 et 2. Sorties identiques au caractère près, hash compris (dates fixées).
- Les deux constats sans source rejoués : le pager est bien appelé (pager témoin `sed`) ; depuis `pages/`, `git grep -n 800` ne renvoie que `accueil.md:2:…` (chemin relatif au sous-dossier), et `-- '*.md'` ou `v1.0` y restent aussi limités à `pages/` (`v1.0:accueil.md:2:…`).
- Schéma rendu à 360 px avec `rsvg-convert` : juste, lisible (texte à 14 px), accordé au texte alternatif et au texte (groupes 1 à 4, trois commandes) ; les traits différents portent le sens sans la couleur.
- Périmètre : ni `log -S`, ni `git show <commit>:<fichier>`, ni `blame` ; rien n'empiète sur 8.1 ou 8.4.

## Points à trancher signalés par le rédacteur

- **« last updated in 2.98.0 (2026-12-21) »** : cohérent. Git 2.98 existe bien, publié le 21 décembre 2026 comme étape vers Git 3.0 (Phoronix, « Git 2.98 Released In Closing In On Git 3.0 », https://www.phoronix.com/news/Git-2.98-Released, vérifié le 26 décembre 2026). La leçon ne s'appuie sur aucune nouveauté de 2.98 : les neuf phrases citées (f2, f5 à f10, f13, f16, f17, f21, f22, f26 et `--full-name`) se trouvent mot pour mot dans la page versionnée https://git-scm.com/docs/git-grep/2.45.0 (téléchargée le 26 décembre 2026), valable de 2.45.1 à 2.54.1 selon l'historique de la page. Elles valent donc pour Git 2.53 (Ubuntu 26.04, paquet `1:2.53.0-1ubuntu1`, https://packages.ubuntu.com/ja/resolute/git, vérifié le 26 décembre 2026) et 2.54 (relevés). Seul le journal est à corriger (mineur 12).
- **Pager** : juste, rejoué. Mais la condition « si la sortie dépasse l'écran » ne sort pas du relevé (le pager témoin reçoit aussi une sortie de 3 lignes) : elle vient de `LESS=FRX`, documenté dans git-config. Voir important 2.
- **Sous-dossier** : juste, rejoué. La documentation ne le dit pas en toutes lettres (gitglossary : « See the documentation of each command for whether paths are relative to the current directory or toplevel » ; git-grep, `--full-name` : « When run from a subdirectory, the command usually outputs paths relative to the current directory »). Garder « constaté » ; préciser le libellé (mineur 2).
- **`grep -rn` relevé avec le grep BSD** : acceptable. Le format `./fichier:numéro:texte` est le même avec GNU grep quand on donne `.`. Deux écarts possibles chez Awa, tous deux couverts si la leçon nuance son décompte (important 3) : l'ordre des fichiers (GNU grep suit l'ordre du répertoire, déjà annoncé) ; une ligne `grep: ./.git/…: binary file matches` (GNU grep ≥ 3.5, sur stderr) si un fichier binaire de `.git/` (`index`, objets compressés) contient « 800 » par hasard. Les modèles de hooks de Git ne contiennent pas « 800 » (vérifié : `grep -rn 800` sur le dossier `templates/` de Git 2.54, aucun résultat). Non relevé avec GNU grep : la machine n'en a pas.
- **`pathspec`** : à ajouter au glossaire, catégorie A, « le ». Prononciation « pass-spèk » cohérente avec `path` (« pass », glossaire l. 36). Définition à corriger (mineur 9).

## Bloquant

Aucun.

## Important

1. **lecon.mdx:131** — Texte actuel : « `catalogue.md` n'apparaît pas : son commit l'a déjà corrigé. » La raison donnée contredit le mécanisme que la leçon vient d'enseigner (l. 62 et 66) : sans version, `git grep` lit le fichier sur le disque, pas le dernier commit. Awa peut en conclure que `git grep` lit les commits. Correction : « `catalogue.md` n'apparaît pas : Aïcha l'a déjà corrigé, il dit 900 FCFA. » Preuve : doc git-grep f2 (« tracked files in the work tree ») ; relevé du mini-exercice 1 (`mini.txt` : une correction sans commit disparaît aussi de la sortie).

2. **lecon.mdx:86** — Texte actuel : « Si la sortie dépasse l'écran, Git l'affiche page par page, comme `git log`. Tape alors `q` pour sortir (constaté le 26 décembre 2026). » Le fait est juste, mais le relevé (`constats-pager-sous-dossier.txt`, point 1) montre seulement que Git appelle le pager ; il ne montre pas que le pager ne s'arrête que si la sortie dépasse l'écran (le témoin reçoit une sortie de 3 lignes). Ce mécanisme est documenté : git-config, `core.pager` (b35d1f77ce26cd5f.txt, l. 3901-3909) : « When the LESS environment variable is unset, Git sets it to FRX » (`F` : `less` quitte seul si tout tient sur un écran). Correction : garder la phrase et poser un renvoi vers la page git-config (déjà lue, à ajouter à `sources.yaml` avec sa citation exacte), ou écrire « Comme pour `git log`, Git passe par le pager » (constaté) sans la condition. Le « Tape alors `q` » reste juste.

3. **lecon.mdx:150** — Texte actuel : « Cinq lignes de plus. […] Les trois lignes de `.git/` contiennent le message du dernier commit. Chez toi, elles porteront ton nom, et des identifiants différents. » Le décompte est promis ferme, alors que le journal (Plan, Doutes) note qu'un hash ou un horodatage d'Awa peut contenir « 800 » par hasard : `.git/refs/heads/main`, `.git/refs/tags/v1.0`, la ligne 1 de `.git/logs/HEAD` (deux hash et une date en secondes), ou un fichier binaire de `.git/` avec GNU grep. Doute caché (consignes/redaction.md, défaut 4). Correction : « Au moins cinq lignes de plus. […] Chez toi, elles porteront ton nom et d'autres identifiants ; une ligne de plus peut sortir de `.git/` si un identifiant ou une date contient 800 par hasard. »

4. **lecon.mdx:219-227** — Texte actuel : symptôme « Elle tape `git grep -n "écoles"`, et rien ne s'affiche », puis correction `git grep --untracked -n 800`. La correction ne rejoue pas la recherche du symptôme : Awa attend la même commande avec `--untracked`. Correction : `git grep --untracked -n "écoles"`, sortie `notes.md:1:Idée : savon à 800 FCFA pour les écoles ?` (à relever) ; garder éventuellement la commande avec `800` en second, pour montrer que `ventes.log` reste exclu. Preuve : texte des lignes 219 et 226 ; f21.

5. **lecon.mdx:288** — Texte actuel : « Il veut la liste des pages Markdown de la version `v1.0` qui contiennent le mot « savon ». » Dans ce dépôt, il existe un dossier `pages/`. « Pages Markdown » se lit aussi « les fichiers du dossier `pages/` » : `git grep -l -i -w savon v1.0 -- pages/` (sortie : `v1.0:pages/accueil.md` seul) devient une deuxième réponse défendable, que la solution déclare fausse. Défaut 18 de consignes/redaction.md. Correction : « la liste des fichiers Markdown (`.md`) de tout le dépôt, dans la version `v1.0`, … ». Même mot à reprendre l. 90 (« seulement dans les pages Markdown ») : « seulement dans les fichiers Markdown ».

## Mineur

1. **lecon.mdx:86** — « Lance aussi `git grep` depuis le dossier du dépôt » : `pages/` est aussi dans le dossier du dépôt. Correction : « depuis le dossier principal du dépôt (`kara-git-grep`) ». Ajouter que les chemins s'affichent alors sans `pages/` (`accueil.md:2:…`, relevé point 2). Option : en faire la troisième `<Erreur>` (symptôme : `prix.py` manque ; cause ; correction : `cd ..`), ce qui lève l'alerte de `contenu.py` (2 `<Erreur>`, 3 attendues) et donne un verdict au cas.

2. **lecon.mdx:84** — « Le motif doit commencer […] après un caractère qui ne fait pas partie d'un mot. » Pour `git grep -w`, une lettre accentuée ne fait pas partie d'un mot : `git grep -w karit` trouve « karité » (constaté le 26 décembre 2026, Git 2.54.0, identique avec `LANG=C`, `C.UTF-8` et `fr_FR.UTF-8`). Pour Awa, qui écrit en français, « é » fait partie du mot. Correction : une demi-phrase : « Attention : pour Git, une lettre accentuée (é, à) compte comme un séparateur. » (constat, sans renvoi).

3. **lecon.mdx:62** — « Une modification enregistrée avec Ctrl+S compte donc, même sans commit » : le relevé du mini-exercice 1 montre aussi qu'il ne faut pas de `git add` (` M pages/accueil.md`). Correction : « même sans `git add` ni commit ».

4. **lecon.mdx:58** — « Un fichier suivi est un fichier que Git connaît : déjà ajouté avec `git add`, ou présent dans un commit. » Un fichier retiré par `git rm` reste présent dans les anciens commits sans être suivi. Correction : « présent dans le dernier commit ». (Même imprécision dans docs/glossaire.md:226, à signaler à l'intégrateur.)

5. **lecon.mdx:108** — « Git répond `fatal: not a git repository` » : le message complet est `fatal: not a git repository (or any of the parent directories): .git` (`ex.txt`, HORS). Correction : citer le message entier ou « un message qui commence par… », et ajouter la demi-phrase de la règle commune 6 (« en français si ton Ubuntu est réglé en français »).

6. **lecon.mdx:46** — L'avertissement « Si le dossier `kara-git-grep` existe déjà, choisis un autre nom » vient après le bloc, qu'Awa aura déjà lancé : `git init` sur un dépôt existant le réinitialise (`Reinitialized existing Git repository`) et les commits s'ajoutent à l'ancien historique. Correction : placer cette phrase avant le bloc de la ligne 11.

7. **lecon.mdx:94** — « Sans eux, le shell développe `*.md` lui-même » : si le dossier courant n'a aucun fichier `.md`, Bash laisse `*.md` tel quel et la commande marche par hasard, puis échoue ailleurs. Correction facultative : une demi-phrase (« ça peut marcher par hasard dans un dossier sans `.md`, d'où l'habitude des guillemets »).

8. **lecon.mdx:98** — « Pour Git, un commit désigne en effet l'état du dossier racine du projet à ce moment-là » dit un peu plus que la citation (« Dereferencing a commit object yields the tree object corresponding to the revision's top directory »). Correction : « Git sait passer d'un commit à l'état du dossier racine du projet dans cette version ».

9. **lecon.mdx:322 et journal.md (Glossaire proposé)** — Définition de **pathspec** : « placé après `--` ». Faux en général : `git add pages/` prend un pathspec sans `--`, et la définition cite justement `git add`. Correction : « souvent placé après `--` ».

10. **lecon.mdx:106** — « Les fichiers ignorés par `.gitignore` restent pourtant de côté » : « pourtant » n'annonce rien de contraire. Correction : « En revanche, les fichiers ignorés… ».

11. **lecon.mdx:213** — « Le hash `d590f11` donne le même résultat » : les lignes sont les mêmes, mais le préfixe change (`d590f11:` au lieu de `v1.0:`). Correction : « les mêmes lignes ».

12. **journal.md (Recherche, Doutes)** — « numérotation étonnante après 2.56 » : Git 2.98.0 est une vraie version (21 décembre 2026, voir plus haut). Correction : clore le doute, en notant que les phrases citées sont identiques dans la page 2.45.0, valable jusqu'à 2.54.1.

## Points vérifiés et justes

Fichiers lus par `git grep` (suivis du working tree) et par `grep -r` (tout, `.git/` compris) ; `-n`, `-i`, `-c`, `-l`, `-w` fidèles à la doc ; `-i` sur les lettres accentuées juste avec une locale UTF-8 (`C.UTF-8`, défaut probable de WSL), pas avec `LANG=C` (les exemples n'utilisent que des majuscules ASCII) ; regex de base par défaut ; `--` et pathspec, `*` qui traverse les dossiers (gitglossary, f15) ; erreur 2 et `echo` ; recherche dans `v1.0` et dans `d590f11`, préfixe de version, `git status -s` inchangé ; `--untracked` sans les fichiers ignorés (f22, relevé) ; `--no-index` « à peu près » `grep -r` ; mini-exercice 1 sans seconde réponse défendable ; renvois fidèles à leurs citations (tableau des faits, lignes 1 à 19) ; hash courts dans la prose, empreintes complètes seulement en bloc `text` ; identités et chemins conformes (règles 4 et 13) ; aucune commande dangereuse ; licences (Pro Git CC BY-NC-SA 3.0 et doc GPL seulement paraphrasées, sans texte recopié) ; longueur (1 816 mots d'après le journal) ; profondeur : le « pourquoi » (liste de Git contre liste du disque) est expliqué, l'analogie a ses limites.

## Faits non vérifiés

- Sortie de `grep -rn 800 .` avec GNU grep sous Ubuntu 26.04 (WSL, ext4) : ordre des lignes, éventuelle ligne `binary file matches`.
- Sorties avec Git 2.53 (Ubuntu 26.04) : non exécutées ; seul le texte de la documentation est identique.
- Ce qui a changé dans la page git-grep entre 2.56.1 et 2.98.0 (diff des versions non ouvert) : sans effet sur les phrases citées.
- Messages de Git en français dans un Ubuntu réglé en français.
