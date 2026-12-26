# Journal de fabrication — `0.2/blame`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées : « git blame documentation -L ignore whitespace -w boundary commit caret », « Pro Git Déboguer avec Git annotation de fichier git blame », « blame traduction anglais français dictionnaire reprocher blâmer ».
- Pages lues avec `lire_page.py` le 2026-12-26 : `git-scm.com/docs/git-blame` (référence de la commande), `git-scm.com/docs/git-blame/fr` (traduction), Pro Git fr « Déboguer avec Git » (section « Fichier annoté »), Pro Git en « Debugging with Git », Pro Git fr annexe « Débogage », Atlassian « Git blame » (fr et en), Wiktionnaire « blame ».
- Pages déjà dans le cache, ouvertes et citées : `git-scm.com/docs/git-commit` (lue le 2026-12-23, option `--author`), `git-scm.com/docs/git-show` (lue le 2026-12-23), `git-scm.com/docs/git-log` (lue le 2026-12-23, format iso et fuseau horaire). Leur `date_consultation` est la date du cache (`lue_le`), comme demandé.
- Pro Git en est cité pour le `^` : sa phrase (« introduced in the repository’s initial commit ») est plus exacte que la version française (« lors du premier commit de ce fichier »), qui peut faire croire que le `^` marque le premier commit de chaque fichier. La doc confirme : c'est le commit racine qui est traité comme limite (`--root`).
- Wiktionnaire : seule source lue pour le sens de *to blame* (reprocher, désigner un coupable) et la prononciation \bleɪm\, qui servent la règle commune 16 (enquêter sans accuser).

### Écarté
- `git-scm.com/docs/git-blame/fr` : lu, mais traduction de la page anglaise ; je cite l'original pour ne pas doubler les sources.
- Atlassian en : même contenu que la version française, qui est citée (langue d'Awa).
- DataCamp (`-w`), GitHub Docs (`.git-blame-ignore-revs`) : la doc officielle et Atlassian suffisent ; `--ignore-rev` et `.git-blame-ignore-revs` sont hors du niveau.
- Miroirs de la doc (code.googlesource.com, manpages.debian.org, archlinux) : mêmes textes, versions parfois anciennes.

### Doutes
- La page anglaise `git-blame` affiche « last updated in 2.98.0 » : numérotation étonnante (déjà notée dans le journal de `stash`), sans effet ici (options de base seulement).
- Licence de la page Atlassian : « Copyright © 2026 Atlassian », donc tous droits réservés. Trois faits, tous paraphrasés, aucune phrase recopiée.

## Extraction — 2026-12-26

### Décisions
- 29 faits, chacun avec citation exacte ; `sources.py` : 0 bloquant sur les citations.
- f9 (fuseau d'origine) et f26 (format iso) viennent de `git-log`, parce que la doc de `git-blame` renvoie à `git-log` pour les formats de date (« see the discussion of the --date option at git-log[1] »).

### Écarté
- `-C`, `-M`, `-e`, `-s`, `--porcelain`, `--reverse`, `--ignore-rev`, `-L :<funcname>` et la forme `-L /regex/` : hors du périmètre (8.1) et du niveau.
- `git blame <rev> -- <fichier>` (annoter depuis un ancien commit) : utile, mais hors périmètre ; la leçon renvoie à 8.4 pour retrouver un texte disparu.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Historique de l'exemple : 4 commits sur un seul fichier `catalogue.md` (5 lignes), pour que chaque cas se voie dans une seule sortie : lignes `^` (commit de départ d'Aïcha), lignes de Koffi (prix du 12 décembre, avec la faute 9 000 au lieu de 900), ligne d'Aïcha qui n'a changé qu'une espace (8 décembre), et le vrai auteur de cette ligne (Koffi, 5 décembre) révélé par `-w`.
- Le piège `-w` repose sur une vraie habitude francophone : l'espace avant les deux-points. La leçon dit seulement « comme sur les autres lignes » (pas de règle de typographie affirmée sans source).
- Deux auteurs sur un seul PC : `git commit --author="Nom <adresse>"` dans le bloc du dépôt d'essai (fait f24). Sans cela, toutes les lignes porteraient le nom d'Awa et la leçon perdrait son sens. Une phrase dit que l'option sert seulement à simuler deux personnes. Je n'ai pas utilisé `git commit -a` (non enseigné) : `git add` avant chaque commit.
- Le numéro de ligne se trouve avec `grep -n`, déjà enseigné (leçon `lire-chercher`), plutôt qu'avec la marge de VS Code (leçons VS Code pas encore écrites, pas de page lue).
- Analogie : le cahier des prix de la coopérative, signé dans la marge (qui, quand, numéro du bon = commit), avec deux limites qui annoncent les deux pièges réels (dernière signature seulement → `-w` ; ligne rayée invisible → lignes supprimées).
- Ton (règle 16) : une phrase sur le sens de *to blame* puis l'usage selon Pro Git (trouver à qui demander) ; la faute de Koffi est traitée comme une faute de frappe banale.

### Écarté
- Un script Python réindenté (tabulations → espaces) pour le piège `-w` : plus proche de l'exemple d'Atlassian, mais il aurait mêlé Python et Markdown dans une leçon courte.
- `--root`, `-e`, `--date=short` : non nécessaires pour l'objectif ; `--root` est nommé indirectement (« Git traite le premier commit comme une limite »).

### Doutes
- `--author` n'est pas dans « Déjà enseigné ». Je l'introduis dans le seul bloc de préparation, avec sa source, sans l'enseigner comme une notion. À valider par le relecteur.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, dans un dossier temporaire hors du dépôt (`<dossier-temporaire>/ch8-blame/`), avec **Git 2.54.0** (`git --version`) sous macOS, `LANG=C LC_ALL=C`, dans un pseudo-terminal (`script -q /dev/null bash …`, stdin sur `/dev/null`), couleurs coupées (`color.ui = never`) et sans pager (`core.pager = cat`) via un `HOME` de relevé, `\r` retirés.
- Dépôt principal (exemples 1 à 3, mini-exercice 1, erreurs) : dates fixées avec `GIT_AUTHOR_DATE` et `GIT_COMMITTER_DATE`, `TZ=Africa/Lome` (`+0000`), du 1er au 12 décembre 2026 (règle commune 14). Identités : `user.name`/`user.email` locaux (Aïcha Diallo), Koffi Mensah <koffi@example.com> et Aïcha Diallo <aicha@example.com> par `--author` et `GIT_COMMITTER_NAME`/`EMAIL`. La leçon ne demande jamais de régler ces variables ; elle présente cet historique comme celui de Koffi et Aïcha et prévient que les dates d'Awa seront celles du jour.
- Second relevé (`audits/releves/awa.txt`) : le bloc « Prépare ton dépôt d'essai » tapé tel quel, dates du jour, avec un utilisateur Git nommé « Awa » <awa@example.com> (dans le `.gitconfig` du `HOME` de relevé, comme après la leçon `config-git`). Il prouve que le bloc marche, que Git affiche une ligne `Author:` sous chaque commit fait avec `--author`, et donne la sortie du mini-exercice 2 (nom « Awa » aligné par des espaces).
- Sous macOS, j'ai lancé `sed -i '' 's/…/…/'` ; la leçon montre la forme d'Ubuntu (WSL), `sed -i 's/…/…/'`, enseignée dans la leçon `sed`. `sed` n'affiche rien : les sorties n'en dépendent pas.
- Chemins : la ligne `Initialized empty Git repository in …` n'est pas montrée dans la leçon. Dans `audits/releves/`, les chemins du relevé sont remplacés par `/home/awa`.
- Erreur « Not Committed Yet » : relevée en modifiant la ligne avec `sed` ; la leçon dit qu'Aïcha a corrigé dans VS Code. Le contenu du fichier est le même, la sortie aussi. La date affichée (`2026-12-26 05:03:24 +0000`) est l'heure du relevé.
- Constat `-w` (lettre changée en plus de l'espace : la ligne reste au commit qui l'a changée) : `audits/releves/constat-w-lettre.txt`. C'est le seul relevé fait hors `TZ=Africa/Lome` (`+0100`), non montré dans la leçon.
- Hash courts dans la prose (règle 15) : `324ba5a`, `af8e0d8`, `7d1b34f`, `298a33b`. La sortie de `git blame` affiche 8 caractères (`324ba5a3`). [Corrigé en relecture 1 : ce n'est pas dû aux lignes `^` présentes ; jusqu'à Git 2.55, la colonne du `^` est toujours réservée (f30). Voir plus bas.]
- Schéma `assets/blame-schema.svg` : vertical, 6 cadres (5 colonnes numérotées 1 à 5, comme dans le texte alternatif, plus le cadre en pointillés du `^`), texte de 28 unités dans un `viewBox` de 720 de large (14 px à 360 px). Rendu vérifié avec `rsvg-convert -w 360`. La couleur ne porte aucun sens seule : chaque cadre a son libellé, le cadre du `^` est aussi en pointillés.
- Transparence (règle 11) : l'alerte « phrases longues » de `contenu.py` n'en montre que 5 ; j'ai importé ses fonctions `phrases`, `nb_mots` et `sans_code` dans un petit script du dossier temporaire pour mesurer la longueur de la notion et lister toutes les phrases de plus de 20 mots. Conclusion : 5 phrases réécrites (coupées, pas compressées) ; une phrase retirée (exemple `-L 69,82 Makefile` de Pro Git) pour garder de la marge sous 2 000 mots. Aucune règle contournée.
- Alertes `fait-sans-renvoi` de `sources.py` (17) : toutes portent sur les prix du fil rouge (déclarés inventés) ou sur la date de mes relevés (« relevé le 26 décembre 2026 »). Ce ne sont pas des faits externes : pas de renvoi possible ni utile.

### Écarté
- Messages de Git en français : non relevés (règle commune 6 : le cadre du chapitre en parle).
- `git blame` lancé hors d'un dépôt : message (`fatal: not a git repository (or any of the parent directories): .git`) relevé ; la leçon en cite le début dans la correction de la première erreur, sans encadré à part.
- `-L 3-4` (tiret au lieu de virgule) : relevé (`usage: git blame …`), non montré, pour ne pas multiplier les pièges ; le cas de l'espace après la virgule (`fatal: bad revision '4'`) est plus parlant.

### Doutes
- Version de Git d'Awa : Ubuntu 26.04 fournit Git 2.53 (selon les règles communes) ; je n'ai pas relevé sur cette version. Le format de `git blame` (hash, parenthèses, date iso) n'a pas d'option nouvelle dans la leçon ; la demi-phrase « elle peut varier un peu selon ta version » couvre le reste.
- `--author` hors « Déjà enseigné » (voir Plan).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'option `--author` de `git commit` remplace l'auteur du commit… » | f24 |
| « Git affiche alors une ligne `Author:` sous chaque commit » | relevé `awa.txt` du 26 décembre 2026 (pas de renvoi) |
| « Pour chaque ligne, elle indique le commit qui l'a modifiée en dernier » | f1 (et f2) |
| « Pour savoir quand un problème est apparu et pourquoi, le livre Pro Git la juge souvent le meilleur moyen » | f3 |
| « Il part du fichier actuel et remonte l'historique… compare la version d'un commit avec celle de son parent… d'où vient chaque ligne » | f19 (renvoi doc-git-blame) ; « fichier actuel » : relevé « Not Committed Yet » (le fichier du disque est annoté) |
| « Le commit où une ligne apparaît ou change « prend » cette ligne. Les lignes jamais touchées remontent jusqu'au premier commit. » | déduction de f1 et f10, montrée par l'exemple 1 (pas de renvoi) |
| « En anglais, *to blame* veut dire reprocher, désigner un coupable » | f27 |
| « (prononcé « bléïm ») » | f28 (prononciation approchée de \bleɪm\) |
| « Le livre Pro Git présente plutôt la commande comme un moyen de trouver la personne à qui demander… » | f4 |
| « D'abord, le hash abrégé… Ensuite, entre parenthèses, l'auteur, la date et le numéro… Enfin, le contenu » | f6 (et f5) |
| (v1, remplacée en relecture 1) « Par défaut, il fait 7 caractères. Mais quand une ligne porte un ^… » | f7, qui décrit Git 2.56 et plus : faux pour 2.53 et 2.54 |
| « C'est l'auteur du commit qui est affiché : par défaut, `git blame` montre son nom et sa date » | f6 |
| « La date suit le format iso : la date, une espace, l'heure, une espace, puis le fuseau horaire » | f8 (format iso par défaut dans blame) et f26 (forme de l'iso) ; renvoi groupé en fin de paragraphe sur doc-git-log (f26), f8 vient de doc-git-blame, cité dans la phrase précédente |
| « Par défaut, Git garde le fuseau horaire d'origine, celui de l'auteur » | f9 |
| « Ce signe marque une ligne arrivée dans le tout premier commit du dépôt, et jamais modifiée depuis » | f10 |
| « La documentation parle de commit « limite »… Git traite le premier commit comme une limite » | f11 (et f7 pour « caret (boundary) ») |
| « Pour ouvrir ce commit, tape `git show 298a33b`, sans le ^ » | relevé `grep-et-show-depart.txt` |
| « Ailleurs dans Git, ce signe a d'autres sens » | f29 |
| « L'option `-L` limite l'annotation aux lignes demandées » | f12 |
| « Les lignes sont comptées à partir de 1 » | f14 |
| « `grep -n "Savon" catalogue.md` affiche `3:- Savon…` » | relevé `grep-et-show-depart.txt` |
| Tableau des formes de `-L` | f13, f15 ; chaque forme relevée (`principal.txt`, partie EX2b) |
| « Le début et la fin sont facultatifs… La forme `+2` ne sert que pour la fin… à partir du début, celui-ci compris » | f13, f16, f15 |
| « Avec `-L 3, 4`, Git prend `4` pour un nom de commit… `fatal: bad revision '4'` » | relevé `erreurs.txt` (la lecture « nom de commit » vient du mot *revision* du message) |
| « pour un commit, il affiche le message et le diff » | f18 |
| « `git blame` affiche le dernier auteur… tu veux souvent savoir quand elle a été ajoutée au départ… parfois fastidieux » | f21 (renvoi groupé en fin de paragraphe, même source) |
| « Pour Git, ajouter ou retirer une espace change la ligne » | déduction, montrée par l'exemple 3 |
| « Quand quelqu'un modifie l'espacement d'un fichier, ces changements cachent l'histoire réelle » | f20 |
| « Elle demande à Git d'ignorer les espaces quand il compare une version avec celle du parent » | f19 |
| « `-w` n'ignore que les espaces. Un commit qui change aussi une lettre garde la ligne » | constat `constat-w-lettre.txt` du 26 décembre 2026 (pas de renvoi) |
| « Une ligne supprimée ou remplacée n'apparaît pas… Il faut un autre outil, comme `git diff` » | f22 |
| « il lui faut un chemin. Sans fichier, la commande affiche seulement son aide » | f23 |
| « Cette aide commence par `usage: git blame` » | relevé `erreurs.txt` |
| Erreur 1 : messages `fatal: no such path…` et `fatal: not a git repository` | relevé `erreurs.txt` ; « Git cherche le fichier dans `HEAD` » : lecture du message (`in HEAD`), pas de renvoi |
| Erreur 2 : `00000000 (Not Committed Yet …)`, `git diff`, `git restore` | relevé `erreurs.txt` ; « annote le fichier tel qu'il est sur ton disque » : constat du même relevé |
| Toutes les sorties `text` | relevés du 26 décembre 2026 (Git 2.54.0), dans `audits/releves/` |
| « Les prix de cette leçon sont inventés pour l'exemple » | règle de la formation (guide § 4, fil rouge) |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Règle commune 17 (documentation de la bonne version) appliquée.

### Sources
- Lu avec `lire_page.py` le 2026-12-26 : `git-scm.com/docs/git-blame/2.53.0` (version d'Awa) et `git-scm.com/docs/git-blame/2.56.0` (première version qui change l'affichage du hash).
- Tous les faits tirés de la page en ligne `git-blame` (qui décrit Git 2.98) sont maintenant rattachés à la page 2.53.0 (`doc-git-blame-2-53`) : leurs citations s'y trouvent mot pour mot (`sources.py` : 0 bloquant). La source `doc-git-blame` (page non versionnée) est retirée.
- f7 (« default 7 hexadecimal digits … If commits marked with caret … are shown, extend… ») est rattaché à la page 2.56.0 et reformulé : il ne vaut qu'à partir de Git 2.56. Nouveaux faits : f30 (Git 2.53 : « default 7+1 hexadecimal digits … Note that 1 column is used for a caret to mark the boundary commit ») et f31 (liste des versions de la page 2.56.0 : « 2.56.0 2026-09-28 2.53.1 → 2.55.1 no changes »).
- Les deux pages diffèrent sur ce seul point utilisé par la leçon ; la leçon suit 2.53 et cite 2.56 pour les versions récentes (règle 17).

### Changements
- [bloquant] Longueur du hash (l. 88 de v1) : « `git blame` lui donne un caractère de plus, 8 en tout : il garde une colonne pour le signe ^ » (f30), « Une ligne marquée ^ affiche donc le ^ puis 7 caractères », « `324ba5a3` ici et `324ba5a` dans `git log` désignent le même commit », « Depuis Git 2.56, ce caractère en plus n'apparaît que si une ligne porte un ^ » (f7, page 2.56.0). Coupe : « Cette aide commence par `usage: git blame` … ». Plan corrigé (mécanisme, point 2) ; phrase fausse du journal (Rédaction) annotée.
- [majeur] Mécanisme (l. 52 de v1) : « Une ligne jamais modifiée depuis son ajout garde le commit qui l'a ajoutée, même si ce n'est pas le premier. » Formulation un peu plus générale que celle du relecteur (« ou le commit qui a créé le fichier plus tard ») : elle couvre aussi une ligne ajoutée plus tard dans un fichier existant, comme la ligne de l'huile (`7d1b34f`, exemple 3). Coupe : « Avec `git blame` seul, c'est parfois fastidieux. »
- [mineur] Erreur 1 : « un fichier que Git ne suit pas encore » et « Git cherche le fichier dans `HEAD`, le dernier commit, et dans la staging area ». Vérifié : un fichier seulement ajouté avec `git add` est annoté `00000000 (Not Committed Yet …)` (`audits/releves/corrections-relecture-1.txt`).
- [mineur] `-w` : « les espaces et les tabulations (*whitespace*) » à la première occurrence (f19 dit *whitespace* ; tabulations constatées par le relecteur).
- [mineur] Exemple 3 : « Avec `-w`, ce commit ne prend plus la ligne : Git remonte au commit `7d1b34f`… ».
- [mineur] Dossier déjà présent : la phrase passe avant le bloc, avec « Si Git répond `Reinitialized existing Git repository`, le dossier existait déjà : recommence avec un autre nom. » Message vérifié (`corrections-relecture-1.txt` : `warning: re-init: ignored --initial-branch=main` puis `Reinitialized existing Git repository in /home/awa/kara-blame/.git/`). Pas de suppression proposée (règle 11).
- [mineur] `Author:` : « `git commit` affiche alors une ligne `Author:` dans sa réponse ». Ajout facultatif retenu, reformulé sans affirmer un contrôle de Git : « Le nom affiché par `git blame` est donc celui déclaré dans le commit, que chacun peut choisir » (déduction de f24, sans renvoi). Coupe : « Les noms Koffi et Aïcha viennent de `--author`. »
- [mineur] `^` et `git show` : « Avec le ^, `git show` n'affiche rien : ailleurs dans Git, ce signe a un autre sens ». Vérifié : `git show ^298a33b` n'affiche rien (`corrections-relecture-1.txt`).
- [mineur] Vocabulaire et glossaire proposé : *annotate* retiré ; définition du glossaire proposé : « une ligne du premier commit du dépôt, jamais modifiée depuis ».
- Coupes en plus, pour rester sous 2 000 mots après les ajouts : « Koffi devrait ouvrir chaque commit, un par un. », « Le fichier a cinq lignes, la sortie aussi. », « Ces deux limites existent aussi dans Git, tu les retrouveras plus bas. » devient « Git a les mêmes, tu les verras plus bas. »

### Points tranchés par l'expert
- `--author` gardé tel quel ; sens du `^` gardé (Pro Git en et `--root`, contre Pro Git fr).
- Entrée « hash » de `docs/glossaire.md` (« 8 dans `git blame` ») : laissée à l'intégrateur.

### Corrections refusées
- Aucune. Une reformulée (majeur, voir plus haut), avec la raison.

### Table des affirmations (lignes changées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Mais `git blame` lui donne un caractère de plus, 8 en tout : il garde une colonne pour le signe ^ » | f30 |
| « Une ligne marquée ^ affiche donc le ^ puis 7 caractères » | déduction de f30, montrée par l'exemple 1 |
| « Depuis Git 2.56, ce caractère en plus n'apparaît que si une ligne porte un ^ » | f7 et f31 (page 2.56.0) |
| « Une ligne jamais modifiée depuis son ajout garde le commit qui l'a ajoutée… » | déduction de f1, montrée par l'exemple 3 (ligne de l'huile avec `-w`) |
| « Le nom affiché par `git blame` est donc celui déclaré dans le commit, que chacun peut choisir » | déduction de f24 (pas de renvoi) |
| « Si Git répond `Reinitialized existing Git repository`… » | relevé `corrections-relecture-1.txt` |
| « Avec le ^, `git show` n'affiche rien » | relevé `corrections-relecture-1.txt` ; « ailleurs dans Git, ce signe a un autre sens » : f29 |
| « Le même message apparaît pour un fichier que Git ne suit pas encore… et dans la staging area » | relevés `erreurs.txt` et `corrections-relecture-1.txt` |
| « d'ignorer les espaces et les tabulations (*whitespace*) » | f19 (page 2.53.0) |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| blame (le) | A | fichier annoté (Pro Git en français) | Commande Git (`git blame <fichier>`) qui affiche, pour chaque ligne d'un fichier, le dernier commit qui l'a modifiée, son auteur et sa date ; un `^` devant le hash marque une ligne du premier commit du dépôt, jamais modifiée depuis | « bléïm » | 0.2 |

## Harmonisation des sources par l'intégrateur — 2026-12-26

- À l'assemblage, `doc-git-commit, doc-git-log, doc-git-show` avait une autre définition dans une autre leçon du chapitre (page générale ici, page versionnée là). Règle commune 17 : la source pointe maintenant vers la page `/2.53.0`, avec la même note de bas de page que dans la leçon `git-log-avance`. Chaque citation a été retrouvée mot pour mot dans la page versionnée (cache `fabrication/pages/`). Version d'avant : `brouillons/v2-avant-harmonisation.mdx`.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-8.md` (0 bloquant, `blame-1` et `blame-2` réussis).

### Changements
- [gênant 1] Hash de Koffi et Aïcha dans des commandes à taper : avant le bloc de l'exemple 2, « Chez toi, remplace `324ba5a` par le hash de ta ligne 3. » ; avant le bloc de l'exemple 3, « Chez toi, remplace `af8e0d8` par le hash de ta ligne 5, lu avec la première commande. » ; pour `git show 298a33b` (en ligne, section du ^), « chez toi, prends le hash de ta ligne 1 ». `git show` accepte les 8 caractères affichés par `git blame` (relevé : mini-exercice 1, déjà dit dans sa solution).
- [mineur 2] Phrase sur Pro Git simplifiée, comme Awa le propose : « Le livre Pro Git dit que c'est souvent le meilleur moyen de savoir quand et pourquoi un problème est apparu. » (même fait f3).
- [mineur 3] Git 2.56 réduit à une parenthèse : « (Depuis Git 2.56, ce 8e caractère n'apparaît qu'avec un ^.) », renvoi `doc-git-blame-2-56` gardé (règle 17). La règle de Git 2.53 (8 caractères, f30) reste. Phrase sur le commit « limite » (*boundary*, f11) retirée : la leçon reste juste sans elle, le sens du ^ vient de Pro Git en (f10). f11 retiré de `faits_utilises` du plan (gardé dans `sources.yaml`).
- Longueur : 1 988 mots de prose (les consignes de hash sont écrites sans « les 7 premiers caractères » pour rester sous 2 000).

### Corrections refusées
- Aucune.
