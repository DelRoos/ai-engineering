---
id: "7.9"
titre: "Architecture distribuée de collecte"
parcours: "07-collecte-automatisation"
promesse: "Répartir une collecte entre plusieurs machines, sans perdre une page ni surcharger un site, même quand une machine tombe en panne."
question_saut: "Tu sais déjà faire collecter plusieurs workers ensemble, avec reprise après panne et sans dépasser les limites des sites ?"
qcm: true
prerequis: ["0.8", "4.10", "7.3"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.9 — Architecture distribuée de collecte

## Extrait du programme

- **Contenu** : Coordination (leader et workers, heartbeat), files de messages (Redis Streams, RabbitMQ, Kafka, SQS), partitionnement par domaine, ordonnancement, verrous distribués (Redis, etcd), idempotence, backpressure, reprise et rejeu, traces OpenTelemetry, étude de Common Crawl, Scrapy Cluster, Frontera et Crawlee
- **Exercice clé** : TP 7.9 : un crawler distribué qui survit à la panne d'un worker

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Décider s'il faut distribuer une collecte, et dessiner son architecture. | ex01 à ex03, qcm |
| O2 | Choisir une file de messages et régler ses garanties de livraison. | ex04 à ex07, qcm |
| O3 | Répartir les URL entre workers en respectant la limite de chaque site. | ex08 à ex11, exercice clé (ex20), qcm |
| O4 | Rendre une collecte idempotente et la reprendre après une panne sans perte. | ex12 à ex15, exercice clé (ex20), qcm |
| O5 | Mesurer un crawler distribué et écrire son runbook. | ex16 à ex19, exercice clé (ex20), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Quand et comment distribuer une collecte | 3 |
| 2 | Les files de messages | 4 |
| 3 | Partager le travail et rester poli | 4 |
| 4 | Survivre aux pannes | 4 |
| 5 | Observer, mesurer et exploiter | 5 |

## Notions, dans l'ordre

Le module 7.3 a montré un crawler sur une machine, et une première répartition. Le module 4.10 a posé la théorie des systèmes distribués. Ici, on les réunit : d'abord quand distribuer, puis les files, le partage du travail, les pannes, et enfin l'exploitation.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `limites-une-machine` | Ce qui limite une seule machine : réseau, processeur, mémoire, politesse | O1 |
| 1 | `distribuer-ou-pas` | Distribuer ou non : le coût caché de chaque machine ajoutée | O1 |
| 1 | `leader-et-workers` | Un coordinateur et des workers : qui décide, qui collecte | O1 |
| 1 | `heartbeat-pannes` | Le heartbeat : savoir qu'un worker est mort, ou seulement lent | O1 |
| 1 | `architectures-reference` | Lire quatre architectures : Common Crawl, Scrapy Cluster, Frontera, Crawlee | O1 |
| 2 | `role-file-messages` | Pourquoi une file entre celui qui trouve les URL et celui qui les collecte | O2 |
| 2 | `redis-streams-collecte` | Redis Streams : groupes de consommateurs et messages en attente | O2 |
| 2 | `rabbitmq-acquittement` | RabbitMQ : acquittement, priorité et file des échecs | O2 |
| 2 | `kafka-journal-partitions` | Kafka : un journal découpé en partitions, qu'on peut relire | O2 |
| 2 | `files-gerees-cloud` | Les files gérées comme SQS : ce qu'on délègue, ce qu'on paie | O2 |
| 2 | `garanties-livraison` | Au plus une fois, au moins une fois : ce que chaque garantie impose au code | O2 |
| 3 | `partition-par-domaine` | Partager par domaine plutôt que par URL | O3 |
| 3 | `hachage-coherent-domaines` | Le hachage cohérent : ajouter un worker sans tout redistribuer | O3 |
| 3 | `sites-geants-desequilibre` | Le site géant qui occupe un seul worker : repérer et corriger un déséquilibre | O3 |
| 3 | `token-bucket-partage` | Une limite de débit partagée entre tous les workers | O3 |
| 3 | `ordonnancer-urls` | Ordonner : priorité, fraîcheur et délai entre deux visites | O3 |
| 3 | `verrous-distribues` | Les verrous distribués : Redis, etcd, et leurs pièges | O3 |
| 4 | `idempotence-collecte` | L'idempotence : traiter deux fois la même page sans doublon | O4 |
| 4 | `acquitter-au-bon-moment` | Acquitter après l'écriture, jamais avant | O4 |
| 4 | `backpressure-collecte` | La backpressure : ralentir quand le stockage ne suit plus | O4 |
| 4 | `reprises-attente-croissante` | Les reprises : attente croissante, hasard et nombre maximum | O4 |
| 4 | `file-des-echecs` | La file des échecs : isoler une page qui casse tout | O4 |
| 4 | `rejouer-une-collecte` | Rejouer une partie de la collecte à partir du journal | O4 |
| 5 | `traces-distribuees-collecte` | Suivre une page d'un bout à l'autre avec OpenTelemetry | O5 |
| 5 | `mesures-utiles-crawler` | Les mesures utiles : débit, retard de la file, erreurs par site | O5 |
| 5 | `mesurer-passage-echelle` | Un, deux, trois workers : mesurer le gain réel | O5 |
| 5 | `simuler-des-sites` | Simuler des sites et accélérer l'horloge pour tester | O5 |
| 5 | `provoquer-des-pannes` | Provoquer des pannes exprès, dans un cadre contrôlé | O5 |
| 5 | `runbook-crawler` | Le runbook : quoi faire à trois heures du matin | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| worker, leader | A | `leader-et-workers` |
| heartbeat | A | `heartbeat-pannes` |
| file de messages (message queue) | B | `role-file-messages` |
| partition, sharding | A | `partition-par-domaine` |
| token bucket | A | `token-bucket-partage` |
| idempotence | B | `idempotence-collecte` |
| backpressure | A | `backpressure-collecte` |
| runbook | A | `runbook-crawler` |

## Fil rouge et ancrage local

- **Situation** : Une coopérative de Parakou veut suivre les prix des intrants agricoles sur 50 sites de vendeurs. Son crawler tourne sur un vieux portable : il met deux jours, et chaque coupure de courant l'oblige à tout reprendre. Tu le transformes en collecte distribuée qui reprend là où elle s'est arrêtée.
- **Personnages** : Bio Guera, responsable des achats de la coopérative ; Rachidatou, technicienne ; toi, en charge de la collecte.
- **Données utilisées** : 50 sites simulés, générés par un script et servis en local ; aucune donnée réelle.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.9-ex01 à ex03 | Quand et comment distribuer une collecte | O1 | 1 | non |
| 7.9-ex04 à ex07 | Les files de messages | O2 | 2 | non |
| 7.9-ex08 à ex11 | Partager le travail et rester poli | O3 | 2 | non |
| 7.9-ex12 à ex15 | Survivre aux pannes | O4 | 3 | non |
| 7.9-ex16 à ex19 | Observer, mesurer et exploiter | O5 | 3 | non |
| 7.9-ex20 | Exercice clé : un crawler distribué qui survit à la panne d'un worker | O3, O4, O5 | 3 | oui → GRILLE.md (README et RUNBOOK) |

L'exercice clé est le TP 7.9 du programme : un coordinateur, trois workers, 100 000 pages simulées sur 50 sites, et un worker tué en pleine collecte. Sur un PC à 2 cœurs, la version à 20 000 pages est acceptée, avec une extrapolation expliquée.

## Épreuve de niveau expert

**Épreuve** : le crawler distribué perd parfois des pages, sans message d'erreur, quand un worker redémarre. Trouver la cause dans les traces, la reproduire avec une panne provoquée, corriger, puis justifier le choix de la file de messages pour un volume dix fois plus grand.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi une livraison « au moins une fois » oblige à un traitement idempotent |
| Diagnostiquer | La page perdue, suivie dans les traces jusqu'à l'acquittement trop tôt |
| Choisir | Redis Streams, RabbitMQ ou Kafka, selon le volume, le rejeu et l'exploitation |
| Implémenter | Une correction prouvée par un test qui tue un worker au pire moment |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Files de messages et groupes de consommateurs | établie | autonome, en local avec Docker |
| Partage par domaine et hachage cohérent | établie | autonome, en local |
| Verrou distribué avec Redis | établie, garanties discutées | expérience qui montre ses limites |
| Kafka à plusieurs nœuds | coûteuse sur 8 Go | un seul nœud, puis lecture documentée |

## Ressources matérielles

- **RAM maximale** : environ 4 Go avec Redis, trois workers et les sites simulés ; Kafka se lance seul, à part
- **Téléchargements** : images Docker, quelques centaines de Mo, une seule fois ; taille exacte à relever à l'étape 2
- **Temps de calcul le plus long** : à mesurer à l'étape 2 ; les tests automatiques utilisent une version réduite de moins de 30 secondes
- **Dépendances nouvelles** : redis, pika, opentelemetry-sdk
- **API payante** : aucune ; SQS est décrit, jamais exigé

## Point de contrôle sécurité et éthique

- Distribuer ne sert pas à échapper à une limite : la limite de débit d'un site vaut pour l'ensemble des workers.
- Les essais de charge visent uniquement des sites simulés en local.
- Les files et les tableaux de bord ne sont jamais ouverts sur Internet sans authentification.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) | anglais | documentation | accès libre | Les groupes de consommateurs et les messages en attente. |
| [RabbitMQ, la documentation](https://www.rabbitmq.com/docs) | anglais | documentation | accès libre | L'acquittement et la file des échecs. |
| [Apache Kafka, la documentation](https://kafka.apache.org/documentation/) | anglais | documentation | accès libre | Le journal et les partitions. |
| [Scrapy Cluster](https://github.com/istresearch/scrapy-cluster) | anglais | dépôt | licence du dépôt | Une architecture réelle, à lire comme étude de cas. |
| [Frontera](https://github.com/scrapinghub/frontera) | anglais | dépôt | licence du dépôt | La gestion des URL à visiter, séparée de la collecte. |
| [OpenTelemetry pour Python](https://opentelemetry.io/docs/languages/python/) | anglais | documentation | accès libre | Suivre une page d'un service à l'autre. |
| [Crawlee pour Python](https://crawlee.dev/python/) | anglais | documentation | accès libre | Comparer avec une bibliothèque récente. |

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

- TODO(vérifier) : l'état de maintenance de Scrapy Cluster et de Frontera au moment d'écrire le cours ; s'ils sont abandonnés, les présenter comme études historiques.
- TODO(vérifier) : la mémoire et le temps réels du TP sur la machine minimale.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
