# Relecture 1 — expert — `0.2/github-actions` — 2026-12-26

**Verdict : 0 bloquant, 4 majeurs, 12 mineurs.** Les 51 citations de `sources.yaml` figurent toutes
dans les pages lues (comparaison automatique, espaces normalisés). Les commandes Git ont été rejouées avec un dépôt nu
local, et les deux blocs YAML chargés avec PyYAML. Rien n'a été envoyé sur GitHub. Lignes : `lecon.mdx`.

## Bloquants

Aucun.

## Majeurs

- **[majeur] M1 — l. 133-162 — En rejouant l'exemple 2 tel qu'il est écrit, Awa ne verra jamais de croix rouge.**
  - Preuve : la leçon l'invite à rejouer la scène, mais aucun bloc ne contient `git push` entre le renommage et le `git revert`. « Après son push » décrit Aïcha, pas une action à faire. Essai avec un dépôt nu : après le revert, `git log --oneline origin/main..main` montre deux commits en attente. Un seul push les envoie ensemble. Le workflow part de l'event push, et `checkout` prend le dernier commit, où `index.md` est revenu : l'exécution serait verte (déduction, non essayée sur GitHub). « L'ancienne croix rouge reste » (l. 162) est alors faux chez elle. L'objectif du plan (« retrouver la cause d'un échec » dans l'onglet) n'est pas pratiqué.
  - Correction : ajouter `git push` après le commit de renommage, faire ouvrir l'exécution en échec, puis un second `git push` après le revert. Dire que ces deux push demandent GitHub et que, sans compte, on les saute.

- **[majeur] M2 — l. 116 — « tous les exemples marchent aussi en local » est faux.**
  - Preuve : en local, seules les commandes `cat`, `grep` et Git tournent. Le workflow de l'exemple 1 ne s'exécute pas sur le PC, et l'exemple 3 (badge) demande un dépôt sur GitHub avec un workflow. Awa sans compte croira à une erreur de sa part.
  - Correction : dire précisément ce qui se fait sans compte (écrire le fichier, lancer les commandes des exemples 1 et 2, les deux mini-exercices) et ce qui se lit seulement (onglet « Actions », badge).

- **[majeur] M3 — l. 19, 305 (et 28-37, 80) — « Un step est une ligne » contredit le fichier YAML montré.**
  - Preuve : dans l'exemple 1, chaque step occupe deux lignes (`name` et `uses`, ou `name` et `run`). Le mini-exercice 1 parle lui-même des « deux lignes du step » (l. 238). La source dit « Each step is either a shell script that will be executed, or an action that will be run ». Une débutante peut compter quatre steps. La leçon n'explique pas non plus le point de YAML qui fait la différence : un tiret ouvre un élément, et les clés alignées dessous appartiennent au même élément. L'essai « tiret oublié » de `releve-yaml.txt` montre que l'oubli ne donne aucune erreur de YAML et fusionne les deux steps.
  - Correction : définir le step comme une tâche du job (une commande ou une action), aussi dans le `<Vocabulaire>`. Dans « Le minimum de YAML » ou à la l. 80, ajouter une phrase : `name` et `uses`, alignés sous le même tiret, décrivent un seul step.

- **[majeur] M4 — l. 129 — « C'est la même règle qu'avec `git bisect run` » est faux.**
  - Preuve : le chapitre 8 (`00-fondations/02-outils/cours/08-enqueter-avec-git.mdx`, l. 525-527) enseigne trois cas hors de `0` : `1` à `127` sauf `125`, mauvais ; `125`, commit sauté ; `128` à `255`, arrêt. Pour Actions, tout code autre que `0` est un échec (f41). La comparaison suit immédiatement « tout autre nombre pour un échec ».
  - Correction : garder le rappel, pas l'égalité. Par exemple : « Tu as déjà vu ce code avec `git bisect run`. Ici, la règle est plus simple : pas de cas spécial comme `125`. »

## Mineurs

- **[mineur] m1 — l. 17, 307 — Une machine par job, pas seulement par exécution.** La page citée (`5b3ce6cd2e9a4de6`) dit aussi « Each job will run inside its own virtual machine runner, or inside a container » et « Each runner can run a single job at a time ». La phrase actuelle laisse croire que deux jobs partagent la machine et ses fichiers. Écrire que chaque job reçoit sa machine neuve ; avec un seul job, cela revient au même.
- **[mineur] m2 — l. 16 — « workflow » a déjà un autre sens.** Au chapitre 7 (`07-les-branches.mdx`, l. 2437), c'est la règle de branches d'une équipe. La leçon fait la distinction pour « badge » (l. 170), pas ici (défaut 16 de `redaction.md`). Ajouter une phrase. Même remarque, moins pressante, pour « job » (tâche du shell, chapitre 3).
- **[mineur] m3 — l. 129 — Le renvoi `gh-codes` parle des actions, pas d'une commande `run`.** La page s'intitule « Setting exit codes for actions ». La phrase juste est dans `gh-syntaxe` (f42). Citer `gh-syntaxe`, seul ou avec `gh-codes`, comme le fait `../workflow-tests/lecon.mdx`.
- **[mineur] m4 — l. 74-82 — Les mots ne sont pas reliés aux lignes du fichier.** `on: push` n'est pas appelé « event », et `jobs` n'a pas de puce. Nommer l'event et le job dans ces puces : c'est ce qui ancre les six mots.
- **[mineur] m5 — l. 24 — L'analogie ne couvre ni le job ni l'action.** Quatre mots sur six ont leur image. Ajouter une demi-phrase ou dire que les deux autres n'y sont pas.
- **[mineur] m6 — l. 20 — « écrit par d'autres » est trop fort.** La même page dit « You can write your own actions ». Écrire « souvent écrit par d'autres ».
- **[mineur] m7 — l. 86-105 — Le cas « vert chez moi, rouge sur GitHub » manque.** Le runner ne reçoit que les commits envoyés. Essai : `index.md` créé mais absent des commits, `cat` donne `0` dans le dossier et `1` dans un clone. C'est la limite directe de « joue le rôle du runner ». Une phrase et `git status` suffisent.
- **[mineur] m8 — l. 259-282 — Le contrôle du prix laisse passer `12 500 FCFA`.** Essai : `echo "Beurre : 12 500 FCFA" | grep "2 500 FCFA"` renvoie `0`. Le dire en une phrase dans la solution, ou chercher `": 2 500 FCFA"` : le cas illustre bien « un vert ne vérifie que ce qui est écrit ».
- **[mineur] m9 — l. 184 — Aucune commande pour le README.** Le dépôt d'essai n'a pas de `README.md`. Dire de créer le fichier et donner `git add README.md`, le commit et le push.
- **[mineur] m10 — l. 188, 293 — Exception du badge omise.** La page (`a0c9d422e5854cc0`) ajoute : « If there are no workflow runs on your default branch, it will display the status of the most recent run across all branches. » Utile pour l'exercice clé, qui travaille sur `mes-exercices` : le badge sans `?branch=` peut alors montrer une autre branche que `main`.
- **[mineur] m11 — l. 216 — « Souvent, une tabulation » est une fréquence sans source.** Écrire « Une cause possible ». La recherche de tabulations reste un bon premier geste.
- **[mineur] m12 — l. 216, 293 — Deux phrases dépassent un peu 20 mots** (21 et 22, comptage automatique). À couper.

## Concordance avec les quatre autres leçons

| Point | Résultat |
| --- | --- |
| `verifier-site.yml`, job `verifier` | Concorde. `proteger-depot` exige `verifier` dans le dépôt `kara-github-actions`, créé ici. |
| `tests.yml`, job `tests` (`workflow-tests`) | Concorde : second workflow, qui s'ajoute au premier. |
| `actions/checkout@v7`, `ubuntu-latest`, dates | Concorde. |
| event, step | `proteger-depot` et `workflow-tests` écrivent « événement » et « étape ». Les deux équivalents sont donnés ici : pas de rupture. |
| workflow, YAML, runner, action | Même sens partout. `github-pages` et `dependabot` renvoient ici sans redéfinir. |
| Fork et activation d'Actions | Concorde avec `workflow-tests` et les consignes de l'exercice 43. |

Dépendance à garder en tête : `proteger-depot` demande un passage vert de `verifier` depuis moins de
sept jours. La correction de M1 doit donc finir par un push vert.

## Neuf termes : digeste pour Awa ?

Oui, une fois M3, m2 et m4 corrigés. Le guide (§ 3.1, l. 142) limite à 3 termes anglais nouveaux par
notion. La leçon en ajoute sept : « workflow » et « badge » existent déjà au glossaire. L'écart est
décidé dans les règles du chapitre et noté au journal. Il se défend : les six mots
forment un seul trajet, le schéma suit le même ordre, YAML et le badge ont leur propre section, et le
fichier réemploie les mots aussitôt. Reporter un mot obligerait à lire le fichier avec un trou.
La relecture élève devra vérifier ce point, que je ne peux que juger.

## Les bloquants `image-*` du badge : faux positif

Oui, c'est un faux positif de l'outil. `contenu.py` cherche les images dans le texte brut (l. 300 et
333), donc aussi dans les blocs de code. La ligne du badge est du code montré, dans un bloc `markdown` :
elle n'affiche aucune image dans la leçon. La fonction `sans_code()` existe déjà dans le fichier.
Vérifié sur une copie temporaire : avec `sans_code(bloc)` à la l. 300, `image-sans-alt` et
`image-chemin` disparaissent. La l. 333 (`image-absente`) a la même cause d'après le code ; je ne l'ai pas
déclenchée, car la leçon seule n'a pas de front matter. La leçon n'a pas à changer. L'outil n'a pas
été modifié.

## Vérifié sans défaut

- Schéma : rendu à 360 px de large, lisible, mêmes noms et même ordre que le texte, issues marquées par un symbole et un mot.
- Sorties de `cat`, `grep`, `git revert` et `git ls-files` : conformes à la leçon.
- `ubuntu-latest` = Ubuntu 26.04 : README lu le 26 décembre 2026. Recherche web du même jour : le changelog de GitHub annonce la bascule du 19 octobre au 19 novembre 2026, donc terminée.
- `actions/checkout@v7` : README, et recherche web du 26 décembre 2026 (dernière version trouvée : v7.0.1).
- Gratuité des runners standard sur un dépôt public : page de facturation lue.
- Sécurité : aucun secret, aucune commande destructrice, comptes fictifs. Coût nul. Aucune recommandation d'assistant de code.
- Licences : sources paraphrasées, renvois présents.
- Glossaire : les sept termes nouveaux et le second sens de « badge » ont été ajoutés à `docs/glossaire.md` pendant cette relecture (pas par moi). La liste « absents du glossaire » de `tableau-faits.md` est donc périmée. L'entrée « step » dit « élément d'un job » : la leçon peut s'aligner dessus pour M3. L'entrée « runner » est à préciser selon m1.

## Non vérifié

- Tout ce qui se passe sur GitHub : exécution, couleurs, menu du badge, activation sur un fork. Je n'ai que la documentation (règle 19).
- La coche verte et la croix rouge ne viennent que du cours de The Carpentries, pas de la doc de GitHub.
- L'affichage exact d'un fichier YAML invalide dans l'onglet « Actions ».
- Le comportement sous Ubuntu 26.04 avec Git 2.53 : essais faits sous macOS.
