# Relecture expert du QCM du chapitre 8 (étape 8) — 2026-12-26

Fichier relu : `00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml` (18 questions, `0.2-q106` à `0.2-q123`).
Matière : les 5 `lecon.mdx` du chapitre, le chapitre assemblé `00-fondations/02-outils/cours/08-enqueter-avec-git.mdx`,
`regles-communes.md` (règle 17 : Git 2.53), `outils/production/consignes/qcm.md`.

## Contrôles lancés

- `~/.venvs/ai-engineer/bin/python outils/qcm.py 00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml --valider` :
  `RÉUSSI : 0 bloquant(s), 0 alerte(s)` (schéma vérifié avec jsonschema). Avec le `python` du système,
  jsonschema manque : le schéma n'est pas vérifié (1 alerte).
- Script de comptage : aucune phrase de plus de 20 mots dans les énoncés, choix et explications ;
  aucune occurrence de « commiter » ou « commité » ; la bonne réponse n'est jamais le choix le plus long.
  Places : a 4, b 5, c 5, d 4. Notions : blame 3, bisect 4, reflog 4, git-log-avance 4, git-grep 3.
  Objectif O4 et notions conformes à `fiche.md` (lignes 98 à 102).
- Termes employés (pathspec, detached HEAD, motif, fichier suivi, untracked, hash, diff, tag, reflog,
  blame, bisect, code de sortie) : tous présents dans `docs/glossaire.md`.
- Comportements rejoués avec **Git 2.54.0** (macOS, `TZ=UTC`, configuration vide), dans
  `/private/tmp/claude-501/s/900893334087/scratchpad/qcm8/` :
  - q106 : `git blame` sort exactement le format montré : 8 caractères, `^` + 7, `00000000 (Not Committed Yet …`.
    Il aligne aussi « Aïcha Diallo » et « Koffi Mensah » sur « Not Committed Yet » (6 espaces avant la date).
    Une ligne déjà passée par `git add`, sans commit, affiche aussi « Not Committed Yet ».
  - q107 : `git show ^<hash>` n'affiche rien, code 0.
  - q108 : `git blame -L 3, 3 f` donne `fatal: bad revision '3'` ; `-L 3` va jusqu'à la fin ; `-w` rend la ligne
    au commit d'origine quand le commit suivant n'a ajouté qu'une espace.
  - q109 : `git bisect start v2.0 HEAD` refuse : `Some good revs are not ancestors of the bad rev.`
  - q111 : avec une faute de syntaxe, le script de l'énoncé renvoie `1`.
  - q112 : `git status` en pleine session donne les trois lignes de l'énoncé. `git bisect good` **après** la fin
    ne relance aucune recherche (voir I2).
  - q113 : `git reflog -4` après `git branch -D` d'une branche à deux commits donne le format de l'énoncé.
    `git branch page-recettes <hash du 2e commit>` retrouve les deux commits.
  - q115 : `git branch recup 7c2e9b4` donne `fatal: not a valid object name: '7c2e9b4'`. Entre guillemets, un hash marche aussi.
  - q116 : après le reset, deux `git switch` font passer le commit perdu de `HEAD@{1}` à `HEAD@{3}`.
  - q117 : `-S "Huile"` et `-S "Huile de karité"` ne trouvent que la création, `-G "Huile"` trouve aussi
    « Tarifs de janvier », `--grep="Huile"` et `-- Huile` ne trouvent rien.
  - q118 : `--author="Aïcha" --grep="Tarif" --grep="Photos"` sort les deux commits d'Aïcha.
  - q119 : `--follow` remonte au-delà du renommage. Sans `--`, l'ancien nom donne `fatal: ambiguous argument`.
    Avec deux chemins, `--follow` donne `fatal: --follow requires exactly one pathspec`.
  - q120 : `git show <c> -- f` et `git show <c> f` font la même chose (voir M1).
  - q121 : `git grep -n "2 200"` et `git grep -n "2 200" -- '*.md'` ne trouvent rien (code 1). `--untracked` trouve la ligne.
  - q122 : la sortie de l'énoncé est exacte. Sans `-i`, seule la ligne de `pages/recettes.md` reste.
  - q123 : sans guillemets, rien (code 1), avec ou sans `--`, `--untracked` ou `-w`. Avec `'*.md'`, `pages/livraison.md:1:1500`.

Toutes les bonnes réponses sont justes dans Git 2.54, et cohérentes avec les leçons et le chapitre assemblé.
Rien de propre à Git 2.56 ou plus : q106 et q107 suivent bien la règle des 8 caractères de 2.53.

## Bloquant

Aucun.

## Important (4)

### I1. q115, choix b : la cause donnée est fausse, et absente des leçons

- Texte actuel : « Juste. Sur un autre PC, les mêmes commandes donnent d'autres hash. Koffi doit lire le sien dans son reflog. »
- Défaut : la cause n'est pas le PC. Sur un même PC, les mêmes commandes lancées une minute plus tard donnent
  aussi d'autres hash. Le hash d'un commit dépend aussi du nom, de l'adresse et de la date du commit.
  Les leçons ne le disent pas : elles disent seulement « Chez toi, les hash seront différents ».
  Pire, le chapitre 6 (`cours/06-git-sur-ton-pc.mdx`, ligne 518) dit que Git calcule le hash « à partir du contenu
  des fichiers et de la structure du dépôt ». Une apprenante qui raisonne bien en conclut que les mêmes commandes
  donnent les **mêmes** hash. L'énoncé (« avec les mêmes commandes ») la pousse vers le choix a ou d.
- Correction proposée (au choix) :
  1. **Sans ajouter de fait aux leçons.** Énoncé : retirer « avec les mêmes commandes ». Écrire « Aïcha et Koffi
     créent chacun, sur leur PC, le même dépôt d'essai ». Choix b : « Ce hash est celui du dépôt d'Aïcha, pas du sien ».
     Explication : « Juste. Le dépôt de Koffi a ses propres commits et ses propres hash. Il doit lire le sien dans son reflog. »
  2. **Avec un fait sourcé ajouté à la leçon `reflog`** (ou corrigé au chapitre 6), par exemple depuis Pro Git,
     « Les objets de Git » : un commit contient l'auteur, le committer et leurs dates. Explication :
     « Juste. Le hash dépend aussi du nom, de l'adresse et de la date du commit. Chez Koffi, ils diffèrent. »
- Hors QCM, à signaler au mainteneur : la phrase du chapitre 6, ligne 518, est incomplète pour un commit.
  Le hash d'un commit couvre aussi le parent, l'auteur, le committer, les dates et le message.

### I2. q112, choix b : l'explication décrit un comportement que Git n'a pas

- Texte actuel : « Faux. Cette réponse continuerait la recherche. Or l'enquête est finie : il faut fermer la session. »
- Preuve (Git 2.54) : après la fin, `git bisect good` ne relance rien. Si `HEAD` est sur le premier mauvais commit,
  Git répond `<hash> was both good and bad` (code 1). Si `HEAD` est sur un commit bon, il réaffiche le même
  `… is the first bad commit`. Dans les deux cas, la session reste ouverte.
- Correction proposée : « Faux. `good` répond à un test pendant la recherche. Elle est finie : il n'y a plus rien à tester. »

### I3. q106, choix c : un distracteur qui n'est pas faux, seulement invérifiable

- Texte actuel : « Koffi est le premier à avoir écrit la ligne 2 », explication « Faux. `git blame` montre le dernier
  commit qui a modifié la ligne. Quelqu'un a pu l'écrire avant lui. »
- Défaut : la phrase peut être vraie (rien n'indique que la ligne 2 existait avant `9d03e7a`). L'explication
  le reconnaît : « a pu ». Pour la question « Quelle phrase est juste ? », un distracteur doit être faux,
  pas seulement non prouvé (consigne : une seule bonne réponse défendable).
- Correction proposée : texte « Cette sortie prouve que Koffi a écrit la ligne 2 le premier ». Explication :
  « Faux. `git blame` montre le dernier commit qui a modifié la ligne. Quelqu'un a pu l'écrire avant lui. »

### I4. Plusieurs scénarios transposent un cas des leçons, alors que le journal dit le contraire

- Constat : le journal (partie « QCM chapitre 8 ») écrit « Scénarios : aucun repris d'un exemple ou d'un mini-exercice ».
  Les fichiers et les prix changent, mais le mécanisme, les rôles et la bonne réponse sont ceux d'un cas des leçons :
  - q108 reprend l'exemple 3 de `blame` : un commit d'Aïcha n'ajoute qu'une espace, la ligne est de Koffi, la réponse est `-w` ;
  - q114 reprend l'encadré Erreur « Le reflog ne montre pas ma modification » (Koffi, modification sans commit,
    `git reset --hard HEAD` « pour annuler autre chose », presque mot pour mot) ;
  - q117 reprend l'encadré Erreur « git log -S ne trouve pas la correction du prix » (`-S` contre `-G` sur une ligne modifiée) ;
  - q121 et q123 reprennent les deux premiers encadrés Erreur de `git-grep` (fichier non suivi, pathspec sans guillemets).
  Ces questions testent surtout la mémoire d'un cas lu, pas la compréhension (consigne `qcm.md`).
- Correction proposée : réécrire au moins q108 et q114 pour qu'elles demandent un raisonnement nouveau,
  avec des faits déjà dans les leçons :
  - q108 : le commit `7e41b09` « Aligner les prix » a ajouté des espaces **et** changé « Sokodé » en « Sokode ».
    Question : « À quel commit `git blame -w` attribue-t-il la ligne 3 ? ». Bonne réponse : toujours à `7e41b09`,
    car `-w` n'ignore que les espaces (leçon `blame`, ligne 159 : « Un commit qui change aussi une lettre garde la ligne »).
  - q114 : un contraste. « Avec `git reset --hard HEAD~1`, Koffi a perdu le commit « Recettes du marché » et une
    modification de `recettes.md` enregistrée par Ctrl+S, sans `git add`. Que peut lui rendre le reflog ? »
    Bonne réponse : « Le commit seulement ». Distracteurs : les deux ; la modification seulement ; rien.
  - Corriger la phrase du journal : « scénarios transposés de cas des leçons pour q108, q114, q117, q121 et q123 ».

## Mineur (5)

### M1. q120, choix a : l'explication promet un diff qui peut ne pas exister ; le `--` est à garder

- Texte actuel : « Faux. Avec une espace, Git affiche le commit et son diff, limité à ce fichier. Pas le fichier entier. »
- Preuve (Git 2.54) : `git show <commit> -- tarifs-livraison.md` et `git show <commit> tarifs-livraison.md` font la même chose.
  Si ce commit a modifié le fichier : en-tête, message et diff de ce seul fichier. S'il ne l'a pas modifié : **rien**, code 0.
  L'énoncé ne dit pas si `3a8f1c2` a modifié le fichier.
- Point douteux du rédacteur, tranché : le `--` est juste. Avec ou sans lui, le comportement est le même.
  La leçon conseille de mettre `--` devant un nom de fichier, ce qui rend le distracteur plus plausible. À garder.
- Correction proposée : « Faux. Git montre au plus le diff de ce fichier dans ce commit. Jamais le fichier entier. »

### M2. q121, choix c : déduction acceptable, à formuler plus près de la leçon

- Texte actuel : « Faux. Un pathspec limite la recherche. Il n'ajoute pas les fichiers non suivis. »
- Point douteux du rédacteur, tranché : la phrase est juste (relevé : `git grep -n "2 200" -- '*.md'` ne trouve rien, code 1).
  Elle découle de la leçon : « un motif qui limite les chemins traités » et « `git grep` cherche dans chaque fichier suivi ».
  On peut la garder telle quelle.
- Correction facultative, plus explicite : « Faux. Un pathspec trie parmi les fichiers suivis. Il n'en ajoute aucun. »

### M3. q123, choix b : « toujours » est ambigu, et trop fort

- Texte actuel : « Faux. Le shell remplace toujours `*.md` par les fichiers du dossier courant. `pages/livraison.md` manque encore. »
- Défaut : « toujours » peut se lire « dans tous les cas ». Or bash laisse `*.md` tel quel quand aucun fichier
  du dossier ne correspond. Le sens voulu est « là encore ».
- Correction proposée : « Faux. Sans `--`, le shell remplace quand même `*.md` par les fichiers du dossier courant. `pages/livraison.md` manque encore. »

### M4. q108, choix c : phrase coupée en deux

- Texte actuel : « Faux. Tu verrais les espaces ajoutées par Aïcha. Mais pas le commit qui a ajouté la ligne au départ. »
- Correction proposée : « Faux. Tu verrais les espaces ajoutées par Aïcha, pas le commit qui a écrit la ligne au départ. » (17 mots)
  Sans objet si q108 est réécrite (I4).

### M5. q106, choix b : préciser « sur le disque » (facultatif)

- Texte actuel : « La ligne 4 a changé sur le disque, sans commit ».
- Constat : juste, mais une ligne passée par `git add` sans commit affiche aussi « Not Committed Yet »
  (relevé). La réponse reste la seule défendable : à garder. Pour coller à la leçon (« modifiée sur le disque,
  mais pas encore enregistrée dans un commit »), on peut écrire « La ligne 4 n'est encore dans aucun commit ».

## Faits non vérifiés

- Les comportements et messages ont été rejoués avec Git 2.54.0 seulement, pas avec Git 2.53 (la version d'Awa).
  C'est le cas de `fatal: not a valid object name: '…'`, `fatal: --follow requires exactly one pathspec`,
  `fatal: bad revision '3'`, `… was both good and bad`, de l'alignement des noms dans `git blame` et du refus
  de `git bisect start v2.0 HEAD`. Les pages 2.53 citées par les leçons ne montrent aucun écart. Aucun changement
  n'est attendu entre 2.53 et 2.54, mais je ne l'ai pas prouvé.
- Le comportement de PowerShell avec `HEAD@{1}` sans guillemets (q115, choix d) n'a pas été rejoué : il vient
  de la leçon `reflog` (Pro Git).
