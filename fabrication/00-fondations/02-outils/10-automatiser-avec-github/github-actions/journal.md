# Journal de la leçon 0.2/github-actions

## Recherche — 2026-12-26

### Décisions
- Docs de GitHub en anglais seulement (règle 18), déjà lues par l'intégrateur le 26 décembre 2026 : j'ai rouvert chaque page retenue et recopié les citations depuis `fabrication/pages/`.
- Pages ajoutées : « Continuous integration », « Setting exit codes for actions », « Evaluate expressions » (condition `success()` par défaut), la spécification YAML 1.2.2, et un cours de The Carpentries (CC-BY 4.0).
- La coche verte et la croix rouge : aucune page de la doc de GitHub lue ne donne ces couleurs. Le cours de The Carpentries les donne ; il est cité pour ce seul point.

### Écarté
- Guide Depot et guide Graphite (icônes) : pages d'éditeurs de services, moins neutres que The Carpentries.
- `actions/checkout@v6` du Quickstart : la règle 27 et le README de l'action donnent `@v7`.
- « Notifications for workflow runs » : utile, mais hors du périmètre et la leçon est déjà longue.

### Doutes
- La doc ne nomme pas l'icône qui ouvre le menu du badge (« click to display a dropdown menu »). La leçon situe le menu à côté du champ « Filter workflow runs », sans décrire l'icône.
- « Setting exit codes for actions » parle des actions ; pour une commande `run`, la page « Workflow syntax » dit la même chose (f42).

## Plan — 2026-12-26

### Décisions
- Contrôle choisi : `cat index.md`. La commande échoue si la page manque, montre son contenu sinon, et son message est le même sous Ubuntu et macOS. `ls` a un message différent sur macOS ; `test -f` est muet, donc peu utile dans un journal d'exécution ; `[[ -f … ]]` commence par un crochet, que YAML lirait comme une liste.
- Neuf termes au lieu de trois : la leçon ouvre le chapitre et définit le vocabulaire des quatre autres (consigne de l'intégrateur).
- L'ordre des six mots suit le trajet réel, le même que celui du schéma.

### Écarté
- `pull_request`, `permissions`, bloc `run: |`, arrêt à la première erreur dans un script : leçon 10.4. Blocage d'une fusion : leçon 10.3.

### Doutes
- aucun

## Rédaction — 2026-12-26

### Décisions
- Relevés : Git 2.54.0, macOS, pseudo-terminal (`script`), identité Koffi Mensah, dépôt d'essai dans le dossier temporaire. Chemins remplacés par `/home/awa/…`. Preuves : `audits/releves/releve-git.txt`, `releve-yaml.txt`, et les scripts dans `audits/releves/scripts/`.
- Rien n'a été poussé sur GitHub (règles 19 et 31). La leçon ne montre aucun journal d'exécution de GitHub ; les sorties sont annoncées « en local ».
- Dans les relevés, l'apostrophe des messages de commit est typographique (’) ; la leçon écrit l'apostrophe simple, plus facile à taper. La sortie de `git commit` n'est pas montrée.
- YAML vérifié avec PyYAML 6.0.2 : le workflow de l'exemple 1 se charge (un job, deux steps), la version du mini-exercice 2 aussi (trois steps). PyYAML lit `on` comme `True` (règle 32) : sans effet pour Awa, donc absent de la leçon. Le message de la tabulation est présenté comme celui de PyYAML.
- « Badge vert » est l'expression de la fiche ; la doc parle de « passing » et « failing ». La leçon définit donc ce que « vert » veut dire.
- Transparence : j'ai ouvert `outils/contenu.py` pour comprendre le bloquant sur le badge (ci-dessous) et compter les mots avec ses fonctions : 1 865 mots de prose dans la version 1.

### Écarté
- Le bloc Python « dictionnaire équivalent » : la comparaison tient en deux phrases.
- Contourner le bloquant sur le badge (image en style référence, ligne coupée, bloc `text` sans Markdown) : ce serait adapter la leçon au détecteur (`commun.md`, règle 11). La forme `![texte](adresse)` est celle de la doc de GitHub.

### Doutes
- **Faux positif de `contenu.py`** : `image-sans-alt`, `image-chemin` et `image-absente` lisent aussi les blocs de code, et prennent la ligne Markdown du badge (exemple 3) pour une vraie image. Sans cette seule ligne, la leçon a 0 bloquant et 0 alerte (vérifié sur une copie temporaire). À trancher par l'intégrateur : appliquer `sans_code()` avant ces deux recherches d'images. Je n'ai pas touché à l'outil.
- `git ls-files` n'a pas été enseigné : la leçon l'explique en une proposition.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Envoyer souvent son code dans un dépôt partagé… plus une erreur se voit tôt… dans peu de code » | f1, f2 (« le vérifier à chaque fois » : idée de la même page) |
| « GitHub Actions est le service de GitHub qui automatise ce travail » | f3 |
| « Un event est une activité du dépôt… » | f4 |
| « Un workflow est la suite automatisée… décrit dans un fichier du dépôt » | f5, f6 |
| « Un runner est la machine… une machine virtuelle neuve » | f7, f8 |
| « Un job est un groupe d'étapes… Chaque job reçoit sa propre machine » | f9, f52 |
| « Par défaut, les steps se suivent dans l'ordre » | f11 |
| « Un step est une tâche du job : une commande shell ou une action » | f10 |
| « Une action est un bloc tout prêt, souvent écrit par d'autres » | f12, f53 |
| « Les clés alignées sous la première, sans nouveau tiret, décrivent le même élément » | f17, et essai « tiret oublié » de `releve-yaml.txt` |
| « ton push, lui, est déjà sur GitHub » | déduction (le workflow part de l'event push), sans renvoi |
| « YAML, un format de texte courant pour les fichiers de configuration » | f14 |
| « Clé et valeur : deux-points, puis une espace » | f15 |
| « C'est le retrait qui fixe la structure » | f17 |
| « On prend deux espaces par niveau » | règle de la formation |
| « chaque élément commence par un tiret et une espace » | f16 |
| « Jamais de tabulation pour le retrait » | f18 |
| « GitHub ne découvre tes workflows que dans… Le nom du fichier est libre… » | f13, f14 |
| « name est le nom affiché dans l'onglet Actions » | f19 |
| « on: push… sur n'importe quelle branche » | f20 |
| « verifier est l'identifiant du job… » | f21 |
| « ubuntu-latest désigne Ubuntu 26.04 » | f25 |
| « actions/checkout copie ton dépôt sur le runner » | f26 |
| « Sans elle, la machine neuve n'aurait pas tes fichiers » | déduction de f8 et f26, sans renvoi |
| « run lance une commande dans le shell du runner » | f22 |
| « Le @v7 fixe la version majeure de l'action » | f27 |
| « GitHub conseille de toujours écrire une version… » | f23 |
| « Les runners standard de GitHub y sont gratuits… dépôt privé… quota mensuel » | f28, f29, f30 |
| « Connecte-toi à GitHub : c'est obligatoire… » | f31 |
| Chemin en quatre clics | f32, f33, f34, f35 ; nom de l'exécution : f24 |
| « Une coche verte annonce une réussite, une croix rouge une erreur » | f39 |
| « GitHub déplie tout seul les steps en échec » ; « Set up job », « Complete job » | f36 ; f37 |
| « Il lit seulement le code de sortie de la commande » ; « 0… tout autre nombre pour un échec » | f42 (`gh-syntaxe`) ; f40, f41 (`gh-codes`) |
| « aucun cas spécial comme 125 » | f41 et chapitre 8 (`bisect`) |
| « le runner ne reçoit que les commits envoyés » | f26 et `releve-corrections.txt` (m7) |
| « un step ne démarre, par défaut, que si tous les précédents ont réussi » | f43, f44 |
| « Le badge… dit si le workflow réussit ou échoue… en général dans le README.md » | f45 |
| « GitHub fabrique cette image à une adresse fixe » | f47 |
| « Create status badge… Copy status badge Markdown » | f49, f50 |
| « Par défaut… la branche par défaut » ; « Si aucun workflow n'a tourné sur main… » ; « ajoute ?branch= » | f46 ; f54 ; f48 |
| « Par défaut, les workflows ne tournent pas dans un fork… » | f51 |
| « GitHub crée alors une exécution en échec à chaque nouveau commit » | f38 |
| Sorties de `cat`, `grep`, `echo $?` et message de PyYAML | relevés du 26 décembre 2026 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| action (l', f.) | A | — | Dans GitHub Actions, bloc réutilisable qu'un step appelle avec `uses` (`actions/checkout@v7`) | « ak-cheun » | 0.2 |
| event (l', m.) | A | événement, déclencheur | Dans GitHub Actions, activité du dépôt (un push, une pull request) qui lance un workflow, écrite sous `on:` | « i-vènt » | 0.2 |
| GitHub Actions | A | — | Service de GitHub qui exécute des workflows quand un event se produit dans un dépôt | « guit-heub ak-cheunz » | 0.2 |
| job (le) | A | — | Dans GitHub Actions, groupe de steps exécutés sur le même runner. À ne pas confondre avec les tâches du shell affichées par `jobs` | « djob » | 0.2 |
| runner (le) | A | exécuteur | Machine qui exécute les jobs d'un workflow ; GitHub en prête une neuve à chaque exécution | « reu-neur » | 0.2 |
| step (le) | A | étape | Élément d'un job, exécuté dans l'ordre : une commande (`run`) ou une action (`uses`) | « stèp » | 0.2 |
| YAML (le) | A | — | Format de texte à base de clés, de listes et de retraits par espaces, courant pour les fichiers de configuration | « ya-meul » | 0.2 |

Entrées existantes à compléter :

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| badge (le) | A | indicateur ; badge d'état, *status badge* | Lettre (`M`, `U`, `D`) ou pastille chiffrée affichée par VS Code pour signaler l'état des fichiers Git ; dans un README, petite image qui montre si un workflow GitHub Actions réussit ou échoue | « badj » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant : `brouillons/v1.mdx`. Relevés complémentaires : `audits/releves/releve-corrections.txt` (dépôt nu local).

| Point | Correction |
| --- | --- |
| M1 | Exemple 2 : `git push` après le renommage, ouverture de l'exécution en échec, puis second `git push` après le revert et vérification de la coche verte. Rejoué avec un dépôt nu : le premier push publie `accueil.md`, le second rend `index.md`. Le dépôt finit donc sur un état que le job `verifier` accepte (déduction : rien n'a tourné sur GitHub). |
| M2 | Deux puces : ce qui se fait sur le PC, ce qui se lit seulement sans compte. |
| M3 | Step défini comme une tâche du job, aussi dans le Vocabulaire ; règle des clés alignées sous un même tiret ; « compte les tirets, pas les lignes ». |
| M4 | Rappel de `git bisect run` gardé, égalité retirée : pas de cas spécial comme `125`. |
| m1 | Une machine neuve par job (f52), aussi dans le Vocabulaire. |
| m2 | Autre sens de « workflow » (chapitre 7) et de `jobs` (terminal) signalé. |
| m3 | `gh-syntaxe` cité pour la commande, `gh-codes` gardé pour « tout autre nombre ». |
| m4 | Chaque clé (`on`, `jobs`, `runs-on`, `steps`, `uses`) est reliée à son mot. |
| m5 | L'analogie couvre le job (la visite) et l'action (l'appareil emprunté). |
| m6 | « souvent écrit par d'autres » (f53). |
| m7 | Le runner ne reçoit que les commits envoyés : `git status` avant chaque push. |
| m8 | Limite dite dans la solution. `grep ": 2 500 FCFA"` n'est pas proposé : dans une valeur YAML sans guillemets, deux-points suivi d'une espace est une erreur (essai « deux-points dans la valeur », `releve-yaml.txt`). |
| m9 | README : où le créer, quoi remplacer, `git add`, commit, push. |
| m10 | Exception du badge ajoutée (f54) ; « par défaut » dans « À retenir ». |
| m11 | « Une cause possible ». |
| m12 | Phrases coupées. |

- Refus : aucun. Pour m8, le relecteur donnait deux options ; la première est retenue.
- Longueur : 1979 mots (formule de `contenu.py`). Coupes : redites de la méthode (gardée dans « À retenir »), phrases d'introduction du badge et du fork.
- Les 3 bloquants `image-*` restent : faux positif confirmé par le relecteur, soumis au mainteneur. Outil non modifié.
- Glossaire : les termes sont maintenant dans `docs/glossaire.md` (ajoutés par l'intégrateur) ; les lignes proposées plus haut sont conservées comme trace.

## Corrections (relecture élève) — 2026-12-26

Version d'avant : `brouillons/v2.mdx`. Relevé : `audits/releves/releve-eleve.txt`.

- Mineur 1 : « Chaque job reçoit sa propre machine » est passé dans la définition de « job ». CI dans le vocabulaire : fait par l'intégrateur.
- Mineur 2 : une phrase annonce que les autres écritures YAML seront expliquées à leur apparition.
- Mineur 3 : la solution de `github-actions-2` dit de garder le troisième step, donne `git add`, `git commit` et `git push`, puis `git restore catalogue.md`, `git status` et la coche verte. La ligne du savon ajoutée par la leçon 3 ne fait pas échouer ce step (relevé, code 0).
- Mineur 9 : l'ouverture ne répète plus le récit du cadre (« Pourquoi »).
- Mineurs 7 et 8 : ils visent les leçons 4 et 5, sans objet ici.
- Coupes : une remarque sur les prix après le badge, une phrase de la solution 1, quelques mots.
- Les 3 bloquants `image-*` ont disparu : l'outil a été corrigé hors de cette leçon.
