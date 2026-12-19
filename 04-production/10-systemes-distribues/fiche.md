---
id: "4.10"
titre: "Systèmes distribués pour l'IA"
parcours: "04-production"
promesse: "Faire travailler plusieurs machines ensemble sans perdre, doubler ni contredire une donnée, même quand l'une d'elles tombe."
question_saut: "Tu sais déjà garantir un seul effet par demande, expliquer une élection de leader et prévoir le nombre de workers nécessaires ?"
qcm: true
prerequis: ["0.8", "4.7", "4.9"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 4.10 — Systèmes distribués pour l'IA

## Extrait du programme

- **Contenu** : Files et streams (Kafka, RabbitMQ, Redis Streams, exactly-once) ; cohérence (CAP, ACID et BASE, cohérence éventuelle, notions de CRDT) ; consensus (Raft, notions de Paxos) ; partitionnement (sharding, consistent hashing, hotspots) ; idempotence (clés, déduplication, retry avec backoff exponentiel) ; capacity planning (loi de Little L = λ × W, modélisation de files) ; observabilité distribuée (OpenTelemetry, corrélation des logs, métriques RED et USE)
- **Exercice clé** : TP 4.10 : API idempotente, Raft simplifié et capacity planning

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Expliquer ce qui peut mal tourner entre deux machines, et reproduire ces pannes. | ex01 à ex03, qcm |
| O2 | Choisir une file ou un stream et expliquer sa garantie de livraison. | ex04 à ex07, qcm |
| O3 | Construire une opération que l'on peut répéter sans doubler son effet. | ex08 à ex12, exercice clé (ex28), qcm |
| O4 | Choisir un niveau de cohérence selon ce qu'une erreur coûte. | ex13 à ex15, qcm |
| O5 | Programmer l'élection d'un leader et la réplication d'un journal, et prouver ce qui reste garanti. | ex16 à ex20, exercice clé (ex28), qcm |
| O6 | Répartir des données entre machines et corriger un déséquilibre. | ex21 à ex23, qcm |
| O7 | Prédire le nombre de workers à ±20 %, le vérifier, et suivre une demande entre services. | ex24 à ex27, exercice clé (ex28), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Pourquoi distribuer est difficile | 3 |
| 2 | Files et streams | 4 |
| 3 | Idempotence et reprises | 5 |
| 4 | Cohérence | 3 |
| 5 | Le consensus | 5 |
| 6 | Partitionner | 3 |
| 7 | Prévoir la capacité et observer | 5 |

## Notions, dans l'ordre

Le module 4.9 a dessiné des architectures avec des files, des répliques et des pannes. Ici, on ouvre ces boîtes : comment elles marchent, ce qu'elles garantissent et où elles cassent. On programme les mécanismes en petit, en Python, pour les comprendre avant d'utiliser les outils du métier.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `panne-partielle` | La panne partielle : une machine tombe, les autres continuent | O1 |
| 1 | `reseau-peu-fiable` | Le réseau perd, retarde et mélange les messages | O1 |
| 1 | `lent-ou-mort` | Lent ou mort : ce qu'un délai d'attente ne peut pas dire | O1 |
| 1 | `horloges-et-ordre` | Deux horloges ne sont jamais d'accord : ordonner sans l'heure | O1 |
| 1 | `simuler-pannes` | Simuler des pannes sur son PC, de façon reproductible | O1 |
| 2 | `file-ou-journal` | File ou journal : le message disparaît, ou on peut le relire | O2 |
| 2 | `redis-streams` | Redis Streams : groupes de consommateurs et accusés de réception | O2 |
| 2 | `rabbitmq` | RabbitMQ : échanges, files et messages refusés | O2 |
| 2 | `kafka-partitions` | Kafka : partitions, position de lecture et ordre garanti | O2 |
| 2 | `garanties-de-livraison` | Au plus une fois, au moins une fois | O2 |
| 2 | `exactly-once` | Exactly-once : ce que le mot promet, et ce qu'il ne couvre pas | O2 |
| 3 | `operation-idempotente` | L'idempotence : répéter sans changer le résultat | O3 |
| 3 | `cle-idempotence` | La clé d'idempotence : reconnaître la même demande | O3 |
| 3 | `enregistrer-avec-effet` | Enregistrer la clé et l'effet dans la même transaction | O3 |
| 3 | `demandes-simultanees` | Deux demandes identiques au même instant | O3 |
| 3 | `backoff-exponentiel` | Réessayer sans écraser le service : backoff exponentiel et hasard | O3 |
| 3 | `outbox` | Écrire en base et prévenir une file : le modèle outbox | O3 |
| 4 | `acid-base` | ACID et BASE : deux façons de faire une promesse | O4 |
| 4 | `theoreme-cap` | Le théorème CAP, sans le déformer | O4 |
| 4 | `coherence-eventuelle` | La cohérence éventuelle : en retard, mais bientôt d'accord | O4 |
| 4 | `relire-ses-ecritures` | Relire ce qu'on vient d'écrire | O4 |
| 4 | `crdt` | Les CRDT : des données qui se fusionnent toujours (notions) | O4 |
| 5 | `pourquoi-consensus` | Se mettre d'accord : pourquoi c'est si difficile | O5 |
| 5 | `majorite-quorum` | La majorité : pourquoi trois nœuds et pas deux | O5 |
| 5 | `raft-election` | Raft : élire un leader | O5 |
| 5 | `raft-journal` | Raft : répliquer le journal et valider une entrée | O5 |
| 5 | `raft-pannes` | Raft face aux pannes : ancien leader et réseau coupé en deux | O5 |
| 5 | `paxos-et-outils` | Paxos en bref, et les outils qui cachent le consensus (etcd) | O5 |
| 6 | `pourquoi-sharding` | Le sharding : couper quand une machine ne suffit plus | O6 |
| 6 | `choisir-cle-partition` | Choisir la clé de partition | O6 |
| 6 | `consistent-hashing` | Le consistent hashing : ajouter une machine sans tout déplacer | O6 |
| 6 | `hotspots` | Les hotspots : la partition que tout le monde demande | O6 |
| 6 | `requetes-multi-partitions` | Les requêtes qui touchent plusieurs partitions | O6 |
| 7 | `loi-de-little` | La loi de Little : L = λ × W | O7 |
| 7 | `attente-et-occupation` | Pourquoi l'attente explose avant 100 % d'occupation | O7 |
| 7 | `predire-puis-mesurer` | Prédire, mesurer, expliquer l'écart | O7 |
| 7 | `traces-entre-services` | Suivre une demande à travers une file avec OpenTelemetry | O7 |
| 7 | `methodes-red-use` | RED pour les services, USE pour les machines | O7 |
| 7 | `retard-de-file` | Le retard de la file : l'alerte à ne pas oublier | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| stream | A | `file-ou-journal` |
| exactly-once | A | `exactly-once` |
| idempotence | B | `operation-idempotente` |
| backoff exponentiel (exponential backoff) | B | `backoff-exponentiel` |
| cohérence éventuelle (eventual consistency) | B | `coherence-eventuelle` |
| consensus | B | `pourquoi-consensus` |
| quorum | B | `majorite-quorum` |
| sharding | A | `pourquoi-sharding` |
| consistent hashing | A | `consistent-hashing` |
| hotspot | A | `hotspots` |
| capacity planning | A | `predire-puis-mesurer` |

## Fil rouge et ancrage local

- **Situation** : À Cotonou, un service paie les producteurs de coton par mobile money, après analyse automatique de leurs bons de livraison. Un soir de coupures, 40 producteurs sont payés deux fois et 12 ne sont pas payés. Tu reconstruis le système pour que cela n'arrive plus.
- **Personnages** : Sègnon, responsable technique ; Ablawa, comptable de la coopérative ; les producteurs.
- **Données utilisées** : demandes de paiement fictives, en FCFA, produites par un script à graine fixe ; aucun opérateur réel n'est appelé.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 4.10-ex01 à ex03 | Pourquoi distribuer est difficile | O1 | 1 | non |
| 4.10-ex04 à ex07 | Files et streams | O2 | 2 | non |
| 4.10-ex08 à ex12 | Idempotence et reprises | O3 | 2 | non |
| 4.10-ex13 à ex15 | Cohérence | O4 | 2 | non |
| 4.10-ex16 à ex20 | Le consensus | O5 | 3 | non |
| 4.10-ex21 à ex23 | Partitionner | O6 | 2 | non |
| 4.10-ex24 à ex27 | Prévoir la capacité et observer | O7 | 3 | non |
| 4.10-ex28 | Exercice clé : API idempotente, Raft simplifié et capacity planning | O3, O5, O7 | 3 | oui → GRILLE.md (capacity_planning.md) |

L'exercice clé est le TP 4.10 du programme, en trois parties : A (API idempotente), B (Raft simplifié), C (capacité). Pour la partie C, 100 requêtes par seconde à 200 ms occupent 20 workers en moyenne : 20 est un minimum théorique, sans aucune marge. Les pannes des tests sont tirées au hasard avec une graine, pour qu'une solution codée en dur échoue.

## Épreuve de niveau expert

**Épreuve** : après une coupure de réseau de 30 secondes, deux nœuds se croient leader et un paiement est parti deux fois, alors que la file annonce « exactly-once ». Reconstituer ce qui s'est passé, puis corriger sans arrêter le service.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La suite exacte des événements, tirée des traces, et le moment où la garantie de la file s'arrête |
| Comparer | Deux corrections (clé d'idempotence côté paiement, numéro de mandat vérifié à l'écriture), testées avec les mêmes pannes : doublons, pertes et délai |
| Choisir | La correction retenue, ce qu'elle ne couvre pas, et la capacité nécessaire après la coupure |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Files, streams et clés d'idempotence | établie | autonome, en local avec Docker |
| Raft | établie | version simplifiée en Python, à but d'étude ; en production, on utilise etcd ou un outil équivalent |
| Paxos et CRDT | établie | notions et petits exemples |
| Kafka à plusieurs nœuds | établie, coûteuse sur 8 Go | un seul nœud en local, puis lecture documentée |

## Ressources matérielles

- **RAM maximale** : environ 3 Go ; Redis, RabbitMQ et Kafka se lancent un par un, jamais ensemble
- **Téléchargements** : images Docker, quelques centaines de Mo, une seule fois ; taille exacte à relever à l'étape 2
- **Temps de calcul le plus long** : quelques minutes pour l'essai de charge ; moins de 30 secondes pour chaque test automatique
- **Dépendances nouvelles** : redis, pika, un client Kafka pour Python, opentelemetry-sdk ; Raft s'écrit en Python pur
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Une erreur de doublon touche l'argent de personnes réelles : le module montre comment la détecter, la corriger et prévenir.
- Les clés d'idempotence, les logs et les traces ne contiennent ni numéro de téléphone ni nom.
- Les pannes et les charges sont provoquées seulement sur sa propre machine.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Raft, le site officiel](https://raft.github.io/) | anglais | référence et animation | accès libre | Voir une élection se dérouler pas à pas. |
| [MIT 6.824, Distributed Systems](https://pdos.csail.mit.edu/6.824/) | anglais | cours | accès libre | Le cours de référence, avec ses exercices. |
| [Jepsen, les modèles de cohérence](https://jepsen.io/consistency) | anglais | référence | accès libre | Une carte claire des niveaux de cohérence. |
| [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) | anglais | documentation | accès libre | Les groupes de consommateurs. |
| [Apache Kafka](https://kafka.apache.org/documentation/) | anglais | documentation | accès libre | Les partitions et les garanties, à la source. |
| [Amazon Builders' Library](https://aws.amazon.com/builders-library/) | anglais | articles | accès libre | Reprises, délais et idempotence vus par des praticiens. |
| [OpenTelemetry pour Python](https://opentelemetry.io/docs/languages/python/) | anglais | documentation | accès libre | Relier les traces de plusieurs services. |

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

- TODO(vérifier) : la portée exacte de l'« exactly-once » de Kafka, dans la version de la documentation lue au moment du cours.
- TODO(vérifier) : le client Python à retenir pour Kafka (état de maintenance, installation sous WSL).
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
