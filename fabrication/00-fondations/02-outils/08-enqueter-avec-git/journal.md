# Journal du chapitre 8 « Enquêter avec Git » (0.2)

## Chapitre

- 2026-12-26 : chapitre lancé à la demande du mainteneur, dans la même conversation que le chapitre 7. Même méthode en parallèle que le pilote : un rédacteur `redacteur-lecon` par leçon (`blame`, `bisect`, `reflog`, `git-log-avance`, `git-grep`), lancés ensemble.
- Règles communes écrites avant la rédaction (`regles-communes.md`) : les 13 règles issues du chapitre 7, plus 3 règles propres au chapitre (historique daté sans faire régler les dates à Awa, hash courts dans la prose pour les téléphones, enquêter sans accuser), et une table des périmètres pour éviter les chevauchements.
- Contexte de chaque leçon : `traces/contexte.md`, produit par `contexte()` de `outils/production/produire.py`.
- Suite prévue : un `relecteur-expert` par leçon, corrections, cadre et assemblage, relecture Awa du chapitre, exercices `0.2-ex32` à `ex34`, QCM à partir de `0.2-q106`.

## Relectures expert des leçons (étape 8) — 2026-12-26

Un `relecteur-expert` indépendant par leçon, puis corrections par le rédacteur (contexte gardé), puis contrôles relancés par l'intégrateur.

| Leçon | Mots après corrections | Bloquants | Importants | Mineurs | Refusés | Contrôles après corrections |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 `blame` | 1 975 | 1 | 1 | 7 | 0 | `contenu.py` 0/0, 0 terme hors glossaire |
| 8.2 `bisect` | 1 954 | 0 | 4 | 17 | 1 (mineur facultatif, place) | `contenu.py` 0/0, 0 terme hors glossaire |
| 8.3 `reflog` | 1 849 | 0 | 4 | 9 | 0 | `contenu.py` 0/0, 0 terme hors glossaire |
| 8.4 `git-log-avance` | 1 966 | 0 | 3 | 6 | 0 | `contenu.py` 0/0, 0 terme hors glossaire |
| 8.5 `git-grep` | 1 948 | 0 | 5 | 12 | 1 (mineur facultatif, place) | `contenu.py` 0/0, 0 terme hors glossaire |

Décisions de l'intégrateur :

- **Règle commune 17** (documentation de la bonne version), ajoutée après le bloquant de `blame` : la page générale de git-scm.com décrit Git 2.98 ; `git blame` affiche 8 caractères jusqu'à 2.55. Les experts encore au travail en ont été prévenus ; toutes les leçons citent désormais les pages versionnées (2.53.0 ou la plus proche). Écarts trouvés : `--reset-when-found` de `git bisect` (absent de 2.53), `--follow[=merges]`, `--since` avec `today` et `--max-count-oldest` de `git log` (absents de 2.53, non cités).
- **Pro Git en français** se trompe sur `--author` combiné à `--grep` (erreur de traduction ; l'original anglais dit « and »). La leçon 8.4 suit la doc 2.53 et le relevé, sans citer la note fautive.
- **detached HEAD** est défini dans la leçon `bisect` (première fois qu'Awa le voit dans `git status`) ; la leçon `reflog` n'en parle pas.
- **Glossaire** (`docs/glossaire.md`, section « Outils du développeur ») : 9 termes ajoutés — `bisect`, `blame`, `committer`, `detached HEAD`, `pathspec`, `pickaxe`, `premier mauvais commit`, `recherche dichotomique`, `reflog`. Entrées corrigées : `fichier suivi` (« présent dans le dernier commit ou ajouté depuis avec `git add` », d'après Pro Git en français, page `277f3ce85b0279e7`) et `hash` (8 caractères dans `git blame` jusqu'à Git 2.55).

## Cadre et assemblage — 2026-12-26

Intégrateur : Claude Code (sous-agent). Consigne suivie : `outils/production/consignes/chapitre.md`. Modèle de forme : `../07-les-branches/cadre.mdx`. Règles : `regles-communes.md` (6, 14, 15, 16). Seuls faits permis : les 5 leçons et leurs `sources.yaml`. Aucune leçon, ni la fiche, ni le glossaire n'ont été modifiés.

### Ce que contient `cadre.mdx`

- Front matter : id "0.2", chapitre 8, titre « Enquêter avec Git », objectifs [O4], prérequis ["0.1"], brouillon, version 1, 2026-12-26.
- Objectifs : O4, libellé de la fiche, puis trois phrases courtes sur ce que le chapitre ajoute (fouiller l'historique, trouver qui a changé une ligne et quel commit a cassé un calcul, chercher un texte, retrouver un commit effacé).
- Prérequis : chapitre 6 (commits, `git log`, `git show`, `git reset`, tags), chapitre 7 (branches, `git stash`), chapitres 1 à 4 (`grep`, `sed`, jokers, scripts shell), aucun compte ni dépense.
- Pourquoi (218 mots avec la liste, mesure `contenu.nb_mots`) : le savon à 9 000 FCFA du 20 décembre (leçon `blame`), le total faux (`bisect`), le commit effacé trop vite (`reflog`), puis les questions de l'enquête et la liste des 5 leçons. Une phrase « comprendre et réparer, jamais un coupable » (règle 16).
- Une `<Note>` avant `{/* NOTIONS */}` (règle 6) : relevés du 26 décembre 2026 avec Git 2.54 ; Ubuntu 26.04 de la formation, où `git --version` affichait `git version 2.53.0` au module 0.0 (leçon `installer-git`) ; lignes `hint:` qui peuvent manquer ou changer ; messages en français si Ubuntu est en français. Second paragraphe (règle 14) : dépôt de Koffi et Aïcha daté du 1er au 20 décembre 2026, dates du jour et hash différents chez Awa, nom et adresse d'Awa pour les commits faits sans `--author`.
- 6 erreurs fréquentes, chacune avec « À relire », un résumé de 10 points (la consigne de l'intégrateur disait 8 à 12 ; `contenu.py` alerte au-delà de 10), le seul `<Vocabulaire>` du chapitre (14 termes), 5 sources.

### D'où viennent les erreurs citées

| Erreur du cadre | Leçon d'origine | Message | Renvoi |
| --- | --- | --- | --- |
| fatal: not a git repository | `git-grep` (« Les fichiers que git grep ne voit pas », erreur « prix.py manque ») ; `blame` (erreur `no such path`) | relevé du 26 décembre 2026 (leçon `git-grep`) | aucun |
| Le hash de la leçon ne marche pas chez toi | rappels « chez toi, les hash seront différents » des 5 leçons ; `blame` (« Le ^ du commit de départ », « 7 premiers caractères suffisent ») | aucun message de Git cité (symptôme seulement) | aucun |
| HEAD detached at f783b6d | `bisect` (« Vérifier, puis terminer avec git bisect reset ») | relevé du 26 décembre 2026 | `pro-git-deboguer`, `doc-gitglossary`, `doc-git-bisect` |
| git log --since et --until n'affichent rien chez toi | `git-log-avance` (exemple 1, dernier paragraphe ; mini-exercice 2) | symptôme seulement | aucun |
| La recherche ne trouve rien, alors que le texte est là | `git-grep` (erreurs « non suivi » et « pathspec sans guillemets ») ; `git-log-avance` (`--grep="Prix"`, erreur `-S`/`-G`) | symptôme seulement | `doc-git-grep` |
| fatal: ambiguous argument 'produits.md' | `git-log-avance` (« Filtrer par fichier ») ; `reflog` (exemple 2, `git reflog show page-galerie`) | relevés du 26 décembre 2026 | `doc-git-branch` |

Aucune sortie nouvelle : chaque message est recopié d'une leçon. Les corrections ne reprennent que des commandes montrées dans les leçons. Les 5 notes du cadre ont le texte exact de leur première définition dans les leçons (aucune alerte de l'assemblage ne vient du cadre).

### Vocabulaire

14 termes en gras dans les leçons, recopiés de `docs/glossaire.md` (catégorie, « Se dit aussi », définition, prononciation), par ordre alphabétique : bisect, blame, code de sortie, committer, detached HEAD, fichier suivi, motif, pathspec, pickaxe, premier mauvais commit, recherche dichotomique, reflog, untracked, working tree. Termes B sous leur forme française (code de sortie, fichier suivi, motif, premier mauvais commit, recherche dichotomique), termes A en anglais. Aucun terme absent du glossaire. HEAD n'est pas repris (comme au chapitre 7).

### Assemblage et contrôles

- `~/.venvs/ai-engineer/bin/python fabrication/scripts/assembler.py 0.2 8` : `00-fondations/02-outils/cours/08-enqueter-avec-git.mdx`, 5 schémas copiés dans `00-fondations/02-outils/assets/` (`blame`, `bisect`, `reflog`, `git-log-avance`, `git-grep`). 6 alertes `source-deux-definitions`, toutes venues des leçons : `doc-git-commit`, `doc-git-log`, `doc-gitrevisions`, `doc-git-show` (`blame` ou `reflog` contre `git-log-avance`), `doc-gitglossary`, `doc-git-config` (`bisect` ou `git-log-avance` contre `git-grep`). La première définition est gardée : `blame` cite donc la page générale de `git-log`, `git-commit` et `git-show` à la place des pages 2.53.0 de `git-log-avance`. À harmoniser dans les leçons (règle 17).
- `outils/contenu.py … --executer` : premier passage 0 bloquant, 2 alertes (12 points de résumé ; 6 phrases de plus de 20 mots, toutes dans le cadre). Corrigé dans le cadre : résumé ramené à 10 points, phrases coupées. Passage final : **0 bloquant, 0 alerte**.
- Un seul `<Vocabulaire>` dans le chapitre assemblé.
- Longueur : 11 535 mots de prose (hors code, front matter, notes de bas de page, balises et textes alternatifs ; mesure `contenu.nb_mots` sur `contenu.sans_code`), sous les 16 000 du guide.
- `visuel.py` non lancé (fait par l'intégrateur).

### Doutes

- `motif` : le glossaire donne la prononciation « pa-teurne », celle de *pattern*, et une définition tournée vers les regex Python (`r"\d{4}"`). Recopiés tels quels ; la leçon `git-grep` emploie le mot au sens « texte ou forme de texte cherché ».
- `code de sortie` : la définition du glossaire (module 0.1) parle de `sys.exit()` et de « `1` à `127` pour erreur » ; au chapitre 8, `125` veut dire « sauter » pour `git bisect run`. Recopiée telle quelle.

## Contrôles de l'intégrateur après l'assemblage — 2026-12-26

- **Doublons de sources** : l'assemblage signalait 6 alertes `source-deux-definitions`. Le chapitre aurait cité la page générale de git-scm.com pour `git-commit`, `git-log`, `git-show` (leçon `blame`) et `gitglossary` (leçon `git-grep`), contre la règle 17. Chaque citation concernée a été retrouvée mot pour mot dans la page versionnée en cache, puis la source et la note ont été alignées sur la page `/2.53.0` (journaux de `blame` et `git-grep`). Les notes `gitrevisions` (`reflog`) et `git-config` (`git-grep`) reprennent mot pour mot celles de `git-log-avance`.
- **git-grep** : la page `git-scm.com/docs/git-grep/2.45.0` (valable de 2.45.1 à 2.54.1) a été lue avec `lire_page.py` (cache `c97743f85d8b4ce0`) ; les 17 citations y sont ; la leçon et le cadre la citent. Le chapitre assemblé ne cite plus aucune page générale de git-scm.com.
- **Réassemblage** (`fabrication/scripts/assembler.py 0.2 8`) : aucun constat. `contenu.py --executer` sur le chapitre : 0 bloquant, 0 alerte ; un seul `<Vocabulaire>` ; ≈ 11 535 mots de prose (sous les 16 000).
- **Test visuel** (`visuel.py 0.2 --chapitre 8`, charge ≈ 16) : 0 bloquant, 0 alerte. Captures regardées : sorties de `git blame` qui défilent dans leur bloc sans faire défiler la page, schéma de `blame` lisible à 360 px, texte de `bisect` lisible. Détail de mise en page (sans gravité) : sur téléphone, le titre « Viser quelques lignes : l'option -L » se coupe entre « - » et « L ».
- **Relecture Awa** du chapitre lancée (sous-agent `relecteur-eleve`).

## Cadre — corrections après la relecture élève — 2026-12-26

Correction du mineur 11 de `relecture-eleve-chapitre-8.md` : la section « Erreurs fréquentes » répétait les leçons.

- Encadrés `<Erreur>` : 6 avant, 4 après. Chacun ne garde que le symptôme ou le message, une ou deux phrases de correction, puis « À relire ». Les explications des causes, déjà données dans les leçons, sont coupées.
- Gardés et resserrés : `fatal: not a git repository`, « Un hash recopié de la leçon ne marche pas » (hash et ^), `fatal: ambiguous argument 'produits.md'` (fichier et branche supprimée, deux leçons), « La recherche ne trouve rien » (les quatre pièges en une phrase).
- Retirés, car la leçon les traite déjà en détail : `HEAD detached at f783b6d` (leçon 8.2) et `--since` et `--until` vides chez toi (leçon 8.4, exemple 1).
- Notes : `[^doc-git-grep]` gardée, dans sa version corrigée par l'intégrateur (page 2.45.0). Les notes `pro-git-deboguer`, `doc-gitglossary`, `doc-git-bisect` et `doc-git-branch` ne servaient plus dans le cadre : elles sont retirées (les leçons les définissent toujours).
- Mots de prose du cadre (même mesure que plus haut) : 1 737 avant, 1 196 après. Dans la section des erreurs : 716 avant, 175 après. Aucune phrase de plus de 20 mots (compté par script).
- Non touchés : `<Vocabulaire>`, leçons, `cours/`. Assembleur non lancé, à la demande de l'intégrateur.

## Glossaire après la relecture élève — 2026-12-26

- Mineur 12 d'Awa : `code de sortie` (défini au module 0.1 avec `sys.exit()` seulement) et `motif` (défini avec une regex et la prononciation de *pattern*) sont généralisés dans `docs/glossaire.md`, et le `<Vocabulaire>` du cadre reprend les nouvelles définitions mot pour mot.

## Relecture élève du chapitre (étape 7) — 2026-12-26

- Rapport : `relecture-eleve-chapitre-8.md`. 0 bloquant, 1 gênant, 11 mineurs ; 10/10 mini-exercices réussis sans indice ; les 5 blocs de création de dépôt fonctionnent.
- Gênant 1 (hash du cours dans des blocs à taper, lignes 177, 221, 856, 1145, 1189, 1537) : chaque rédacteur a placé la consigne « remplace … par ton hash » **avant** le bloc concerné (blame, reflog, git-log-avance, git-grep ; bisect n'avait pas de tel bloc). Le `git show … > catalogue-avant.md` de 8.4, qui créait un fichier vide, est retiré.
- Mineurs 2 à 10 : appliqués dans les leçons (journaux des leçons, parties « Corrections (relecture élève) »). Mineur 6 (reflog) : sortie gardée, avec une phrase qui dit que la seconde ligne dépend de ce que Koffi a fait avant (relever à nouveau aurait changé tous les hash du mini-exercice).
- Mineur 11 : encadrés `<Erreur>` du cadre ramenés de 6 à 4, section de 716 à 175 mots (cadre 1 737 → 1 196 mots).
- Mineur 12 : `code de sortie` et `motif` généralisés dans le glossaire et dans le `<Vocabulaire>` du cadre.
- Après corrections : 5 leçons à 0/0 (`contenu.py --executer`), réassemblage sans constat, chapitre 0/0, un seul `<Vocabulaire>`, aucune page générale de git-scm.com citée, `visuel.py 0.2 --chapitre 8` 0/0, `contenu.py 0.2` 0 bloquant (13/65 notions restent à écrire), `contenu.py 0.1` 0 bloquant.

## QCM chapitre 8 — 2026-12-26

Rédacteur : Claude Code (sous-agent). Consigne suivie : `outils/production/consignes/qcm.md`, `docs/guide-pedagogique.md` § 7. Matière : les 5 leçons (`blame`, `bisect`, `reflog`, `git-log-avance`, `git-grep`), lues en entier dans leur `lecon.mdx`, et le journal de `git-log-avance` (écarts entre Git 2.53 et 2.98).

Fichier : `00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml` (module "0.2", chapitre 8, tirage 5, seuil 0.8, brouillon, 2026-12-26).

- **Questions** : 18, de `0.2-q106` à `0.2-q123`, toutes `unique`, 4 choix, objectif O4.
- **Par notion** : blame 3, bisect 4, reflog 4, git-log-avance 4, git-grep 3.
- **Difficulté** : niveau 1 : 5 ; niveau 2 : 9 ; niveau 3 : 4 (lecture d'une sortie de `git blame` avec ^ et « Not Committed Yet », script de `git bisect run` quand Python plante, reflog après `git branch -D`, `--author` combiné à deux `--grep`).
- **Position de la bonne réponse** : a 4, b 5, c 5, d 4.
- **Longueur** : la bonne réponse n'est le choix le plus long (ni à égalité) dans aucune question (0/18, compté par script).
- **Scénarios** : *(phrase inexacte, corrigée après la relecture expert : voir la partie suivante)* aucun repris d'un exemple ou d'un mini-exercice. Nouveaux fichiers (`tarifs-livraison.md`, `facture.py`, `recettes.md`, `idees-noel.md`, `pages/livraison.md`), nouveaux prix (livraison 1 000 à 3 500 FCFA, huile à 3 200 FCFA, pommade à 6 400 FCFA les 4 pots, coffret à 2 200 FCFA), nouvelles branches (`page-recettes`, `recup`), tag `v2.0`. Hash inventés, 7 caractères dans les phrases, 8 dans les sorties de `git blame`.
- **Distracteurs** tirés des erreurs des leçons : ^ recopié dans `git show`, dernier auteur pris pour le premier, zéros de « Not Committed Yet » pris pour un hash, `-L 3, 3` avec espace, `-w` oublié ; `good` et `bad` inversés, ordre de `git bisect start <mauvais> <bon>`, codes 0, 1, 125 et 128 à 255, plantage compté « sauté », `git bisect reset` oublié (detached HEAD) ; `-D` cru destructeur, `HEAD@{0}` pris pour le commit perdu, `reset --hard` cru récupérable sans commit, reflog d'un autre PC, hash recopié d'un autre dépôt, numéros `HEAD@{n}` qui glissent ; `-S` contre `-G`, `--grep` contre le contenu, `--` oublié, `--follow` à deux chemins, `git show commit fichier` contre `commit:fichier` ; `git grep` et fichier non suivi, pathspec qui n'ajoute rien, `*` du pathspec, `-i` oublié, pathspec sans guillemets.
- **Pièges évités** : aucune question sur Git 2.56 ou plus (8 caractères de hash de `git blame` jusqu'à 2.55, pas de `--reset-when-found`), ni sur `--follow[=merges]`, `today` dans `--since` ou `--max-count-oldest`. Aucune question ne mélange `%as` et `--since`. Codes 126 et 127 de `git bisect run` (détection depuis Git 2.36) laissés de côté.
- Phrases des énoncés et des explications : 20 mots au plus (compté par script, code en ligne compté pour un mot). Chaque explication commence par « Juste. » ou « Faux. ». Aucune occurrence de « commiter ». `jsonschema` 4.26.0 importable dans `~/.venvs/ai-engineer`.

Validation :

```text
$ python outils/qcm.py 00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml --valider
== QCM 0.2
  → RÉUSSI : 0 bloquant(s), 0 alerte(s)

$ python outils/qcm.py 00-fondations/02-outils --valider --rediges
== QCM 0.2
  ! alerte brouillon : 8/10 chapitres rédigés. Validation partielle.
  → RÉUSSI : 0 bloquant(s), 1 alerte(s)
```

Sans `--rediges`, la validation du module garde le bloquant `objectif-peu-evalue : O6 : 0 question(s)`, déjà présent : les chapitres 9 et 10 (O6) n'ont pas encore de QCM. Aucun identifiant en double dans `qcm/` (123 questions dans 8 fichiers).

### Doutes

- q115 : « sur un autre PC, les mêmes commandes donnent d'autres hash » s'appuie sur les phrases « Chez toi, les hash seront différents » des leçons, sans en donner la cause (auteur, date).
- q120 a : `git show 3a8f1c2 -- tarifs-livraison.md` (avec `--`) ; la leçon montre la forme sans `--`. Le comportement est le même (diff limité au fichier), mais l'expert peut préférer la forme exacte de la leçon.
- q121 c : « un pathspec n'ajoute pas les fichiers non suivis » est une déduction de « un pathspec limite les chemins traités », non une phrase des leçons.

## Correction du chapitre 6 signalée par l'expert du QCM — 2026-12-26

- Le chapitre 6 (`cours/06-git-sur-ton-pc.mdx`, leçon `premier-commit`) disait seulement que le hash vient « du contenu des fichiers et de la structure du dépôt ». Pour un commit, c'est incomplet : une apprenante en conclurait que les mêmes commandes donnent les mêmes hash, ce que contredit tout le chapitre 8.
- Ajout, dans la leçon `06-git-sur-ton-pc/premier-commit/lecon.mdx` et dans le chapitre 6 assemblé : « Pour un commit, Git compte aussi l'auteur, la date et le message. Chez toi, les mêmes commandes donnent donc un autre hash ». Source : Pro Git en français, « Les objets de Git » (lue le 2026-12-26, cache `4693462b11e70552`), fait f19 ajouté à `sources.yaml` avec la citation « Vous obtiendrez une valeur de hash différente à cause d’un moment de création et d’une information d’auteur différents. »
- Contrôles : `sources.py` 0 bloquant ; `contenu.py` leçon et chapitre 6 : 0 bloquant, 1 alerte (phrase de 21 mots déjà présente avant).

## QCM chapitre 8 — corrections après relecture expert — 2026-12-26

Rapport : `audits/relecture-qcm-expert.md` (0 bloquant, 4 importants, 5 mineurs). Tous les points sont appliqués, aucun n'est refusé.

| Point | Question | Décision |
| --- | --- | --- |
| I1 | q115 b | Appliqué, sans fait nouveau. Énoncé : « créent chacun, sur leur PC, le même dépôt d'essai » (« avec les mêmes commandes » retiré). Choix : « Ce hash est celui du dépôt d'Aïcha ». Explication : « Le dépôt de Koffi a ses propres commits et ses propres hash. Il doit lire le sien dans son reflog. » |
| I2 | q112 b | Appliqué d'après le relevé de l'expert : « `good` répond à un test pendant la recherche. Elle est finie : il n'y a plus rien à tester. » |
| I3 | q106 c | Appliqué : « Cette sortie prouve que Koffi a écrit la ligne 2 le premier ». |
| I4 | q108, q114, q117, q121, q123 | Appliqué sur les cinq questions (détails ci-dessous). La phrase du journal « aucun scénario repris » est marquée inexacte : au premier passage, ces cinq questions transposaient un cas des leçons. |
| M1 | q120 a | Appliqué : le `--` est gardé. Explication : « Git montre au plus le diff de ce fichier dans ce commit. Jamais le fichier entier. » |
| M2 | q121 c | Sans objet : q121 est réécrite (I4), ce choix n'existe plus. |
| M3 | q123 b | Sans objet : q123 est réécrite (I4), ce choix n'existe plus. |
| M4 | q108 c | Sans objet : q108 est réécrite (I4). |
| M5 | q106 b | Appliqué : « La ligne 4 n'est encore dans aucun commit » ; explication « marquent une ligne pas encore enregistrée dans un commit ». |

Réécritures (I4), toutes avec des faits des leçons :

- **q108** (blame) : le commit `7e41b09` d'Aïcha ajoute des espaces **et** change « Sokodé » en « Sokode ». Question : à quel commit `git blame -w` attribue la ligne 3 ? Bonne réponse : `7e41b09`, car `-w` n'ignore que les espaces (leçon `blame` : « Un commit qui change aussi une lettre garde la ligne »). Distracteurs : le commit de Koffi, le premier commit marqué ^, « `-w` cache les lignes ».
- **q114** (reflog) : contraste proposé par l'expert. `git reset --hard HEAD~1` efface un commit et une modification de `contact.md` jamais passée par `git add`. Bonne réponse : « Le commit « Recettes du marché » seulement ». Distracteurs : les deux, la modification seulement, rien.
- **q117** (git-log-avance) : trois commits sur la ligne de l'huile (création, changement de tarif, suppression). Question : quels commits affiche `-S "Huile"` ? Bonne réponse : la création et la suppression (leçon : `-S` garde les commits qui ajoutent ou retirent le texte). Distracteurs : les trois (réponse de `-G`), la création seule, le changement de tarif seul. Non rejoué avec Git.
- **q121** (git-grep) : un fichier suivi, un non suivi, un ignoré. Question : où `git grep --untracked` trouve le texte ? Bonne réponse : le suivi et le non suivi (leçon : les fichiers ignorés restent de côté). Non rejoué avec Git.
- **q123** (git-grep) : il faut maintenant prévoir la sortie, et non plus réparer. `README.md` et `tarifs.md` à la racine, `pages/livraison.md`, tous suivis avec 1500. Question : que donne `git grep -n 1500 -- *.md` ? Bonne réponse : les lignes des deux fichiers de la racine (leçon : le shell remplace `*.md` par les fichiers du dossier courant). Non rejoué avec Git.

Autres changements :

- Places des bonnes réponses gardées à a 4, b 5, c 5, d 4. q108 passe de d à a, q114 de a à d, q117 reste en a, q121 reste en d, q123 reste en a.
- Difficulté : q123 passe de 1 à 2 (prévoir une sortie), q112 de 2 à 1 (lire un message de `git status`). Total inchangé : niveau 1 : 5 ; niveau 2 : 9 ; niveau 3 : 4.
- Longueur : la bonne réponse n'est le choix le plus long (ni à égalité) dans aucune question (0/18, recompté par script). q123 b allongé pour casser une égalité.
- Phrases : 20 mots au plus dans les énoncés, les listes, les choix et les explications. Chaque explication commence par « Juste. » ou « Faux. » (recompté par script).
- À signaler au mainteneur (hors QCM, non modifié) : d'après l'expert, `cours/06-git-sur-ton-pc.mdx`, ligne 518, dit que le hash est calculé « à partir du contenu des fichiers et de la structure du dépôt ». Pour un commit, il couvre aussi le parent, l'auteur, le committer, les dates et le message.

Validation :

```text
$ python outils/qcm.py 00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml --valider
== QCM 0.2
  → RÉUSSI : 0 bloquant(s), 0 alerte(s)

$ python outils/qcm.py 00-fondations/02-outils --valider --rediges
== QCM 0.2
  ! alerte brouillon : 8/10 chapitres rédigés. Validation partielle.
  → RÉUSSI : 0 bloquant(s), 1 alerte(s)
```

Aucun identifiant en double dans `qcm/`.
