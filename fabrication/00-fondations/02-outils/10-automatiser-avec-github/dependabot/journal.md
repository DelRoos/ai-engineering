# Journal de fabrication — `0.2/dependabot`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : options de `dependabot.yml` et délai par défaut ; alertes et mises à jour de sécurité (en français) ; « Managing pull requests for dependency updates » ; failles connues de `requests` ; pause de Dependabot après 90 jours.
- 18 pages retenues : 13 de `docs.github.com/en` (règle 18), l'avis de sécurité GHSA-9hjg-9r4m-mvj7, l'historique de `requests`, semver.org en français, deux pages de pip.
- Un cas réel plutôt qu'inventé : `requests` avant 2.32.4 (CVE-2024-47081). L'avis et l'historique du projet concordent.
- Les deux pages de pip étaient en cache : `date_consultation` = 2026-12-18.

### Écarté
- Pages `docs.github.com/fr` et « enterprise-server » (règle 18).
- Pages de vendeurs de sécurité (OX Security, Snyk, Datadog) : secondaires, l'avis de GitHub suffit.
- « Automating Dependabot with GitHub Actions » (fusion automatique) : une débutante doit décider elle-même.
- Deux adresses ont répondu 404 (personnalisation des PR, ancienne adresse de la page sur la pause) ; une autre page sur la pause a été lue.

### Doutes
- Licence de l'avis de sécurité et de l'historique de `requests` : non vue sur les pages, notée « inconnue ». Courte paraphrase seulement.

## Plan — 2026-12-26

### Décisions
- Le numéro de version vient avant la PR : il sert à la lire.
- Exemple 3 : le test de Koffi ne touche pas `requests`, pour montrer la limite du vert.

### Écarté
- `groups`, `ignore` et `cooldown` dans le fichier : trop d'options pour un premier fichier.
- Installer `ruff` dans l'exemple 1 : téléchargement inutile pour l'idée.

### Doutes
- Aucun de plus.

## Rédaction — 2026-12-26

### Décisions
- Relevés du 26 décembre 2026 dans le dossier temporaire : Git 2.54.0, Python 3.15.0, pip 26.2.1, macOS, avec `script -q /dev/null`. Couleurs, séquences de contrôle et chemins de la machine retirés. Copies dans `audits/releves/`.
- Sortie de `pip list --outdated` : l'avis `[notice]` de pip, affiché après le tableau, est coupé (« extrait »). La ligne `pip` dépend de la version installée : la leçon le dit.
- `git diff` de l'exemple 3 : modification faite à la main, présentée comme telle, jamais comme une vraie PR. Les lignes `diff --git` et `index` sont coupées (« extrait »).
- Taille de 2,4 Mo : `pip download` des roues pour Linux x86_64 et Python 3.14, sans cache.
- Le dépôt du relevé contenait aussi un petit test, absent du dépôt de la leçon ; il ne change ni la sortie de pip ni le diff.
- Les deux fichiers YAML corrects ont été chargés avec PyYAML (`releve-yaml.txt`).
- Rien n'a été poussé sur GitHub : l'écran, les PR et les alertes sont décrits d'après la doc.
- Contrôle ouvert : `outils/contenu.py`, avec un `grep` sur les limites de mots, pour connaître les bornes. Rien n'a été adapté à l'outil.

### Écarté
- Une sortie de pytest dans l'exemple 3 : elle ferait croire que ce test vérifie `requests`.
- Le titre exact d'une PR de Dependabot : aucune page lue ne le donne.

### Doutes
- La limite de cinq PR : la page ne dit pas clairement si elle vaut par famille. La leçon dit seulement « au plus cinq PR de version ouvertes à la fois ».
- La prononciation de « Dependabot » et de « SemVer » est une approximation, sans source.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Avant la version 2.32.4, `requests` peut les envoyer à un inconnu… » | f2 |
| « cette version a deux défauts de sécurité connus » | f2, f51 |
| « Celle-ci n'est corrigée qu'en 2.33.0. Elle ne touche pas l'usage courant… » | f51, f52 |
| « Épingler une version te protège… » | f1 |
| « une faille connue de tous fait de ton projet une cible » | f3 |
| « L'installation télécharge environ 0,7 Mo » | relevé `releve-taille.txt` |
| « L'option `--outdated` liste les packages dépassés » | f4 |
| Tableau des trois fonctions | f5, f6, f7, f8, f12, f13, f14 |
| « Les alertes portent sur la branche par défaut… » | f9, f10 |
| « la mise à jour de sécurité viserait 2.33.0… 2.34.2 » | déduction annoncée, de f2, f12, f13, f51 et du relevé |
| « GitHub n'envoie pas de message pour toutes les failles déjà présentes » | f55 |
| « puis, à gauche, « Dependabot » et « Vulnerabilities » » | f56 |
| « les alertes ne voient pas tous les problèmes de sécurité » | f11 |
| « Dans la barre latérale, section « Security and quality »… » | f15, f16 |
| « La troisième lit un fichier de ton dépôt » | f17 |
| « `version: 2` est obligatoire et ouvre le fichier » | f18 |
| « `updates` contient une liste… » | f20 |
| « Avec `"pip"`, Dependabot lit les fichiers `.txt` » | f21 |
| « `directory` dit où chercher… » | f22, f23 |
| « un passage par semaine, le lundi par défaut » | f24 |
| « Quand une version plus récente existe… » (actions) | f49 |
| « `uses: actions/checkout@v7` » | règle commune 27 |
| « Dependabot lit le fichier sur la branche par défaut » | f19 ; la phrase suivante est une déduction |
| « Ses premières PR peuvent arriver en quelques minutes » | f25 |
| « Il garde au plus cinq PR de version ouvertes » | f26 |
| « Il ignore une version publiée depuis moins de 3 jours… » | f27, f28 |
| « Il suit seulement les dépendances écrites dans ton fichier » | f50 |
| « Le nombre qui change annonce le risque » et tableau | f29, f30, f31 ; colonne « Ton attention » : conseil de la formation |
| « quand le premier nombre est 0, tout peut changer » | f32 |
| « L'auteur des PR du robot est `dependabot`… » | f33, f34 |
| « jointe au résumé de la PR » | f35 |
| « 2.32.4 corrige… 2.33.0 corrige la seconde ; 2.32.5 abandonne Python 3.8, et 2.33.0… 3.9 » | f37, f38, f53, f54 |
| « Avant l'étape 2, Python utilisait encore `requests` 2.32.3… » | relevé `releve-commandes-v2.txt` |
| « la fusion la marque comme résolue » | f48 |
| « Dependabot refait alors la seconde… 30 jours » | f40, f59 |
| « Ouvre d'abord l'onglet « Insights »… Tu y vois… » | f57, f58 |
| « ne reçoit pas les secrets habituels du dépôt » | f36 |
| « Dependabot n'y démarre pas seul » (fork) | f45, f46 |
| « ouverte plus de 90 jours, sans agir… il reprend » | f42, f43, f44 |
| « Après ton commit, Dependabot ne fera plus de rebase » | f41 |
| « Écris `@dependabot ignore this major version`… rouvre la PR ou passe toi-même… » | f39 |
| « N'ignore pas ainsi une mise à jour de sécurité » | conseil de la formation |
| Mini-exercice 1, noms et numéros | inventés, annoncés comme tels |
| Mini-exercice 2, `"monthly"` | f47 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| Dependabot | A | — | Robot de GitHub qui signale les dépendances à risque et ouvre des pull requests pour les mettre à jour | « di-pènn-da-bott » | 0.2 |
| faille de sécurité (la) | B | *vulnerability* | Défaut d'un logiciel qu'une personne malveillante peut exploiter | « veul-neu-ra-bi-li-ti » | 0.2 |
| gestion sémantique de version (la) | B | *semantic versioning*, SemVer | Convention de numéros `MAJEUR.MINEUR.CORRECTIF` qui annonce le risque d'une mise à jour | « sèm-vèr » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (1 bloquant, 6 majeurs, 9 mineurs). Ces choix remplacent ceux de la partie « Rédaction » quand ils diffèrent (dépôt d'essai, taille, relevés).

### Bloquant
- Cible de sécurité : 2.33.0 au lieu de 2.32.4. Pages lues avec `lire_page.py` avant d'écrire : avis GHSA-gc5v-m9x4-r6x2 (versions touchées « < 2.33.0 », corrigée en 2.33.0) et notes de la version 2.33.0 de `requests`. Faits f51 à f54. La cible est écrite comme une déduction. Mon erreur : l'historique lu donnait déjà cette faille, et je ne l'avais pas prise en compte.
- Une seule faille est racontée (`.netrc`) ; la seconde tient en deux phrases, avec sa nuance (l'usage courant n'est pas touché).
- Le schéma ne cite aucune version : inchangé. Le plan est corrigé.

### Majeurs
- Notes de version : toutes les versions traversées, avec 2.33.0 (faille et abandon de Python 3.9).
- Réinstallation avant l'essai local, dans l'exemple 3 et dans l'erreur « PR rouge ». Rejoué : 2.32.3 avant `pip install -r`, 2.34.2 après.
- Une seule voie : « Enable » pour les alertes et les mises à jour de sécurité, le fichier pour les mises à jour de version. Le bouton ne sert qu'au cas du fork.
- Failles déjà présentes : chemin pour les lire (f55, f56).
- Dépôt de la leçon 10.4, `kara-workflow-tests`, auquel on ajoute `requests`. Une phrase renvoie à cette leçon qui ne l'a pas faite.
- Diagnostic « aucune PR » : l'état dans « Insights » (f57, f58), puis le contenu du fichier en premier point.

### Mineurs
- Tous appliqués : « quelles versions ont une faille », date de `checkout@v7`, dépôt du diff nommé, PR de sécurité séparée du cas de Koffi, 30 jours (f59), « Écarte » et retour possible, commit demandé dans le mini-exercice 2, dépendances transitives, `.netrc` expliqué.
- L'exemple proposé de la faille de `pytest` 9.0.0 n'est pas repris : le dépôt a maintenant `pytest==9.0.3`.

### Relevés refaits
- `audits/releves/releve-commandes-v2.txt` (Git 2.54.0, Python 3.15.0, pip 26.2.1, macOS), dans une copie du dépôt de la leçon 10.4. Il remplace `releve-commandes.txt`, gardé comme trace.
- 0,7 Mo : somme de `requests`, `certifi`, `charset-normalizer`, `idna` et `urllib3` dans `releve-taille.txt` (652 Ko) ; `pytest` et `ruff` sont déjà installés.
- Changement de branche après le commit du mini-exercice 2 : `git status` propre.

### Longueur
- 2 143 mots après les ajouts. Coupes : analogie resserrée, redites de l'exemple 3, des solutions et des transitions.

### Refusé
- Aucune correction refusée.

## Retouche de l'intégrateur (cohérence du chapitre) — 2026-12-26

- « step » pour un élément d'un job ; « notes de version » : intertitre comme les points 1 et 2, terme anglais sorti du gras. Version d'avant : `brouillons/v2.mdx`.

## Corrections après la relecture élève (intégrateur) — 2026-12-26

- gênant 1 : la ligne `requests` s'ajoute dans nano, plus avec `echo >>` (contenu final identique au relevé) ; mineur 8 : le fichier remplace celui de l'exemple 2. Version d'avant : `brouillons/v3.mdx`.
