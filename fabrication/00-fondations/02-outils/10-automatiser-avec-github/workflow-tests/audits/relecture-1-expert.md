# Relecture expert (étape 8) — `0.2/workflow-tests` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Version relue : `lecon.mdx`, md5 `612fb2c185305cd4e6a6a207ebd204b2`.
Point de départ : `audits/tableau-faits.md` (20 lignes, chacune comparée à sa citation).
Pages ouvertes : f8c3934a571ef73d (events), f2dd021d3f474ca6 (syntaxe), ec1d05fb3c700102 (expressions), e629f0c8eced120c (forks), 884324c8e6623d65 (journaux), e26116cfb0d6a830 (facturation), 1f13c1065ab88e78 et e8f8407986df089f (setup-python), 0f8a20be0238a262 et f2e9efff4c2c2730 (checkout), 67ebfe922122c3d1 (runner-images), f54b1c55794c7238 (Ruff).

**Bilan : 0 bloquant, 4 majeurs, 9 mineurs.**

## Contrôles relancés par le relecteur

- `contenu.py … --lecon 00-fondations/02-outils workflow-tests --executer` : 0 bloquant, 0 alerte. `sources.py` : 0 bloquant, 10 alertes, dont aucune ne demande une correction (dates de relevés).
- Fichiers extraits de la leçon et rejoués (Python 3.14.8, pytest 9.0.3, ruff 0.17.6, macOS) : exemple 1 vert ; exemple 2 (`3400 == 7700`, ligne 5, `1 failed, 1 passed`) ; correction d'Aïcha verte ; exemple 3 (`F841`, `commande.py:8:5`, code 1) ; `pytest` seul (`No module named 'commande'`). Tout est identique à la leçon, durées mises à part. `git status` montre bien cinq fichiers.
- Les cinq blocs YAML se chargent avec PyYAML, avec la structure décrite.
- 13 Mo : paquets Linux x86-64 pour Python 3.14 téléchargés à nouveau, environ 12 Mo. Correct.
- `@v7` pour les deux actions : confirmé par les README et les pages « releases » (v7.0.1 et v7.1.0) en cache, lues le 26 décembre 2026.
- Schéma : juste, lisible, accordé au texte et au texte alternatif ; le sens ne repose pas sur la couleur seule.
- Sécurité : `permissions` minimales, aucun secret, comptes fictifs, aucun journal GitHub inventé. Aucune copie de source au-delà d'une phrase.
- Aucun workflow n'a été lancé sur GitHub (règles 19 et 31).

## Bloquant

Aucun.

## Majeur

- **M1** [majeur] lecon.mdx:320-348 — Le mini-exercice 2 donne la partie 1 de l'exercice clé ex43.
  - Preuve : `consignes-exercices.md`, ex43, point 1 : produire `mes-exercices.yml`, qui, « à chaque push sur la branche `mes-exercices` », lance `python outils/check.py` sur une liste d'exercices. La solution donne le bloc `on:` avec cette branche, l'installation de `outils/requirements.txt` et la ligne `check.py`, puis dit que le reste de `tests.yml` ne change pas. En recollant les morceaux, Awa a tout le fichier. Il ne lui reste qu'à remplacer un chemin par une liste.
  - Correction : garder la compétence (filtrer une branche, adapter deux `run:`), changer le cas. Voir la réponse 1 plus bas.

- **M2** [majeur] lecon.mdx:127 — Le cas de la pull request **en conflit** est laissé sans verdict (défaut 5 de `redaction.md`). La leçon dit « ouverte et sans conflit », mais pas ce qui se passe sinon.
  - Preuve : même page que `gh-events` (f8c3934a571ef73d, ligne 1464) : « Workflows will not run on `pull_request` activity if the pull request has a merge conflict. The merge conflict must be resolved first. » Awa verrait une pull request sans résultat `pull_request` et chercherait l'erreur dans son YAML.
  - Correction : ajouter une phrase, par exemple « S'il y a un conflit, le workflow ne se lance pas pour la pull request : règle d'abord le conflit[^gh-events]. », avec un fait et sa citation dans `sources.yaml`. Une ligne dans le tableau de diagnostic serait utile aussi (« Aucune exécution pour la pull request »).

- **M3** [majeur] lecon.mdx:290-305 — La solution du mini-exercice 1 se trompe d'étape en échec et ne dit pas l'effet de l'erreur 2.
  - Preuve : dans l'énoncé, `setup-python` est la **première** étape, avec `3.1`. Le catalogue de l'action (`actions/python-versions`, `versions-manifest.json`, lu le 26 décembre 2026) contient une seule version 3.1.x, la 3.1.4, pour Windows (`win32`) seulement, donc rien pour `ubuntu-latest`. L'étape 1 échoue donc (déduction, non essayée sur GitHub), et `pip install` n'est jamais lancé. Or la solution écrit : « À l'étape `pip install` […] l'installation échoue, et la suite est sautée. » Elle contredit la règle que la leçon enseigne, l'arrêt à la première erreur.
  - Correction : dire d'abord que `3.1` fait échouer `setup-python`, première étape, car cette version n'existe pas pour ce runner. Puis : « Une fois ce point corrigé, `pip install` échouerait à son tour, car `checkout` arrive trop tard. » C'est aussi une bonne illustration de la ligne 155 (« tu ne vois qu'un problème à la fois »). Sans page lue avec `lire_page.py`, présenter la première phrase comme une déduction.

- **M4** [majeur, conformité au glossaire] lecon.mdx, tout le texte — « étape » (27 fois) là où le chapitre enseigne « step ».
  - Preuve : `docs/glossaire.md` classe **step (le)** en catégorie A ; la leçon 10.1 emploie « step » partout (31 fois). Ici, `step` n'apparaît que 4 fois, `steps:` du YAML compris. Awa ne retrouve pas le mot qu'elle vient d'apprendre et que l'écran de GitHub affiche.
  - Correction : écrire « step » dans la prose, le tableau, l'encadré « À retenir » et le schéma si le mot y figure. Garder « étape » pour un sens non technique. Si l'intégrateur préfère « étape », c'est 10.1 et le glossaire qu'il faut changer.

## Mineur

- **m1** [mineur] lecon.mdx:125 — « mise à jour (`synchronize`) » : la phrase est juste, mais f3 ne la prouve pas. La même page la prouve ailleurs. Voir la réponse 3. Correction : ajouter le fait, retirer le doute du journal ; aucune phrase à changer.
- **m2** [mineur] lecon.mdx:256 — « `check.py` renvoie `1` en cas d'échec, et `0` quand tout passe » oublie le code `2`. Preuve : chemin inexistant essayé, « Aucun exercice trouvé dans … (il faut un dossier tests/). », code 2 (`main()` dans `outils/check.py`). C'est l'erreur la plus probable dans un workflow : une faute de frappe dans le chemin. Correction : « … et `2` s'il ne trouve aucun exercice à ce chemin. Le job est rouge dans les deux cas. »
- **m3** [mineur] lecon.mdx:121, 139, 231, 366 — `ruff check` est réduit au « style ». L'exemple 3 montre une variable inutilisée (`F841`), que `ruff rule F841` décrit comme « likely a mistake », pas comme un défaut de style. Correction : « vérifie le style et repère des oublis, comme une variable inutilisée ». Le nom du step peut devenir « Vérifier le code avec ruff ».
- **m4** [mineur] lecon.mdx:290 — « Koffi veut Python 3.10 » : cette version n'est plus maintenue depuis octobre 2026 (PEP 619 et calendrier du guide des développeurs Python, recherche web du 26 décembre 2026 ; le jour exact varie selon les sites). Elle est aussi sous le minimum de la formation (3.11). L'exemple reste le meilleur pour le piège YAML. Correction : ajouter « pour un ancien projet ».
- **m5** [mineur] lecon.mdx:235 — La règle créée en 10.3 exige le job `verifier`, pas `tests`. Sans rien changer, un job `tests` rouge ne bloquera pas la fusion, même sur un dépôt protégé. Correction : « Ajoute le job `tests` aux contrôles exigés, comme dans cette leçon. »
- **m6** [mineur] lecon.mdx:173-222 — Les exemples 2 et 3 ne disent pas si Awa doit les rejouer. Correction : une phrase, « Tu peux rejouer la scène sur ton PC : change le code, lance les tests, puis reviens en arrière avec `git restore commande.py`. » (après le commit de la ligne 164, sinon il n'y a rien à restaurer).
- **m7** [mineur] lecon.mdx:127 — « un push sur une branche qui a déjà sa pull request lance deux exécutions » ne vaut que pour une branche du **même dépôt**. Depuis un fork, le push se produit dans le fork, où les workflows sont inactifs par défaut (ligne 258). Correction : ajouter « du même dépôt ».
- **m8** [mineur] lecon.mdx:3 — Continuité du fil rouge. En 10.3, Koffi fusionne alors que le workflow « était rouge ». En 10.4, les mêmes tests n'ont été lancés par personne. C'est la même histoire, avec deux causes. À accorder par l'intégrateur : par exemple, dire ici que le workflow de 10.1 ne vérifiait que `index.md`, donc restait vert.
- **m9** [mineur] lecon.mdx:171 — Il manque la condition « connectée à ton compte ». Preuve : 884324c8e6623d65, ligne 547, « You must be logged in to a GitHub account to view workflow run information, including for public repositories. » Déjà dit en 10.1 : quatre mots suffisent.

## Réponses aux trois points

### 1. Le mini-exercice 2 donne-t-il trop d'ex43 ?

Oui (M1). Pour l'alléger, changer de dépôt et de commande. Énoncé proposé :

> Koffi veut un second workflow, plus court, dans `site-karite`. Il doit réagir seulement à un push sur la branche `page-prix`. Les packages sont listés dans `requirements-dev.txt`. Il doit lancer un seul fichier de tests, `tests/test_commande.py`. Pour limiter un push à une branche, on écrit `branches: [nom-de-la-branche]` sous `push:`[^gh-events]. Écris le bloc `on:` et les deux steps `run:` à changer. Le step `ruff check` disparaît.

Solution attendue : `branches: [page-prix]`, `python -m pip install -r requirements-dev.txt`, `python -m pytest tests/test_commande.py` (commande essayée : 2 tests réussis, code 0). Le raisonnement actuel sur `checkout` et `permissions` reste valable.

La section « La même idée pour tes exercices » (237-258) peut rester : elle montre la commande et ses codes de sortie en local, sans YAML. Elle annonce déjà la branche `mes-exercices`. L'énoncé d'ex43 devra dire lui-même que les packages sont dans `outils/requirements.txt`.

### 2. Les commandes de `outils/check.py` marcheraient-elles dans un job, sur un fork ?

Oui, d'après l'essai local ; non essayé sur GitHub. Essai : clone neuf du dépôt, branche `mes-exercices`, `.venv` neuf en Python 3.14.8, environnement vidé (`env -i`, `HOME` inexistant, pas de `LANG`).

| Vérification | Résultat |
| --- | --- |
| `python -m pip install -r outils/requirements.txt` | réussit, code 0 |
| `check.py` sur `01-se-reperer-et-chemins`, starter vide | 3 échecs, code 1 |
| le même, avec la solution copiée dans `starter/` | « tous les tests passent », code 0 |
| chemin inexistant | « Aucun exercice trouvé », code 2 |
| `check.py templates/exercice` | 6 échecs, code 1, comme dans la leçon |
| exercices 17, 22, 33, 35, 37 et 38 (`--cible solution`), sans identité Git | tous réussis |

- `check.py` lance `pytest` avec `sys.executable`, donc avec le Python de `setup-python`. Il règle lui-même sa sortie en UTF-8. Il bloque le réseau pendant les tests, pas pendant l'installation.
- **Réserve sur PyYAML 6.0.2** : pas de paquet prêt pour Python 3.14 sous Linux x86-64 (`pip download --only-binary=:all:` ne propose que 6.0.3 à 6.0.5). `pip` télécharge donc les sources et les compile. Cela a réussi ici, y compris avec un compilateur C rendu inutilisable : `setup.py` se replie sur la version en Python pur. Le README de `actions/runner-images` cite d'ailleurs GCC parmi les outils des images. L'étape est seulement plus lente. Rien à changer dans la leçon.
- `verifier.yml` ne se lance que sur `main` et sur les pull requests : un push sur `mes-exercices` ne le déclenche pas.
- La leçon rappelle bien d'activer Actions dans le fork (f6).

### 3. `synchronize` traduit par « mise à jour » sans source

La traduction est exacte, et la source est **déjà citée**. Page « Events that trigger workflows » (f8c3934a571ef73d, lignes 1472 et 1787) : « For example, if no activity types are specified, the workflow runs when a pull request is opened or reopened or when the head branch of the pull request is updated. » Rapprochée de f3 (« opened, synchronize, or reopened »), elle montre que `synchronize` correspond à « the head branch […] is updated ». Ajouter ce fait à `sources.yaml` et dans la table des affirmations, puis retirer le doute du journal. Le renvoi `[^gh-events]` reste le bon.
Précision utile, facultative : « mise à jour par un nouveau push ».

## Signalements hors de la leçon (pour l'intégrateur ou le mainteneur)

- **Module 0.1, chapitre 19, ligne 905** : « Par défaut, Ruff vérifie surtout `E` et `F` » est faux avec Ruff 0.17.6. `ruff check --isolated --show-settings` montre que beaucoup d'autres règles sont actives, dont `I001`, et la page de Ruff en cache parle de catégories (*correctness*, *suspicious*, *complexity*, *performance*, *style*). Le doute du journal est donc confirmé.
- **`outils/requirements.txt`** : passer PyYAML à 6.0.3 ou plus éviterait la compilation sous Python 3.14, aussi chez Awa au module 0.0.
- `verifier.yml` emploie encore `checkout@v4`, `setup-python@v5` et Python 3.11 (déjà noté au journal du chapitre).

## Non vérifié

- Le comportement réel sur GitHub : durée, texte des erreurs de `setup-python` avec `3.1`, affichage des steps, double exécution.
- L'installation sur un vrai runner Ubuntu 26.04 : essais faits sous macOS x86-64 seulement.
- Tous les exercices du module sous Python 3.14 : seuls sept ont été lancés.
- Le jour exact de la fin de maintenance de Python 3.10 : les sites consultés se contredisent.
