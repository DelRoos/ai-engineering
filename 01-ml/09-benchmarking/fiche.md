---
id: "1.9"
titre: "Benchmarking rigoureux et méthodologie de mesure"
parcours: "01-ml"
promesse: "Mesurer la vitesse d'un programme sans te tromper, et annoncer un gain que n'importe qui peut vérifier."
question_saut: "Tu sais déjà donner un intervalle de confiance sur une latence et repérer un biais dans un benchmark ?"
qcm: true
prerequis: ["0.6", "1.2", "1.8"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-19
---

# Fiche du module 1.9 — Benchmarking rigoureux et méthodologie de mesure

## Extrait du programme

- **Contenu** : Warm-up, répétitions, variance, valeurs aberrantes ; biais de mesure (cache CPU, JIT, thermal throttling, charge du système, ordre des tests) ; intervalles de confiance sur une latence (bootstrap, percentiles) ; comparer deux implémentations (Mann-Whitney, bootstrap apparié) ; reproductibilité (seeds, versions, environnement, matériel) ; rapporter un benchmark (moyenne ± écart-type, P50/P95/P99, nombre de runs, matériel, code)
- **Exercice clé** : TP 1.9 : benchmark statistiquement valide de 3 implémentations

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Chronométrer une fonction et décrire la dispersion des temps obtenus. | ex01 à ex03, qcm |
| O2 | Provoquer un biais de mesure, le chiffrer, puis le corriger. | ex04 à ex07, exercice clé (ex19), qcm |
| O3 | Résumer une latence par des percentiles et un intervalle de confiance. | ex08 à ex10, exercice clé (ex19), qcm |
| O4 | Décider si une implémentation est plus rapide, et de combien. | ex11 à ex14, exercice clé (ex19), qcm |
| O5 | Écrire un benchmark que quelqu'un d'autre peut relancer et contester. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Une mesure n'est pas un résultat | 3 |
| 2 | Les biais de mesure | 4 |
| 3 | Résumer une latence | 3 |
| 4 | Comparer deux implémentations | 4 |
| 5 | Reproduire et rapporter | 5 |

## Notions, dans l'ordre

Le module 0.6 a donné les outils statistiques : bootstrap, tests, puissance. Le module 1.6 a mesuré la qualité d'un modèle. Ici, on mesure un temps d'exécution, et c'est la machine elle-même qui trouble la mesure. Les modules 2.7, 4.11 et 4.12 réutilisent cette méthode.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `question-du-benchmark` | Quelle question pose ton benchmark ? | O1 |
| 1 | `choisir-chronometre` | Le bon chronomètre : temps réel ou temps processeur | O1 |
| 1 | `timeit` | Mesurer une opération très courte avec timeit | O1 |
| 1 | `repeter-mesure` | Dix mesures, dix temps différents : la variance | O1 |
| 1 | `forme-des-temps` | La forme des temps : un minimum net, une longue queue | O1 |
| 1 | `valeurs-aberrantes` | Les valeurs aberrantes : enquêter avant de supprimer | O1 |
| 2 | `warm-up` | Le warm-up : les premiers passages ne comptent pas | O2 |
| 2 | `compilation-jit` | Le JIT : mesurer la compilation ou le calcul ? | O2 |
| 2 | `cache-processeur` | Le cache du processeur : la même fonction, plus vite ou moins vite | O2 |
| 2 | `thermal-throttling` | Le processeur chauffe et ralentit : thermal throttling | O2 |
| 2 | `charge-du-systeme` | Les autres programmes volent du temps | O2 |
| 2 | `ordre-des-tests` | L'ordre des tests : alterner pour être juste | O2 |
| 2 | `travail-inegal` | Comparer le même travail : types, threads et résultat | O2 |
| 3 | `moyenne-ou-mediane` | Moyenne, médiane ou minimum : que rapporter ? | O3 |
| 3 | `percentiles` | P50, P95, P99 : lire la queue | O3 |
| 3 | `combien-de-runs` | Combien de runs pour un P99 ? | O3 |
| 3 | `bootstrap-latence` | Un intervalle de confiance par bootstrap | O3 |
| 3 | `mesures-liees` | Des mesures qui se suivent se ressemblent : relancer le processus | O3 |
| 4 | `speedup` | Le speedup : un rapport, avec son intervalle | O4 |
| 4 | `mann-whitney` | Le test de Mann-Whitney, et ce qu'il compare vraiment | O4 |
| 4 | `mesures-appariees` | Mesurer par paires pour annuler le bruit commun | O4 |
| 4 | `bootstrap-apparie-latence` | Le bootstrap apparié sur deux latences | O4 |
| 4 | `significatif-ou-utile` | Significatif ne veut pas dire utile | O4 |
| 5 | `decrire-environnement` | Décrire la machine, les versions et les réglages | O5 |
| 5 | `figer-le-hasard` | Figer les données et les graines | O5 |
| 5 | `script-benchmark` | Un script de benchmark réutilisable | O5 |
| 5 | `memes-chiffres-ou-classement` | Même machine, mêmes chiffres ; autre machine, même classement | O5 |
| 5 | `rapport-benchmark` | Rapporter : tableau, graphique, méthode et limites | O5 |
| 5 | `critiquer-benchmark` | Critiquer le benchmark d'un autre | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| benchmark | A | `question-du-benchmark` |
| warm-up | A | `warm-up` |
| JIT (just-in-time) | A | `compilation-jit` |
| cache | A | `cache-processeur` |
| thermal throttling | A | `thermal-throttling` |
| latence (latency) | B | `moyenne-ou-mediane` |
| percentile | B | `percentiles` |
| run | A | `combien-de-runs` |
| bootstrap | A | `bootstrap-latence` |
| speedup | A | `speedup` |

## Fil rouge et ancrage local

- **Situation** : À Tunis, un site de petites annonces veut montrer des annonces semblables à celle qu'on regarde. Un développeur annonce une nouvelle version « 40 fois plus rapide ». Sa collègue relance le même code et trouve 12 fois. Les deux sont de bonne foi. Tu dois trouver d'où vient l'écart, puis donner un chiffre défendable.
- **Personnages** : Yassine, développeur ; Rim, responsable du site.
- **Données utilisées** : 10 000 vecteurs fictifs produits par un script à graine fixe ; aucun téléchargement.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 1.9-ex01 à ex03 | Une mesure n'est pas un résultat | O1 | 1 | non |
| 1.9-ex04 à ex07 | Les biais de mesure | O2 | 2 | non |
| 1.9-ex08 à ex10 | Résumer une latence | O3 | 2 | non |
| 1.9-ex11 à ex14 | Comparer deux implémentations | O4 | 2 | non |
| 1.9-ex15 à ex18 | Reproduire et rapporter | O5 | 3 | non |
| 1.9-ex19 | Exercice clé : benchmark statistiquement valide de 3 implémentations | O2, O3, O4, O5 | 3 | oui → GRILLE.md (METHODOLOGY.md) |

L'exercice clé est le TP 1.9 du programme : la similarité cosinus entre un vecteur et 10 000 autres, en Python pur, en NumPy et avec Numba ou Cython. Deux points sont à traiter dans l'énoncé. Avec 50 runs, le P99 est presque la plus grande valeur mesurée : l'apprenant le donne avec son intervalle, puis ajoute des runs aux versions rapides. Le critère de ±5 % porte sur la médiane, secteur branché et autres programmes fermés. Les tests automatiques vérifient les calculs sur des temps simulés, dont le vrai écart est tiré au hasard : ils ne dépendent donc pas de la vitesse du PC.

## Épreuve de niveau expert

**Épreuve** : deux rapports se contredisent : l'un conclut que la version A est 15 % plus rapide, l'autre que c'est la version B. Les données brutes et les scripts des deux sont fournis. Trouver pourquoi, refaire la mesure et trancher, ou dire qu'on ne peut pas.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Les biais de chaque rapport, chacun reproduit et chiffré |
| Comparer | Les deux versions mesurées avec un seul protocole : speedup, intervalle de confiance et runs répartis sur plusieurs processus |
| Choisir | La version retenue, ou le refus argumenté de conclure, avec les conditions où le choix s'inverserait |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Warm-up, répétitions et ordre alterné | établie | autonome, en local |
| Bootstrap et bootstrap apparié | établie | autonome, en local ; peu fiable sur un P99 mesuré avec peu de runs |
| Test de Mann-Whitney | établie | autonome, en local ; suppose des mesures indépendantes |
| Fixer la fréquence ou le cœur du processeur | établie, selon le système | démonstration facultative : le réglage est souvent impossible sous WSL |

## Ressources matérielles

- **RAM maximale** : moins de 1 Go
- **Téléchargements** : Numba et ses dépendances ; taille installée à relever à l'étape 2
- **Temps de calcul le plus long** : quelques minutes pour la série complète, surtout à cause de la version en Python pur ; moins de 30 secondes pour chaque test automatique
- **Dépendances nouvelles** : numba, scipy ; Cython en option, car il demande un compilateur C
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un benchmark flatteur trompe ceux qui décident : le rapport montre aussi les mesures défavorables et les essais écartés.
- La description de la machine ne contient ni nom d'utilisateur, ni nom du PC, ni chemin personnel.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [timeit, la documentation de Python](https://docs.python.org/3/library/timeit.html) | anglais | documentation | accès libre | L'outil de base pour mesurer un petit code. |
| [pyperf](https://pyperf.readthedocs.io/en/latest/) | anglais | documentation | accès libre | Un outil sérieux, qui relance plusieurs processus. |
| [pyperf, régler le système](https://pyperf.readthedocs.io/en/latest/system.html) | anglais | guide | accès libre | Les réglages qui réduisent le bruit de la machine. |
| [SciPy, bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) | anglais | documentation | accès libre | Calculer un intervalle de confiance. |
| [SciPy, mannwhitneyu](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html) | anglais | documentation | accès libre | Le test, ses hypothèses et ses limites. |
| [Active Benchmarking (Brendan Gregg)](https://www.brendangregg.com/activebenchmarking.html) | anglais | article | accès libre | Vérifier ce qu'on mesure pendant qu'on le mesure. |
| [Numba en 5 minutes](https://numba.readthedocs.io/en/stable/user/5minguide.html) | anglais | guide | accès libre | Compiler une fonction, et ne pas mesurer la compilation. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date :
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : le critère de ±5 % sur la même machine, à mesurer sur un PC portable d'entrée de gamme pendant l'étape 2.
- TODO(vérifier) : la version de Numba compatible avec la version de Python et de NumPy retenue.
- TODO(vérifier) : la dimension des vecteurs du TP, à choisir pour que 50 runs en Python pur durent moins de deux minutes sur la machine minimale.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
