# Journal de fabrication — `0.2/stash`

## Recherche — 2026-12-25

### Décisions
- Recherches lancées : « git stash documentation push pop apply drop include-untracked », « Pro Git remisage et nettoyage git stash », puis « git stash "WIP" "work in progress" meaning stash message » (pour le sens de WIP).
- Pages lues avec `lire_page.py` le 2026-12-25 : `git-scm.com/docs/git-stash` (référence de la commande), `git-scm.com/docs/git-stash/fr`, Pro Git fr « Remisage et nettoyage », `git-scm.com/docs/git-switch` (quand `git switch` refuse), Atlassian « Git stash - Saving Changes » (sens de WIP).
- Pro Git fr « Branches et fusions : les bases » était déjà dans le cache (lu le 2026-12-25 à 14:02, sans doute par la leçon `branches`) : il contient la phrase exacte sur le refus de changer de branche et le renvoi au remisage. Je l'ai ouvert et cité.

### Écarté
- `git-scm.com/docs/git-stash/fr` : lu, mais c'est la traduction de la page anglaise ; je cite l'original anglais pour ne pas doubler les sources. Il m'a servi à confirmer le vocabulaire « remisage ».
- Pages de miroirs (kernel.org, man.archlinux.org, web.mit.edu) : mêmes textes que git-scm.com, versions parfois anciennes.
- w3schools, ninjaone, kodeco : la documentation officielle et Pro Git suffisent.

### Doutes
- La page anglaise `git-stash` affiche « last updated in 2.98.0 » (2026-12-21) : numérotation étonnante après 2.56, mais sans effet sur la leçon (seules des options de base sont citées).
- Licence de la page Atlassian : non indiquée dans le texte lu → « inconnue ». Un seul fait (sens de WIP), paraphrasé.

## Extraction — 2026-12-25

### Décisions
- 31 faits, chacun avec citation exacte ; les citations contrôlées par `sources.py` (0 bloquant).
- J'ai évité dans les citations le passage « WIP on <branchname> …​ » de la doc, qui contient un caractère invisible après « … » ; la citation f30 s'arrête avant.

### Écarté
- `git stash show`, `git stash branch`, `--patch`, `--keep-index`, `--staged`, `clear`, `export/import` : hors du périmètre fixé.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-25

### Décisions
- Ordre : refus de `git switch` (pourquoi), les deux mauvaises sorties (commit à moitié fait, `git restore`), `git stash push -m`, `git stash list`, `pop` contre `apply` (tableau), `drop`, fichiers non suivis et `-u`. Puis 2 exemples, 2 erreurs (fichier non suivi resté ; conflit au `pop`), 2 mini-exercices.
- Analogie : panier étiqueté posé sur une étagère de l'entrepôt de la coopérative (pile), avec trois limites (fichiers non suivis, conflit, `drop` sans retour).
- Pour désigner un élément de la pile : « entrée » (traduction de *stash entry* de la doc). Pro Git dit « remise » ; dans une leçon où l'on parle de prix en FCFA, « remise » peut se lire « réduction de prix » (mot à double sens, défaut 16). Je le dis une fois dans la leçon et j'emploie ensuite « entrée ».
- « dossier de travail » est, dans le glossaire, le dossier courant du shell (`pwd`) : je ne l'emploie pas pour Git, seulement **working tree** (déjà au glossaire).

### Écarté
- Montrer `git switch -m` (autostash) : la doc `git-switch` le décrit, mais c'est une autre commande et elle mélangerait les notions.
- `git stash clear` : risqué (entrées perdues) et hors périmètre.

### Doutes
- Notions préalables `branches`, `fusionner`, `conflits` : supposées connues par la consigne, mais pas encore écrites au moment où j'écris. La leçon renvoie à « Fusionner deux branches » et à « la leçon sur les conflits » en une phrase chacune, sans rien leur emprunter d'autre que le résultat (marqueurs `<<<<<<<`, `=======`, `>>>>>>>`, `git add` pour marquer la résolution).

## Rédaction — 2026-12-25

### Décisions
- Relevés réels le 25 décembre 2026, dans `<dossier-temporaire>/releves/stash/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) sous macOS, `LANG=C LC_ALL=C` pour avoir les messages en anglais, `user.name`/`user.email` locaux du fil rouge (`Koffi Mensah <koffi@example.com>`, `Aicha Lawson <aicha@example.com>`), branche initiale `main`.
- Quatre petits dépôts : `site-kara` (exemples 1 et 2), `piege` (erreur du fichier non suivi : `No local changes to save`, puis `?? galerie.md` sur `main`), `conflit` (erreur du conflit au `pop` : `CONFLICT (content)`, `The stash entry is kept in case you need it again.`, marqueurs `Updated upstream` / `Stashed changes`, puis `git add` et `git stash drop`), `mini2` (vérification de la solution du mini-exercice 2 : après `pop`, `git status -s` affiche ` M contact.md` et `?? horaires.md`).
- Aucun chemin `/Users/…`, nom de machine ou vrai nom n'apparaît dans les sorties montrées (aucune sortie ne contient de chemin).
- Sous macOS, j'ai lancé `sed -i '' 's/800 FCFA/900 FCFA/' catalogue.md` ; la leçon montre la forme d'Ubuntu (WSL), `sed -i 's/…/…/'`, enseignée dans la leçon `sed`. `sed` n'affiche rien : la sortie montrée n'en dépend pas.
- Les identifiants (`c1fde7d`, `f72c2a3…`, `9ef01c5…`) sont ceux du relevé ; la leçon prévient qu'ils seront différents chez l'apprenante.
- La sortie de l'erreur « conflit » est un extrait (annoncé comme tel, avec `…`).
- Prix en FCFA déclarés inventés pour l'exemple (guide § 4).
- Schéma `assets/stash-schema.svg` : vertical (lisible à 360 px, rendu vérifié avec `rsvg-convert -w 360`), 7 éléments : working tree (avec le cadre pointillé du fichier non suivi), flèche `push -m`, flèche `pop` (trait plein), flèche `apply` (pointillés), pile avec `stash@{0}` en haut et `stash@{1}`, `drop`. Chaque flèche porte son libellé en texte : la couleur ne porte aucun sens seule.
- Transparence (règle 11) : l'alerte « phrases longues » de `contenu.py` n'en montre que 5 ; j'ai importé ses fonctions `phrases` et `nb_mots` dans un petit script du dossier temporaire pour lister toutes les phrases de plus de 20 mots et mesurer la longueur. Conclusion : j'ai réécrit ces phrases (coupées en deux, pas compressées). Aucune règle contournée.

### Écarté
- Messages de Git en français : sous un système réglé en français, Git peut traduire ses messages ; je ne l'ai pas relevé, je montre les messages anglais (Ubuntu sous WSL est souvent en anglais, non vérifié).

### Doutes
- Version de Git d'Awa : Ubuntu sous WSL fournit souvent une version plus ancienne que 2.54. Je n'ai pas relevé les messages sur une version ancienne ; la leçon dit « si ta version de Git est plus ancienne, quelques mots du message peuvent changer ». Aucun fait de la leçon ne dépend de la version.
- Alertes `fait-sans-renvoi` de `sources.py` (8) : toutes portent sur des prix du fil rouge (déclarés inventés) ou sur la date de mes propres relevés (« sortie relevée le 25 décembre 2026 »). Ce ne sont pas des faits externes : pas de renvoi possible ni utile.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Git y met la version des fichiers de la branche visée » | f29 |
| « Si tes modifications non enregistrées entrent en conflit avec la branche visée, il ne te laisse pas… » | f1 |
| « Un working tree propre n'est pas exigé. Mais Git abandonne si… » | f3 |
| « Si tes modifications ne gênent pas, Git change de branche, et elles restent dans le working tree » | f3 (déduction directe : pas besoin d'un working tree propre), confirmé par le relevé `piege` |
| « C'est justement ce qu'on veut éviter : un commit d'un travail à moitié fait » | f4 |
| « Git propose une troisième voie pour ce cas précis » | f2 |
| « La documentation de Git cite d'ailleurs ce cas : … correction immédiate » | f26 |
| « Le stash … est une pile … Il garde l'état de tes fichiers modifiés et de ta staging area… » | f5 |
| « Le livre Pro Git en français parle de « remisage » » | titre de la page pro-git-remisage (pas de renvoi) |
| « Elle enregistre tes modifications locales dans une nouvelle entrée… remet le working tree et la staging area comme au dernier commit » | f6, f9 |
| « Taper git stash tout seul revient à taper git stash push » | f7 |
| « Sans message, Git écrit seulement WIP on page-produits… » | f30 ; « Avec -m … plus parlante » : f8 |
| « WIP veut dire work in progress » | f31 |
| « git stash save … obsolète, remplacée par push » | f10 |
| « stash@{0} est la plus récente, stash@{1} la précédente » | f11 |
| « La ligne indique aussi la branche où tu étais… » | f11 |
| « Attention, les numéros glissent… » | déduction de f11, montrée par le relevé de l'exemple 2 (pas de renvoi) |
| « pop fait l'inverse de push : il retire une entrée de la pile et l'applique » | f13 |
| « apply fait la même chose, mais garde l'entrée » | f14 |
| « Sans nom d'entrée, les deux prennent stash@{0} » | f12 |
| « Tu peux aussi appliquer une entrée sur une autre branche » | f19 |
| « Le fichier revient modifié, mais il n'est plus dans la staging area » | f20 |
| « L'option --index demande à Git d'essayer… » | f27 |
| « git stash drop stash@{1} supprime une seule entrée, sans l'appliquer » | f15 |
| « une entrée supprimée par erreur ne se récupère pas avec les moyens de sécurité habituels » | f16 |
| « Par défaut, git stash ne garde que les fichiers que Git suit déjà ou… staging area » | f21 |
| « L'option -u (--include-untracked) range aussi les fichiers non suivis, puis les retire » | f22 |
| « Les fichiers ignorés … seule l'option -a (--all) les prendrait aussi » | f23 |
| Erreur 1, « Par défaut, git stash ne garde que les fichiers suivis… » | f21 |
| Erreur 2, « L'entrée touche un fichier modifié depuis… conflit à résoudre » | f24 |
| Erreur 2, « Dans ce cas, pop ne retire pas l'entrée de la pile » | f25 |
| Erreur 2, « Git nomme les deux côtés Updated upstream … Stashed changes » | relevé `conflit` du 25 décembre 2026 ; f28 dans sources.yaml (renvoi groupé en fin de paragraphe sur doc-git-stash) |
| Erreur 2, « supprime toi-même l'entrée, que pop a gardée » | f25 |
| Toutes les sorties `text` | relevés du 25 décembre 2026 (Git 2.54.0) |

## Corrections (relecture 1) — 2026-12-25

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Règles communes : `../regles-communes.md`.

### Relevés refaits
- Tous les relevés montrés sont refaits dans un pseudo-terminal (`script -q /dev/null bash …`, stdin sur `/dev/null`), couleurs coupées (`color.ui = never`), sans pager (`core.pager = cat` dans un `HOME` de relevé), `\r` retirés. Git 2.54.0, `LANG=C`. Textes identiques aux relevés hors terminal, sauf les identifiants (mis à jour : `29bde7a`, `a2ccdc9…`, `e00f81a…`).
- Identités : Koffi Mensah <koffi@example.com> (exemples, conflit) et Aïcha Diallo <aicha@example.com> (piège du fichier non suivi, mini-exercice 2). Aucun nom n'apparaît dans les sorties montrées.
- Accents remis dans les messages et les fichiers (« Huile de karité en cours », « Photos du marché de Kara », « Coopérative de karité », « Prix de la pommade fixé par la présidente »).
- Transcriptions copiées dans `audits/releves/` : `exemples-1-2-et-depot.txt` (dépôt d'essai, exemples 1 et 2), `erreurs-et-mini-exercice.txt` (conflit, piège, `git switch` bloqué par un fichier non suivi, mini-exercice 2 ; ses parties `site`/EX1/EX2 sont remplacées par le premier fichier), `drop-puis-apply-hash.txt`, `constats-conflits-et-staging.txt`. Dans ce dernier, la ligne `code: 0` après `git stash pop` est trompeuse (c'est le code de la ligne `echo` de mon script) : seule la présence ou l'absence de `CONFLICT` compte.
- La ligne `Initialized empty Git repository in …` du dépôt d'essai n'est pas montrée dans la leçon (elle contient le chemin du relevé) ; seul `git log --oneline` est montré.

### Changements (rapport de l'expert)
- [majeur] Cause du conflit : « Ton commit et l'entrée changent la même ligne de `catalogue.md`. Git ne peut pas choisir seul… ». **Précision au-delà du rapport** : le relecteur proposait « un changement ailleurs dans le fichier se fusionne sans problème ». Mon relevé montre un conflit pour deux lignes **voisines** (lignes 2 et 3), et une fusion sans conflit pour des lignes éloignées (1 et 7) : j'ai écrit « Un changement loin dans le fichier se fusionne en général sans conflit. Des lignes voisines peuvent pourtant en donner un (constaté le 25 décembre 2026). » Preuve : `audits/releves/constats-conflits-et-staging.txt`.
- [majeur] `drop` : « À retenir » devient « `drop` la supprime, et la récupérer est difficile » ; la section `drop` ajoute « La récupérer devient difficile » (règle commune 8), puis la seule voie sourcée : `apply` accepte l'identifiant affiché par `Dropped` (nouveau fait f32, doc `git-stash` : « Unlike pop, <stash> may be any commit that looks like a commit created by stash push or stash create »), vérifiée par relevé (`drop-puis-apply-hash.txt`). Je n'enseigne pas `git fsck` (hors niveau).
- [majeur] « non enregistrées » → « non enregistrées dans un commit » (lignes du problème, du mécanisme, définition du Vocabulaire et du glossaire proposé). Ajout : enregistrer chaque fichier ouvert dans VS Code avant `git stash`, car Git ne voit que le disque (déduction, sans renvoi ; je n'ai pas cité de raccourci clavier faute de page lue).
- [mineur] Après résolution : phrase sur `M` en première colonne et `git restore --staged catalogue.md` (relevé `constats-…`, cas « résolution différente du commit »). Dans l'histoire, Koffi garde 1 600 FCFA (le prix du commit) : `git status -s` est vide, je le dis.
- [mineur] « Un fichier déjà suivi revient modifié, mais il n'est plus dans la staging area » (un nouveau fichier ajouté revient en `A`, constaté par le relecteur et par mon relevé `stash2/staged`, non montré).
- [mineur] « Tes fichiers suivis redeviennent propres… » + renvoi à la section des fichiers non suivis ; ajout du cas où un fichier non suivi bloque `git switch` (message relevé : `The following untracked working tree files would be overwritten by checkout`).
- [mineur] Numéros qui remontent après `pop` ou `drop` (une phrase ; relevé hors terminal `stash2/numeros`, non montré).
- [mineur] Renvois répétés dans un paragraphe : un seul par paragraphe (sections `list`, `pop`/`apply`, détail `--index`, `drop`).
- [mineur] « ferait perdre » → « faisait perdre ».
- [mineur] Version et langue : demi-phrase « (elle peut varier un peu selon ta version) » (règle commune 6 : le cadre du chapitre dira le reste, y compris Ubuntu en français).
- [mineur] Mini-exercice 2 : la sortie ` M contact.md` / `?? horaires.md` est montrée dans un bloc `text`, avec l'explication de la deuxième colonne.
- [mineur] Vocabulaire `untracked` : « … mais qui n'a jamais été ajouté avec `git add` ». La ligne du glossaire (l. 539) est laissée à l'intégrateur.
- [mineur] Schéma : les deux lignes `galerie.md` passent à `font-size="28"` (14 px à 360 px).
- [mineur] `Dropped refs/stash@{0}` et `Dropped stash@{1}` : une demi-phrase sous chaque exemple (identifiant de l'entrée entre parenthèses ; même message, forme plus courte).
- [mineur] Accents : remis, relevés refaits (voir plus haut).

### Règles communes appliquées en plus
- Règle 3 : nouvelle section « Prépare ton dépôt d'essai » au début (`cd ~`, `git init -b main kara-stash`, 2 commits, la ligne en cours), avec la sortie relevée de `git log --oneline` (décoration `(HEAD -> page-produits)` et `(main)` vue en pseudo-terminal) et la conduite si le dossier existe déjà (autre nom, pas de suppression proposée).
- Règle 4 : phrase « les commits porteront ton nom, ton adresse et ta date » sous le bloc du dépôt.
- Règle 9 : pour rester sous 2 000 mots, coupés : la phrase sur l'exemple de la doc (fait f26, plus cité), « Dans trois jours… », « Lis la sortie dans l'ordre », « `git switch main` passe alors sans erreur », « Tu n'en as pas besoin ici », la dernière phrase de la solution du mini-exercice 2 (`apply` puis `drop`, déjà vue au mini-exercice 1).

### Corrections refusées
- Aucune refusée. Une précisée (conflit : lignes voisines), avec preuve par relevé.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| stash (le) | A | remisage, remise (Pro Git en français) ; *stash entry* : entrée du stash | Pile où Git met de côté les modifications des fichiers suivis non enregistrées dans un commit (`git stash push`), pour les réappliquer plus tard (`git stash pop`, `git stash apply`) | « stach » | 0.2 |
