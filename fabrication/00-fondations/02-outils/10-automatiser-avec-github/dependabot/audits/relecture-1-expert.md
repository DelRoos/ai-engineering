# Relecture expert 1 — `0.2/dependabot` (26 décembre 2026)

Bilan : 1 bloquant, 6 majeurs, 9 mineurs. Les numéros de ligne sont ceux de `lecon.mdx`.

## Bloquant

- **[bloquant] lecon.mdx:60 (et 5, 153) — « La mise à jour de sécurité viserait 2.32.4 » est faux : 2.32.4 a encore une faille connue.**
  Preuve : `requests` avant 2.33.0 est touché par CVE-2026-25645 (GHSA-gc5v-m9x4-r6x2), corrigée en 2.33.0. API de PyPI interrogée le 26 décembre 2026 : 2.32.3 a deux failles, 2.32.4 en garde une, 2.33.0 et 2.34.2 aucune. La page déjà citée (`0ac57f03a5172782`, section 2.33.0, « Security ») la donne aussi. Dans dependabot-core, `filter_vulnerable_versions` écarte toute version touchée par l'un des avis de la dépendance (`version_filters.rb`, branche `main`, lu le même jour) : la cible minimale est donc 2.33.0.
  Conséquence : Awa apprend qu'une version encore vulnérable est la bonne cible.
  Correction : viser 2.33.0 et l'expliquer (deux failles ; 2.32.4 corrige la première, 2.33.0 la seconde), avec la date. Ligne 5 : ne plus laisser croire à un seul défaut. Ajouter le fait à `sources.yaml` et corriger la ligne correspondante du journal. Garder la nuance de la source : cette seconde faille ne touche pas l'usage courant de `requests`, seulement les programmes qui appellent `extract_zipped_paths` directement.

## Majeurs

- **[majeur] lecon.mdx:153 — La lecture des notes de version saute la 2.33.0, alors que la PR va de 2.32.3 à 2.34.2.**
  Preuve : même page, 2.33.0 : correction de CVE-2026-25645 et « Dropped support for Python 3.9 ». Koffi cherche justement « la sécurité, et ce qui disparaît » : l'exemple modèle rate un élément de chaque.
  Correction : ajouter les deux éléments, et dire qu'on lit les notes de toutes les versions traversées.

- **[majeur] lecon.mdx:151 et 187 — Le test local sur la branche de la PR se fait sans réinstaller les dépendances.**
  Preuve (rejoué) : sur une branche où `requirements.txt` demande 2.34.2, `requests.__version__` vaut encore `2.32.3` ; après `python -m pip install -r requirements.txt`, `2.34.2`. La leçon ne donne `pip install` qu'après la fusion (157). Koffi teste donc l'ancienne version et conclut « script qui marche ».
  Correction : aux deux endroits, dire de récupérer la branche, puis de lancer `python -m pip install -r requirements.txt`, puis de tester. Expliquer pourquoi : changer de branche change le fichier, pas le `.venv`.

- **[majeur] lecon.mdx:64 et 70 — Consignes contradictoires sur la troisième fonction.**
  Preuve : la ligne 64 fait cliquer « Enable » pour les trois ; la ligne 70 dit d'écrire le fichier soi-même. Or, pour « Dependabot version updates », ce bouton ouvre un `dependabot.yml` de base avec `package-ecosystem: ""` (`f015689b0a13f325`, `4d5cc951f0b0ab80`). Awa arrive sur un éditeur non annoncé, et risque un second fichier sur `main`, en conflit avec celui de sa branche.
  Correction : « Enable » pour les deux premières seulement ; la troisième s'active en fusionnant le fichier (f17). Garder le cas du fork (173).

- **[majeur] lecon.mdx:56 — « t'avertit d'une faille connue » laisse attendre un message qui ne viendra pas pour les failles déjà présentes.**
  Preuve : `1e5caae405248c4a` : « when Dependabot is first enabled, GitHub does not send notifications for all vulnerable dependencies found in your repository ». C'est exactement le cas de Koffi.
  Correction : après l'activation, faire ouvrir l'onglet « Security and quality », puis « Dependabot » et « Vulnerabilities » (chemin donné par `4d5cc951f0b0ab80`). Dire que les notifications concernent les failles repérées ensuite, selon ses réglages.

- **[majeur] lecon.mdx:89-92 et 112 — L'exemple 2 ne fonctionne pas tel quel dans `kara-dependabot`.**
  Preuve : ce dépôt n'a ni workflow, ni remote. Le bloc `github-actions` n'y surveille rien, et la ligne 238 dit justement de ne pas le mettre dans ce cas. « Il reste à pousser la branche, ouvrir une PR » oublie de créer le dépôt GitHub et de pousser d'abord `main`, sans quoi la PR n'a pas de base. L'étape 4 du schéma n'a pas non plus de workflow à lancer.
  Correction : dire que `kara-dependabot` sert à s'exercer en local et que le bloc `github-actions` vise un dépôt avec workflows. Pour la version réelle, partir de `kara-workflow-tests` (leçon 10.4), déjà sur GitHub avec `requirements.txt` et `tests.yml`.

- **[majeur] lecon.mdx:165-177 — La liste « aucune PR » oublie l'erreur dans le fichier, et ne dit pas où regarder.**
  Preuve : le mini-exercice 2 contient une famille inexistante (`"requirements"`) et une clé absente, mais ces fautes ne figurent pas dans le diagnostic. `27826e7cb872e2ba` indique où lire l'état : « Insights », « Dependency Graph », « Dependabot ». `f015689b0a13f325` précise que cet onglet montre la dernière vérification.
  Correction : ajouter ce point en tête : ouvrir cet onglet, puis relire `version`, la famille, le dossier et le retrait. Ne pas inventer de message d'erreur.

## Mineurs

- **[mineur] lecon.mdx:46 — « une de ces versions a une faille ».** `pytest` 9.0.0 en a une aussi : CVE-2025-71176, corrigée en 9.0.3 (PyPI, 26 décembre 2026). Correction : « ne dit pas lesquelles ont une faille » ; citer ce cas serait un bon exemple.
- **[mineur] lecon.mdx:103 — `actions/checkout@v7` sans date**, contrairement à la règle 27. Correction : ajouter « (version relevée le 26 décembre 2026) ».
- **[mineur] lecon.mdx:138-147 — Le diff montre `pytest==9.0.0`, alors que le projet de la leçon 10.4 a `pytest==9.0.3` et `ruff==0.17.6`.** Le diff vient de `kara-dependabot`, mais la phrase le place dans l'histoire de `site-karite`. Correction : nommer le dépôt du relevé.
- **[mineur] lecon.mdx:155 — La phrase sur l'alerte parle d'une PR de sécurité, alors que Koffi fusionne une PR de version.** Correction : la séparer du cas de Koffi.
- **[mineur] lecon.mdx:161 — Le rebase automatique s'arrête si la PR n'est pas fusionnée après 30 jours** (`10985eacb7c97986`). Correction : l'ajouter, avec « par défaut ».
- **[mineur] lecon.mdx:188 — « Remets à plus tard » ne correspond pas à la commande, qui écarte la version majeure.** La source donne le retour possible : rouvrir la PR, ou passer soi-même à cette version. Correction : dire « Écarte », et indiquer ce retour.
- **[mineur] lecon.mdx:238 — « tu gardes ta première version intacte » suppose un commit, jamais demandé.** Rejoué : sans commit sur `essai-fatou`, `git switch ajoute-dependabot` emporte la modification (`M .github/dependabot.yml`). Correction : demander un commit avant de changer de branche.
- **[mineur] lecon.mdx:120 — Le terme « dépendances transitives », vu au module 0.1, n'est pas repris.** Si `requirements.txt` vient de `pip freeze`, elles y sont écrites, donc suivies. Correction : le dire en une phrase.
- **[mineur] lecon.mdx:5 — `.netrc` n'est pas expliqué.** Correction : quelques mots (fichier où des programmes rangent des identifiants de connexion).

## Vérifié et correct

- Blocs des lignes 21-34, 77-79 et 107-110 rejoués avec Git 2.54.0, Python 3.15.0 et pip 26.2.1 sur macOS (contenu du fichier YAML écrit par script au lieu de `nano`) : tout passe. Tableau `pip list --outdated` et diff identiques à la leçon.
- Le premier YAML se charge avec PyYAML, avec la structure décrite. Le second est couvert par `releve-yaml.txt`.
- Les autres phrases sourcées sont fidèles aux pages lues : cinq PR, 3 jours, lundi, 90 jours, fork, secrets, commande `@dependabot ignore this major version`.
- Concordance avec 10.4 : `pull_request`, `requirements.txt` et Python 3.14 concordent. Avec 10.3 : l'absence des secrets habituels pour Dependabot est cohérente avec la règle des forks.
- Schéma rendu en image : lisible, juste, conforme à son texte alternatif.
- Aucun secret, aucune donnée personnelle, aucun assistant de code recommandé, aucune dépense.
- Mini-exercices : réponses justes ; les cinq corrections du second sont bien cinq.
- `outils/contenu.py` signale 16 bloquants, tous liés au front matter et aux sections du cadre, absents d'une leçon isolée. Son alerte (2 `<Erreur>`, 3 attendues) se juge sur le chapitre assemblé.
- Glossaire : les trois termes en gras sont absents de `docs/glossaire.md`, mais proposés au journal. À ajouter à l'intégration.

## Non vérifié

- L'interface réelle de GitHub et le comportement réel de Dependabot (aucune action sur GitHub). La cible 2.33.0 est déduite du code et des avis, pas d'une PR observée.
- Les commandes sous Ubuntu 26.04 (WSL) avec Python 3.14.
- La taille de 2,4 Mo : relevé du rédacteur relu, non remesuré sous Linux.
- Les prononciations.
- Si la limite de cinq PR vaut par famille ou pour tout le dépôt.
