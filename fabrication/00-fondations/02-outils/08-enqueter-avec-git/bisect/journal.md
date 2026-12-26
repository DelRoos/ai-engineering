# Journal de fabrication — `0.2/bisect`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « git bisect documentation run exit code 125 skip », « Pro Git français Déboguer avec Git recherche dichotomique bisect », puis « "bogus exit code" "for good revision" git bisect run » (pour expliquer un message relevé).
- Pages lues avec `lire_page.py` le 2026-12-26 : `git-scm.com/docs/git-bisect` (référence de la commande, « last updated in 2.56.0 », 2026-09-28), `git-scm.com/docs/git-bisect/fr` (traduction : « recherche binaire », « session de bissection »), Pro Git fr « Déboguer avec Git » (section « Recherche dichotomique »), `git-scm.com/docs/git-bisect-lk2009` (article de Christian Couder : pourquoi un commit est petit, plusieurs premiers mauvais commits possibles, codes 128 à 255, 125 = skip).
- `git-scm.com/docs/gitglossary` était déjà dans le cache (lu le 2026-12-25 à 14:02 par une autre leçon) : je l'ai ouvert et cité pour « detached HEAD ». Sa `date_consultation` est donc le 2026-12-25.
- Licences : documentation de Git sous GPL-2.0-only, Pro Git sous CC BY-NC-SA 3.0 (comme dans `sources.yaml` de la leçon de référence `stash` ; aucune des pages lues ne l'écrit dans son texte). Pro Git est paraphrasé, jamais recopié ; aucun schéma repris.

### Écarté
- `lore.kernel.org` (patch de René Scharfe sur « bogus exit code … for good revision ») : la page lue renvoie une protection anti-robot (Anubis), sans le texte du message. Non citée ; le comportement est montré comme **constaté** par relevé.
- Miroirs (web.mit.edu, manpages.debian.org, opensource.apple.com, code.googlesource.com) : mêmes textes, souvent plus anciens.
- Blogs (openreplay, coddy.tech, gladir) : la documentation officielle et Pro Git suffisent.
- Options hors périmètre : `--term-old/--term-new`, `old/new`, `visualize`, `log/replay`, `--first-parent`, `--no-checkout`, `--reset-when-found`, `skip` avec plage.

### Doutes
- Aucun sur les faits retenus.

## Extraction — 2026-12-26

### Décisions
- 38 faits, chacun avec sa citation exacte, vérifiés par `sources.py` (0 bloquant). Le texte de la doc contient des espaces de largeur nulle après « … » et « — » : mes citations s'arrêtent avant (f14, f18).
- f6 et f7 (675 puis 337 révisions) servent à montrer, dans la source elle-même, que chaque réponse divise le reste par deux.

### Écarté
- f20 (forme `git bisect start HEAD v1.2 --` de la doc) et f22 : gardés dans `sources.yaml`, mais la leçon s'appuie sur Pro Git (f35) pour l'ordre « mauvais puis bon ».

### Doutes
- Aucun.

## Plan — 2026-12-26

### Décisions
- Fil rouge : un dépôt `kara-bisect` de 7 commits. `prix.py` (prix) et `commande.py` (total d'une commande test, 3 kg de beurre et 2 savons) ; un commit « Ajout du prix de l'huile » efface un zéro du prix du savon (faute de frappe simulée par `sed`). Le bug n'est pas dans le fichier qu'on soupçonne d'abord (`commande.py`), ce qui justifie `bisect` plutôt que `blame`.
- Ordre : problème, dépôt d'essai, principe (couper en deux, calcul du nombre de tests, analogie, schéma), session à la main (exemple 1), vérifier et `git bisect reset` (HEAD détaché), `git bisect run` (tableau des codes, script hors du dépôt, `skip` en une phrase, exemple 2), deux erreurs, deux mini-exercices.
- Analogie : un tuyau d'arrosage bouché dans un champ près de Kara ; on ouvre un raccord au milieu. Deux limites : plusieurs premiers mauvais commits possibles (f41), et Git ne voit rien, il croit tes réponses.
- Erreurs choisies : (1) une réponse fausse fait accuser un commit innocent (règle commune 16 : « enquêter sans accuser », vérifier avec `git show`) ; (2) script non exécutable (`Permission denied`, `bogus exit code 126`). Le cas « fichier modifié avant `git bisect start` » est traité en une phrase dans le mécanisme, et l'oubli de `git bisect reset` dans la section qui lui est consacrée (sortie de `git status`).
- Le script de test est en shell (chapitre 4 : `$(...)`, `[[ ]]`, `exit`, `chmod +x`), placé dans `~` (hors du dépôt, f19). Pas de `set -euo pipefail` : le script doit rendre 1 dans tous les cas sauf le bon total, et la logique reste visible.
- Mini-exercice 2 : chercher le commit qui a ajouté `horaires.md`, avec un script qui renvoie 1 si le fichier existe. Il fait écrire du code, marche sur le dépôt qu'Awa crée elle-même, et montre que « mauvais » veut dire « a la propriété cherchée » (f21).

### Écarté
- Un script de test en Python : il faudrait `subprocess` (non enseigné) pour lancer `commande.py` et lire sa sortie.
- `git bisect log` / `replay` pour corriger une réponse fausse : hors périmètre ; la leçon conseille `reset` puis une nouvelle session.
- Montrer `git switch --detach v1.0` pour essayer le script sur le bon commit : commande non enseignée. On essaie le script sur `main` seulement (il doit rendre 1 et afficher le total faux).

### Doutes
- Notions préalables `blame` (8.1) et `reflog` (8.3) : écrites en même temps que moi. Je n'y renvoie qu'en une phrase chacune (blame : quand on sait déjà où chercher ; reflog : retrouver un commit fait en HEAD détaché).

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, dans le dossier temporaire de la session (hors du dépôt), avec **Git 2.54.0** (`git --version`) et Python 3.15.0 sous macOS, `LANG=C LC_ALL=C`, dans un pseudo-terminal (`script -q /dev/null bash …`, stdin sur `/dev/null`), `\r` et `^D` retirés. `HOME` de relevé dédié, avec `init.defaultBranch = main`, `color.ui = never`, `core.pager = cat` ; `user.name`/`user.email` locaux (`git config` sans `--global`) : Koffi Mensah <koffi@example.com>.
- Règle commune 14 : l'historique de l'exemple est construit avec des dates fixées (`GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE`, du 1er au 18 décembre 2026, `TZ=Africa/Lome`, `+0000`) et les identités Koffi Mensah / Aïcha Diallo (variables `GIT_AUTHOR_*` et `GIT_COMMITTER_*`), jamais montrées dans la leçon. La leçon présente cet historique comme celui de Koffi et Aïcha et prévient que chez Awa, nom, adresse, date et identifiants seront les siens. Les mini-exercices marchent sur le dépôt qu'Awa crée elle-même.
- Grâce aux dates fixées, le dépôt se reconstruit avec les mêmes identifiants (`f902774` … `f8cb2a6`) : tous les relevés montrés viennent d'un seul passage, sur un dépôt neuf (`audits/releves/depot-d-essai.txt`, puis `audits/releves/exemples-erreurs-mini-exercice.txt`).
- Sous macOS, j'ai lancé `sed -i '' 's/800/80/' prix.py` ; la leçon montre la forme d'Ubuntu (WSL), `sed -i 's/800/80/' prix.py`, enseignée dans la leçon `sed`. `sed` n'affiche rien.
- Chemins : `git bisect run` affiche `running '<chemin complet du script>'`. Le chemin du dossier de relevé est remplacé par `/home/awa` dans la leçon et dans `audits/releves/`, et la leçon dit que chez Awa ce sera `/home/` suivi de son nom d'utilisateur. La ligne `Initialized empty Git repository in …` n'est pas montrée.
- Sorties montrées : `git log --oneline` + `python3 commande.py` (dépôt), exemple 1 en deux blocs, `git status` pendant la session, exemple 2, extrait de l'erreur 2 (annoncé avec `…`). La ligne `git show 2198cd0` est résumée en prose (`-savon = 800` / `+savon = 80`), relevé dans `audits/releves/`.
- Comportement constaté, non documenté dans les pages lisibles : avec un script non exécutable, Git 2.54 relance le script sur le bon commit (`f902774`), obtient encore 126 et s'arrête avec `error: bogus exit code 126 for good revision`, en laissant la session ouverte (`git status` : `You are currently bisecting`). La leçon l'écrivait « constaté le 26 décembre 2026 », pour Git 2.54 (remplacé à la relecture 1 par « depuis Git 2.36 », voir plus bas). La doc, elle, dit que 126 et 127 sont des erreurs normales du script pour `bisect run` (donc « mauvais ») : la leçon dit « voudraient donc dire « mauvais » », puis l'erreur montre la garde de Git.
- Constaté aussi : avec un fichier modifié, `git bisect start HEAD v1.0` affiche `Bisecting: …` puis `error: Your local changes … would be overwritten by checkout` et `Aborting` ; `git bisect log` répond ensuite `We are not bisecting.` : la session n'a pas démarré.
- Schéma `assets/bisect-schema.svg` : 7 éléments (ligne des commits, deux bouts connus, trois tests, résultat), texte de 28 px dans un `viewBox` de 720 de large (14 px à 360 px, rendu vérifié avec `rsvg-convert -w 360`). Le sens n'est jamais porté par la couleur seule : chaque verdict est écrit (BON, MAUVAIS), les tests sont numérotés au-dessus des cercles, une légende dit « gris : non testés ».
- Mots : 1 879 mots de prose dans la notion, mesurés avec les fonctions `nb_mots` et `sans_code` de `outils/contenu.py`, importées dans un petit script du dossier temporaire (règle 11 : `contenu.py` ne liste que 5 phrases longues ; j'ai listé toutes celles de plus de 20 mots et les ai coupées en deux, sans style télégraphique).
- Renvois : un seul renvoi par source et par paragraphe (vérifié par un petit script).

### Écarté
- Messages de Git en français : non relevés (règle commune 6 : le cadre du chapitre en parle une fois).
- Montrer en entier la sortie de `git show 2198cd0` : la prose suffit, pour rester sous 2 000 mots.

### Doutes
- Le comportement « bogus exit code 126 » a été constaté avec Git 2.54 ; je n'ai pas lu de page qui donne la version où il est apparu. Ubuntu 26.04 installe Git 2.53 (règle commune 6) : très probablement le même comportement, mais non vérifié. La leçon le date et nomme la version (« Git 2.54 s'en aperçoit … constaté le 26 décembre 2026 »).
- Alertes `fait-sans-renvoi` de `sources.py` (14) : toutes portent sur les prix du fil rouge (déclarés inventés), sur le calcul 3 × 2 500 + 2 × 80, ou sur la date de mes propres relevés. Ce ne sont pas des faits externes.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Les prix de cette leçon sont inventés pour l'exemple » | règle de la formation (guide § 4) |
| « Sur un vrai projet, il peut y en avoir des dizaines, voire des centaines… » | f30 |
| « La leçon sur `git blame` t'aide quand tu sais déjà où se situe le problème » | f37 |
| « Si le bug y est déjà, il est né avant ce commit, ou dans ce commit lui-même. Sinon, il est né après » | f32 (« ou dans ce commit » : précision logique, le commit médian testé mauvais peut être le premier mauvais) |
| « Git recommence sur la moitié qui reste, jusqu'à ce qu'il n'y ait plus qu'un commit » | f3, f2 |
| « Pro Git en français parle de « recherche par dichotomie » » | f31, f62 |
| « la traduction française de la documentation dit « session de bissection » » | f61 |
| « Après 10 réponses… soit par 1 024. Environ 10 tests suffisent donc pour 1 000 commits » | déduction (calcul), sans renvoi |
| « La documentation de Git montre ce rythme : 675 révisions… puis 337 » | f6, f7 |
| « Un commit contient, en principe, peu de changements… plus facile de comprendre » | f40 |
| « il peut y avoir plus d'un premier mauvais commit » | f41 |
| « Avec un fichier modifié… il peut refuser, comme `git switch`… ne démarre pas la session » | relevé du 26 décembre 2026 |
| « `git bisect start` ouvre la session… `git bisect good v1.0`… Dès qu'il connaît les deux, Git sort un commit du milieu et affiche une ligne `Bisecting` » | f4, f5 |
| « Il marche ? Tape `git bisect good`. Il est cassé ? Tape `git bisect bad`… décrit le premier mauvais commit » | f8, f9 |
| « Tu vois son identifiant, son auteur, sa date, son message et les fichiers » | f36 |
| « Le diff montre la ligne `-savon = 800` remplacée par `+savon = 80` » | relevé du 26 décembre 2026 |
| « Quand Git sort un commit qui n'est pas forcément le bout d'une branche… HEAD est « détaché » » | f50 |
| « Un commit fait là ne serait sur aucune branche ; la leçon sur le reflog… » | déduction de f50 ; renvoi à la leçon 8.3 |
| « Git nettoie l'état de la recherche et revient sur le commit où tu étais avant `git bisect start` » | f10, f11 |
| « Si tu l'oublies, tu restes dans un état mal défini » | f33 |
| « Un `git revert` ne convient pas ici : il retirerait aussi le prix de l'huile » | déduction (revert annule tout le commit, leçon `annuler`) |
| « Si un script sait dire « bon » ou « mauvais », Git peut le lancer lui-même : `git bisect run` » | f14 |
| Tableau : `0` bon, `1` à `127` sauf `125` mauvais, `125` sauté | f15, f17 (et f16 : tout autre code arrête) |
| Tableau : `128` à `255` arrête tout de suite | f42 |
| « Le shell les renvoie quand le script n'est pas exécutable, ou quand une commande est introuvable » | f18 |
| « Pour Git, ils voudraient donc dire « mauvais » » | déduction de f15 et f18 |
| « tu peux aussi sauter un commit… `git bisect skip`. Si tu sautes un voisin du coupable… » | f12, f13 |
| « La documentation le conseille, pour que la recherche et le script ne se gênent pas » | f19 |
| « un script ajouté au dépôt dans un commit récent manquerait dans les commits plus anciens » | déduction, sans renvoi |
| « Tu peux enfin donner le mauvais commit puis le bon directement à `git bisect start` » | f35 |
| « Tout autre résultat donne le code 1, même un plantage de Python » | lecture du script (sortie vide si Python plante), sans renvoi |
| Erreur 1, « Git conclut : `f783b6d… is the first bad commit` » | relevé du 26 décembre 2026 |
| Erreur 2, « Le shell renvoie alors le code 126 » | f18 |
| Erreur 2, « Git 2.54 s'en aperçoit : il relance le script sur le bon commit… » | relevé du 26 décembre 2026 (constaté, daté, version nommée) |
| Erreur 2, « La session reste ouverte : `git status` affiche toujours… » | relevé du 26 décembre 2026 |
| Mini-exercice 2, « `git bisect` sait trouver le commit qui a changé n'importe quelle propriété » | f21 |
| Mini-exercice 2, résultat « Horaires du marché » | relevé du 26 décembre 2026 |
| Toutes les sorties `text` | relevés du 26 décembre 2026 (Git 2.54.0) |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Relevés : `audits/releves/corrections-relecture-1.txt` (Git 2.54.0, dépôt reconstruit à neuf, mêmes identifiants).

### Sources
- Règle commune 17 : `doc-git-bisect` pointe maintenant sur `https://git-scm.com/docs/git-bisect/2.52.0` (lue avec `lire_page.py` le 2026-12-26 ; l'historique de la page dit « 2.52.1 → 2.54.1 no changes », donc valable pour 2.53 et 2.54). Toutes les citations de `doc-git-bisect` sont retrouvées dans ce texte par `sources.py`. `--reset-when-found` n'est pas ajouté (absent de 2.52.0, donc de Git 2.53).
- `doc-gitglossary` pointe sur `gitglossary/2.53.0` (lue le 2026-12-26) ; même définition de *detached HEAD*. Nouveau fait f51 (un commit fait en HEAD détaché avance HEAD sans toucher à aucune branche).
- Nouvelle source `git-notes-2-36` (notes de version de Git 2.36, GitHub, lue le 2026-12-26), fait f70 : Git essaie de reconnaître un script non exécutable (126 ou 127 même sur les bons commits) et arrête tôt. Nouveau fait f71 (doc 2.52.0 : 126 et 127 sont des erreurs normales du script pour `bisect run`). Nouveau fait f44 (lk2009 : « The first bad commit could be any of: »).

### Changements
- [majeur] Fichier modifié avant la session : réécrit pour la session à la main. `start` et `bad` passent, `good v1.0` refuse de sortir le commit, la session est ouverte (`git status` : `You are currently bisecting`) ; `git bisect reset` répond `Already on 'main'` et garde `M prix.py` (relevé). Ajout de la raison de fond (la modification bloque Git, ou le suit dans chaque commit testé et fausse les tests).
- [majeur] Codes 126 et 127 : règle complète. La doc les compte comme « mauvais » (f71) ; depuis Git 2.36, Git essaie de reconnaître le script non exécutable et s'arrête tôt (f70) ; il relance le script sur le bon commit : même code, arrêt ; sinon, commit compté mauvais. Cette dernière partie est **constatée** (relevé « CODE 127 SUR UN SEUL COMMIT » : 127 sur « Page galerie », relance sur f783b6d qui rend 0, puis la recherche continue et trouve 2198cd0) ; les notes de version ne détaillent pas le mécanisme. L'erreur 2 dit « Git, depuis la version 2.36 » au lieu de « Git 2.54 ».
- [majeur] Codes 128 à 255 : la ligne du tableau dit « Git arrête `git bisect run`, mais la session reste ouverte », et la phrase sous le tableau dit de terminer avec `git bisect reset` (relevé : `error: bisect run failed: exit code 128 … is < 0 or >= 128`, puis `You are currently bisecting`). Renvoi lk2009 (f42).
- [majeur] Page versionnée : voir « Sources ».
- [mineur] « quatre commandes » → « trois commandes ».
- [mineur] `git blame` « peut t'aider » (f37).
- [mineur] « révision » défini avant la phrase sur 675 révisions.
- [mineur] Les deux phrases de méta-commentaire sous le tableau sont supprimées.
- [mineur] `skip` : « exactement », et Git donne une liste de candidats (f44).
- [mineur] Erreur 1 : étape intermédiaire ajoutée (« Message de remerciement », `good`), conforme au relevé.
- [mineur] Erreur 2 : phrase « Sous Ubuntu, la ligne `Permission denied` peut aussi contenir un `1:` » (forme émulée par le relecteur avec `dash`, non relevée sous Ubuntu : écrite au conditionnel « peut ») ; ajout du cas 127 (« la commande est introuvable : vérifie le chemin du script »).
- [mineur] **detached HEAD** en gras, catégorie A, défini avec le glossaire de Git, ajouté au Vocabulaire et au « Glossaire proposé » (décision de l'intégrateur). Promesse de renvoi vers la leçon reflog retirée ; à la place, `git branch note-bisect` avant `git bisect reset` garde un commit fait pendant la recherche (f51 + leçon `branches` + relevé : `[detached HEAD bfc4dc8]`, puis `git log --oneline -n 2 note-bisect` après le reset).
- [mineur] « état mal défini » rendu concret : en detached HEAD, sur un ancien commit, fichiers de cette version, `git status` le rappelle.
- [mineur] Mini-exercice 1 : « dix 2 multipliés entre eux (2 × 2 × … × 2) donnent 1 024 ».
- [mineur] Définition de « premier mauvais commit » (Vocabulaire et glossaire proposé) : « il l'a, et le commit juste avant lui ne l'a pas », compatible avec « il peut y en avoir plusieurs ».
- [mineur] `sed` sur macOS : phrase « Sur macOS, écris `sed -i '' 's/800/80/' prix.py` ».
- [mineur] Sortie de `git status` complétée (`nothing to commit, working tree clean`).
- [mineur] Schéma : anneau en pointillés autour du cercle de 2198cd0 ; numéros de test remontés (y = 68) pour ne pas chevaucher l'anneau ; texte alternatif complété. Rendu vérifié à 360 px.

### Coupes pour rester sous 2 000 mots
- Paragraphe « deuxième raison d'aimer `git bisect` » (f40, gardé dans `sources.yaml`), phrase « Pro Git en français parle de « recherche par dichotomie » », « Répondre à la main demande de l'attention… », « Le `git bisect reset` final ramène Aïcha sur `main` », « Ici, Git répond `Switched to branch 'main'` », « « Page galerie » est mauvais : le bug est né avant… », « Doubler le nombre de commits… », « Mieux : confie les réponses à un script… ».
- Mots : 1 954 dans la notion (mesure avec `nb_mots`/`sans_code` de `contenu.py`).

### Table des affirmations (lignes changées ou ajoutées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Avec `prix.py` modifié, `git bisect good v1.0` refuse… La session est pourtant ouverte… ta modification reste sur `main` » | relevé du 26 décembre 2026 |
| « Soit elle le bloque, soit elle le suit dans chaque commit testé et fausse les tests » | déduction (le relevé montre le blocage), sans renvoi |
| « on parle de **detached HEAD**… Un commit fait dans cet état avance `HEAD` sans toucher à aucune branche » | f50, f51 |
| « `git branch note-bisect` crée une branche sur ce commit » | leçon `branches` + relevé du 26 décembre 2026 |
| « tu restes dans un état mal défini : en detached HEAD, sur un ancien commit » | f33 + relevé (`git status`) |
| Tableau, `128` à `255` : « … la session reste ouverte » ; « Tout code hors des trois premières lignes arrête la recherche » | f42 (lk2009), f16 ; session ouverte : relevé |
| « La documentation les compte comme « mauvais » » | f71, f15 |
| « Depuis Git 2.36, Git essaie de reconnaître ce cas et s'arrête tôt » | f70 |
| « Il relance le script sur le bon commit. S'il y obtient le même code, il s'arrête ; sinon, il compte le commit comme mauvais » | constaté (relevés « ERREUR 2 » et « CODE 127 SUR UN SEUL COMMIT »), daté dans la leçon |
| « Il te donnera une liste de candidats à examiner » | f44 |
| Erreur 2, « Git, depuis la version 2.36, le relance sur le bon commit, obtient encore 126 et s'arrête » | f70 + relevé |
| Erreur 2, « Avec `127`, la commande est introuvable » | f18 |
| « Sous Ubuntu, la ligne `Permission denied` peut aussi contenir un `1:` » | relecteur (émulation avec `dash`), écrit avec « peut » ; non relevé sous Ubuntu |

### Corrections refusées
- [mineur facultatif] l. 196, « un script plus fin renverrait 125 » : non ajouté, faute de place sous 2 000 mots ; le tableau dit déjà que 125 sert à sauter un commit qu'on ne peut pas tester.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| bisect (le) | A | bissection (traduction française de la documentation de Git) ; `git bisect` | Session de recherche du premier commit qui a changé un comportement, en coupant l'historique en deux à chaque test (`git bisect start`, `good`, `bad`, `run`, `reset`) | « baï-sèkt » | 0.2 |
| detached HEAD (le) | A | HEAD détaché | État où `HEAD` désigne directement un commit, et non le nom d'une branche (pendant un bisect ou un rebase, par exemple) ; un commit fait dans cet état n'avance aucune branche | « di-tatcht hèd » | 0.2 |
| premier mauvais commit (le) | B | *first bad commit* | Commit qui introduit le comportement cherché : il l'a, et le commit juste avant lui ne l'a pas ; c'est celui que `git bisect` désigne à la fin (il peut y en avoir plusieurs dans un historique) | — | 0.2 |
| recherche dichotomique (la) | B | *binary search*, recherche binaire, recherche par dichotomie | Méthode de recherche qui divise par deux, à chaque étape, l'ensemble où l'on cherche | — | 0.2 |

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-8.md`.

### Changements
- Mineur 4 : sous le bloc de création du dépôt, un bloc de commandes `git log --oneline` et `python3 commande.py` précède maintenant leur sortie (relevé déjà gardé dans `audits/releves/depot-d-essai.txt`).
- Mineur 5 : le paragraphe sur 126 et 127 est réduit à deux phrases et un renvoi vers l'erreur « Permission denied » (renvois `doc-git-bisect` et `git-notes-2-36` gardés). La phrase sur l'arrêt (codes hors des trois premières lignes, puis `git bisect reset`) devient un paragraphe à part. Le détail « s'il y obtient 0, il compte le commit comme mauvais » (constaté) passe dans la cause de l'erreur 2.
- Gênant 1 (vérification) : aucun bloc à taper ne contient un hash du dépôt de Koffi et Aïcha (`v1.0` est un tag, identique chez Awa). La seule commande avec un hash est en ligne, `git show` : la phrase dit maintenant, avant la commande, de prendre l'identifiant donné à la fin de sa session (ici `2198cd0`, chez elle un autre).

### Refusé
- Aucun.
