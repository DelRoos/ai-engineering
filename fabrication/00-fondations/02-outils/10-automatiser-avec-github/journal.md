# Journal du chapitre 10 « Automatiser avec GitHub » (module 0.2)

## Chapitre — 2026-12-26

- 5 leçons écrites en parallèle : `github-actions`, `github-pages`, `proteger-depot`, `workflow-tests`,
  `dependabot`. Objectif O6. Règles : `regles-communes.md` (27 à 38 en plus de celles du chapitre 9).
- Faits des règles relevés avant le lancement dans les pages de docs.github.com et les README
  d'`actions/checkout`, `actions/setup-python` et `actions/runner-images`, lus le 26 décembre 2026.
- Point pour le mainteneur : `.github/workflows/verifier.yml` emploie `checkout@v4` et `setup-python@v5`,
  alors que les leçons enseignent `@v7`. Il n'est pas modifié ici.
- L'exercice clé a une partie vérifiée en local et une partie réelle guidée (TODO de la fiche).

## Décisions de cohérence — 2026-12-26

- **Contrôles exigés (majeur M1 de l'expert de 10.3).** `verifier-site.yml` (job `verifier`, 10.1) reste en place ; `tests.yml` (job `tests`, 10.4) s'y ajoute. Aucune leçon ne dit « remplace » : un contrôle exigé dont le job disparaît bloquerait toute fusion.

## Relectures expert

| Leçon | Bloquants | Majeurs | Mineurs |
| --- | --- | --- | --- |
| 10.1 `github-actions` | 0 | 4 | 12 |
| 10.2 `github-pages` | 0 | 3 | 7 |
| 10.3 `proteger-depot` | 0 | 5 | 10 |
| 10.4 `workflow-tests` | 0 | 4 | 9 |
| 10.5 `dependabot` | 1 (version corrigée de `requests` : 2.32.4 garde CVE-2026-25645) | 6 | 9 |

- 10.2 `github-pages` corrigée : tout appliqué, aucun refus ; contrôles revérifiés par l'intégrateur. Commande changée : `grep -rn --include="*.md" "](/" .` (à suivre dans l'exercice 41 et le QCM).

- **Outil, en attente du mainteneur.** `contenu.py` compte comme une vraie image la ligne du badge montrée dans un bloc de code (10.1) : 3 faux bloquants. Correction proposée : `sans_code()` avant les deux recherches d'images. Non appliquée sans accord.
- 10.3 `proteger-depot` corrigée : tout appliqué, M3 réduit au dernier commit non poussé (autorisé) ; 1 979 mots ; contrôles revérifiés par l'intégrateur à 0 bloquant.
- Glossaire : 15 termes ajoutés (action, branche protégée, Dependabot, event, faille de sécurité, gestion sémantique de version, GitHub Actions, GitHub Pages, job, push protection, runner, site statique, status check, step, YAML) et second sens de `badge`.
- 10.5 `dependabot` corrigée : 16 corrections, aucun refus ; 1 991 mots ; contrôles revérifiés par l'intégrateur. Elle dépend de 10.4 (`kara-workflow-tests`, `tests.yml`, `pytest==9.0.3`, `ruff==0.17.6`).
- 10.1 `github-actions` corrigée : 16 corrections, aucun refus ; 1 979 mots ; seuls les 3 faux bloquants `image-*` du badge restent (outil, en attente du mainteneur).
- **À signaler au mainteneur (expert de 10.4).** (1) 0.1, chapitre 19, l. 905 : « Par défaut, Ruff vérifie surtout `E` et `F` » est faux avec Ruff 0.17.6 (`I001` et d'autres règles sont actives). (2) PyYAML 6.0.2 (`outils/requirements.txt`) n'a pas de paquet prêt pour Python 3.14 sous Linux : `pip` le compile ; une version 6.0.3 ou plus l'éviterait.
- 10.4 `workflow-tests` corrigée : tout appliqué, un refus partiel accepté (nom du step « Vérifier le style » gardé, `tests.yml` figé) ; 1 851 mots ; contrôles revérifiés par l'intégrateur.

## Cadre et assemblage — 2026-12-26

Sous-agent Claude Code. Consigne : `outils/production/consignes/chapitre.md` ; modèle : `../09-github/cadre.mdx`.
Seuls faits permis : les 5 leçons et leurs `sources.yaml`. Leçons, fiche et glossaire non modifiés.

- **`cadre.mdx`** : O6 ; prérequis (chapitres 3, 5, 6, 8, 9 et module 0.1) ; « Pourquoi » de 180 mots, tiré de
  l'ouverture de 10.1, qui annonce l'exercice clé 0.2-ex43 ; une `<Note>` (interface, sorties, comptes
  fictifs, tableau des dépôts d'essai et de ce qui se fait sans compte) ; 6 erreurs ; 10 points de résumé.
- **Origine des erreurs** : aucune exécution (10.1, 10.4) ; `No module named pytest` (10.4, relevé local) ;
  404 (10.2) ; `GH006` (10.3, texte de la doc, `gh-checks-depannage`) ; clé dans un workflow (10.3,
  `gh-secret-fuite`) ; Dependabot silencieux (10.5). Aucune sortie nouvelle, aucune source nouvelle.
- **Vocabulaire** : 21 termes recopiés de `docs/glossaire.md` par script : ceux en gras dans les leçons, plus
  `pytest`, `ruff` et `code de sortie`, présents dans le vocabulaire de 10.4.
- **Contrôle** (`contenu.py --executer`) : 0 bloquant, 0 alerte au dernier passage. Au premier, 2 faux
  positifs `image-*` sur la ligne du badge ; ils ont disparu ensuite, car `outils/contenu.py` a été modifié
  entre les deux passages, hors de cette tâche.

### Incohérences vues entre leçons (non corrigées)

1. **10.3 / 10.4, PR venue d'un fork.** 10.3 (erreur « attend un contrôle qui n'arrive jamais ») dit que la leçon
   suivante « règle ce cas » en ajoutant `pull_request`. Or 10.4 l'ajoute à `tests.yml` seulement :
   `verifier-site.yml` reste en `on: push`, et `verifier` reste exigé. Une PR d'un fork attendrait donc toujours
   `verifier`. Correction possible : ajouter `pull_request` à `verifier-site.yml`.
2. **10.3 / 10.4, dépôt de la règle.** 10.4 demande d'ajouter `tests` à « la règle », mais Awa l'a créée dans
   `kara-github-actions`, alors que `tests.yml` est dans `kara-workflow-tests`. Elle ne trouvera ni la règle ni le
   contrôle. La note du cadre dit que la règle vaut pour un seul dépôt ; 10.4 devrait le dire aussi.
3. **10.3, ouverture.** Le workflow était rouge et le total était faux le lendemain. À ce stade, il ne
   contrôle que `index.md` : le rouge ne peut pas venir du total. 10.4 raconte ensuite la même panne avec une PR verte.
4. **« étape » ou « step ».** 10.3 et 10.5 écrivent « étape » pour un élément d'un job ; 10.1 et 10.4 « step ».
5. **10.2, sans compte.** C'est la seule leçon qui ne dit pas ce qui se fait sans compte GitHub (seulement
   « sans connexion »). Le tableau du cadre le dit.
6. **« notes de version » (*release notes*)**, en gras dans 10.5, n'est ni dans son vocabulaire ni dans le glossaire.
- **Outil corrigé avec l'accord du mainteneur (26 décembre 2026).** `outils/contenu.py` ignore les images montrées dans du code (`sans_code()` aux deux recherches) ; test `outils/tests/test_contenu.py`. Comparaison avant/après sur 283 fichiers : 3 changent, uniquement des faux bloquants retirés (dont `image-absente` au chapitre 5 de 0.2).

## QCM chapitre 10 — 2026-12-26

Rédacteur : Claude Code (sous-agent). Consigne : `outils/production/consignes/qcm.md`, `docs/guide-pedagogique.md` § 7, `regles-communes.md` (27 à 38). Matière : les 5 `lecon.mdx`, lues en entier, et leurs relevés.

Fichier : `00-fondations/02-outils/qcm/10-automatiser-avec-github.yaml` (module "0.2", chapitre 10, tirage 5, seuil 0.8, brouillon).

- **Questions** : 20, de `0.2-q144` à `0.2-q163`, toutes `unique`, 4 choix, objectif O6.
- **Par notion** : github-actions 4, github-pages 3, proteger-depot 4, workflow-tests 5, dependabot 4.
- **Difficulté** : niveau 1 : 5 ; niveau 2 : 11 ; niveau 3 : 4 (après la relecture expert).
- **Bonne réponse** : a 5, b 5, c 5, d 5.
- **Relevés neufs** : `audits/releves-qcm/releve.txt` (script `scripts/releve.sh`, dossier temporaire, sans réseau). Ils servent à q145, q147, q153 et q158 ; pour q155, ils montrent que `ruff check` et `pytest` renvoient chacun `1`. Aucun journal ni message de GitHub n'est montré.
- **YAML** : les 5 blocs du QCM sont chargés par PyYAML (`audits/releves-qcm/yaml.txt`, script `scripts/yaml_check.py`).

### Preuve de chaque question

Si la relecture élève change une phrase de la colonne de droite, la question est à revoir.

| Question | Notion | Phrase de la leçon qui la prouve |
| --- | --- | --- |
| q144 | github-actions | 10.1 : « GitHub prête une machine virtuelle neuve » ; « Chaque job reçoit sa propre machine » ; « `actions/checkout` copie ton dépôt sur le runner. Sans elle, la machine neuve n'aurait pas tes fichiers. » |
| q145 | github-actions | 10.1 : « Il lit seulement le code de sortie de la commande : `0` pour une réussite, tout autre nombre pour un échec. » Relevé q145. |
| q146 | github-actions | 10.1 : « Par défaut, le badge montre l'état de la branche par défaut, ici `main`. Si aucun workflow n'a tourné sur `main`, il montre la dernière exécution » ; `?branch=` pour viser une branche. |
| q147 | github-actions | 10.1 : « le runner ne reçoit que les commits envoyés. Un fichier oublié marche chez toi et échoue là-bas. » Choix a : 10.4, « il reprend alors le même commit ». `??` : chapitre 6. Relevé q147. |
| q148 | github-pages | 10.2 : « GitHub Pages cherche `index.html`, `index.md` ou `README.md`. Ce fichier doit se trouver au premier niveau du dossier source » ; « Le `README.md` sert d'accueil seulement si le site n'a pas de fichier index. » Choix d : « Son nom est en minuscules, car `Index.html` ne marche pas ». |
| q149 | github-pages | 10.2 : « GitHub Pages remplace `.md` par `.html` dans les liens relatifs » ; « Le même lien marche donc à deux endroits » ; « Le navigateur ajoute la partie qui manque, à partir de l'adresse de la page ouverte. Mais si le lien commence par `/`, il repart du sommet du serveur. » |
| q150 | github-pages | 10.2 : « Tes fichiers restent dans le dépôt, donc lisibles s'il est public. L'historique garde aussi les anciennes versions. » |
| q151 | proteger-depot | 10.3 : « Chaque job de ton workflow en produit un, qui porte le nom du job » ; erreur « Mon contrôle n'apparaît pas » : « il faut le nom du job ». |
| q152 | proteger-depot | 10.3 : tableau de l'exemple 1 : « La branche doit contenir le dernier `main`. » ; « GitHub dit que ta branche est en retard ? Place-toi dessus avec `git switch`. Fais ensuite `git fetch`, `git merge origin/main`, puis `git push`. » Branche amont (choix a) : 9.4. |
| q153 | proteger-depot | 10.3 : « À gauche, `SMS_API_KEY` est la variable lue par le script. À droite, c'est le nom du secret » ; « Si le secret n'existe pas, GitHub donne un texte vide ». Relevé q153. |
| q154 | proteger-depot | 10.3 : « Un nouveau commit ne suffit pas : l'ancien partirait avec » ; « Elle est aussi dans un commit plus ancien. Repars alors d'une branche propre : `git switch -c envoi-propre origin/main` » ; « N'utilise pas le lien affiché pour forcer le passage ». |
| q155 | workflow-tests | 10.4 : « Par défaut, un step ne démarre que si les précédents ont réussi » ; « tu ne vois qu'un problème à la fois » ; « Un code de sortie différent de `0` arrête le job. » |
| q156 | workflow-tests | 10.4 : « Sur un push, GitHub teste ta branche telle qu'elle est. Sur une pull request ouverte et sans conflit, il teste le résultat de la fusion » ; « Deux branches correctes peuvent casser une fois réunies. » |
| q157 | workflow-tests | 10.4 : « GitHub propose aussi de relancer une exécution. Mais il reprend alors le même commit. C'est utile après une panne de réseau, inutile si ton code est faux : il faut un nouveau commit. » |
| q158 | workflow-tests | 10.4 : « `pytest` cherche les fichiers `test_*.py` et lance leurs fonctions `test_…` » ; « Un code de sortie différent de `0` arrête le job. » Relevé q158 (code `5`, puis test trouvé après le renommage). |
| q159 | workflow-tests | 10.4 : « GitHub donne au workflow un jeton, `GITHUB_TOKEN`. `contents: read` lui permet de lire le dépôt. Tous les droits que tu ne cites pas passent à « aucun » ». |
| q160 | dependabot | 10.5 : « Il ignore une version publiée depuis moins de 3 jours […] Ce délai ne concerne pas les mises à jour de sécurité » ; tableau des trois fonctions. |
| q161 | dependabot | 10.5 : « Il garde au plus cinq PR de version ouvertes à la fois. Il attend que tu en fusionnes ou fermes pour continuer. » Choix b : pause après plus de 90 jours sans agir. |
| q162 | dependabot | 10.5 : « il suit par défaut les dépendances écrites dans ton fichier. Les dépendances transitives (module 0.1) n'y sont que si tu les as écrites, par exemple avec `pip freeze`. » `urllib3` requis par `requests` : `dependabot/audits/releves/releve-commandes-v2.txt`. |
| q163 | dependabot | 10.5, tableau des numéros : majeur, « des changements qui peuvent casser ton code » ; mineur, « des nouveautés, rien de cassé » ; correctif, « des bugs corrigés, rien de cassé ». |

### Doutes

- q144 est voisine du mini-exercice `github-actions-1` (step `checkout` supprimé). Elle porte sur un autre point : deux jobs, donc deux machines.
- q158 : le sens du code `5` n'est pas dans la leçon. La sortie et le code sont donnés dans l'énoncé, et la règle « différent de `0` » suffit.
- q159 et q163 : doutes levés, les deux questions ont été refaites (voir les corrections plus bas).

Validation : `outils/qcm.py 00-fondations/02-outils/qcm/10-automatiser-avec-github.yaml --valider` → 0 bloquant, 0 alerte.
- Cohérence : les 6 incohérences relevées à l'assemblage sont réglées (10.2, 10.3, 10.4, 10.5). `pull_request:` s'ajoute aussi à `verifier-site.yml` en 10.4 ; une règle de protection par dépôt. Chapitre réassemblé.

- `visuel.py` : 2 bloquants (tableau du cadre, longues adresses de 10.2 en code dans une phrase), corrigés ; phrase du cadre sur la protection de `kara-workflow-tests` alignée sur 10.4.

## Relecture élève (étape 7) — 2026-12-26

Rapport `relecture-eleve-chapitre-10.md` : 0 bloquant, 4 gênants, 9 mineurs ; 6 mini-exercices faits sur 6 réussis, 4 non notés (solution vue par erreur). Répartition : 10.1 (mineurs 1 à 3), 10.3 (gênants 2 et 4, mineurs 2, 4 à 6), 10.4 (gênant 3, mineurs 2, 5, 7) par leurs auteurs ; 10.5 (gênant 1, mineur 8), 10.2 (mineur 6) et cadre (mineurs 1 et 9) par l'intégrateur. « CI » ajouté au glossaire et au vocabulaire.
- Corrections d'Awa appliquées dans les 5 leçons et le cadre ; chapitre réassemblé.

## QCM chapitre 10 — corrections après relecture expert — 2026-12-26

Rapport : `audits/relecture-qcm-expert.md` (0 bloquant, 4 majeurs, 6 mineurs). Version d'avant : `audits/qcm-v1.yaml`. Tout est appliqué, aucun refus. Identifiants inchangés. Le tableau des preuves ci-dessus est à jour.

| Point | Question | Ce qui a été fait |
| --- | --- | --- |
| Majeur | q148 d | L'explication s'arrête à la leçon : « `Index.md` ne donne pas de page d'accueil ». |
| Majeur | q156 | Choix b remplacé (« teste l'avant-dernier commit de la branche »). Énoncé : le changement sur `main` date d'avant l'ouverture de la pull request. |
| Majeur | q159 | Bloc `permissions` gardé, situation neuve : un step qui veut enregistrer un rapport dans le dépôt. Niveau 2. |
| Majeur | q163 | Remplacée : l'auteur d'un package choisit le numéro d'une version qui supprime une fonction. `dependabot-1` fait l'inverse : lire des numéros déjà choisis. |
| Mineur | q145 | Énoncé : « Après `actions/checkout`, un step… ». |
| Mineur | q158 d | « il faut renommer le fichier, par exemple `test_course.py` ». |
| Mineur | q147 c | « Lancer `git pull`, pour envoyer le fichier au runner ». |
| Mineur | q148 | « écrit pour les développeurs » retiré de l'énoncé. |
| Mineur | longueurs | La bonne réponse est la plus courte dans 2 questions sur 20 (q149 et q153, 2 signes d'écart), et jamais la plus longue. |
| Mineur | manque sur 10.5 | Numéro de version : q163. La limite d'un test vert n'a toujours pas sa question. |

**Leçons modifiées après la relecture élève.** Chaque citation du tableau a été recherchée par script dans les 5 leçons. Quatre avaient changé de forme (q144, q152, q155, q156) : la preuve est mise à jour, la réponse reste juste. Pour q152, la case « Require branches to be up to date before merging » est maintenant dans le tableau de l'exemple 1, avec les mêmes commandes.

**Exercices.** Questions comparées aux énoncés finaux 40 à 43 : aucun scénario repris. L'énoncé d'ex43 rappelle la règle de q157 (relancer reprend le même commit), dans une autre situation.

Validation avec `~/.venvs/ai-engineer/bin/python` (`jsonschema` 4.26.0 présent, schéma vérifié) : 0 bloquant, 0 alerte. Les 5 blocs YAML se chargent.
- Second `visuel.py 0.2 --chapitre 10` : 0 bloquant, 0 alerte ; 7 captures regardées (ouverture et 10.2 sur téléphone, les 5 leçons sur ordinateur).
- Contrôles de production (un par un) : ex40 1,1 s et 100 % ; ex41 1,3 s et 100 % ; ex42 1,0 s et 97 % ; ex43 11,2 s et 95 %. 0 bloquant, 0 alerte.
