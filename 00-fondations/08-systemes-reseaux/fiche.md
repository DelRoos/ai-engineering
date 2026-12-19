---
id: "0.8"
titre: "Systèmes et réseaux"
parcours: "00-fondations"
promesse: "Trouver pourquoi un service ne répond plus, sans lire son code : réseau, certificat, processus, mémoire, disque, conteneur. Une méthode et les bons outils, couche par couche."
question_saut: "Tu sais déjà diagnostiquer une panne avec strace, ss, lsof et openssl ?"
qcm: true
prerequis: ["0.2", "0.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 0.8 — Systèmes et réseaux

## Extrait du programme

- **Contenu** : Réseau : TCP/IP, UDP, DNS, TLS, HTTP/1.1, HTTP/2 et HTTP/3, WebSockets, gRPC ; Linux : processus, threads, signaux, descripteurs de fichiers, permissions, systemd, journaux, `strace`, `lsof`, `ss` ; conteneurs : namespaces, cgroups, images en couches, réseau Docker, volumes ; stockage : systèmes de fichiers, I/O synchrones et asynchrones, notions d'`io_uring`, cache disque ; mémoire : heap et stack, MMU, swap, OOM killer, `free`, `vmstat`
- **Exercice clé** : TP 0.8 : déboguer un service en panne à tous les niveaux

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Suivre une requête du nom de domaine à la réponse, et expliquer le rôle de DNS, TCP, TLS et HTTP. | ex01 à ex04, ex05 à ex08, qcm |
| O2 | Inspecter les processus, les descripteurs de fichiers et les services d'un système Linux. | ex09 à ex12, ex13 à ex15, exercice clé (ex31), qcm |
| O3 | Diagnostiquer un manque de mémoire ou une lenteur de disque. | ex16 à ex18, ex19 à ex21, exercice clé (ex31), qcm |
| O4 | Expliquer ce qu'est un conteneur et en isoler un à la main avec les outils de Linux. | ex22 à ex24, qcm |
| O5 | Choisir et utiliser le bon outil de diagnostic selon le symptôme. | ex25 à ex29, exercice clé (ex31), qcm |
| O6 | Mener un diagnostic complet et le documenter dans un runbook. | ex30, exercice clé (ex31), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Du nom à la machine : le réseau | 4 |
| 2 | Parler au web, en sécurité | 4 |
| 3 | Les processus, de l'intérieur | 4 |
| 4 | Les services et leurs journaux | 3 |
| 5 | La mémoire | 3 |
| 6 | Le disque et les entrées-sorties | 3 |
| 7 | Ce qu'est vraiment un conteneur | 3 |
| 8 | La boîte à outils du diagnostic | 5 |
| 9 | L'astreinte | 2 |

## Notions, dans l'ordre

Le module 0.2 a montré le terminal, les droits et les processus ; le module 0.5, les requêtes HTTP. Ce module descend **sous** ces outils. Docker est enseigné pas à pas en 4.3 : ici, on comprend ce qu'est un conteneur, sans devoir installer Docker.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `couches-reseau` | Un message, plusieurs enveloppes : les couches du réseau | O1 |
| 1 | `adresse-ip` | Les adresses IP, publiques et privées | O1 |
| 1 | `ports-sockets` | Les ports et les sockets | O1 |
| 1 | `tcp` | TCP : une connexion fiable | O1 |
| 1 | `udp` | UDP : rapide, sans garantie | O1 |
| 1 | `dns` | DNS : du nom à l'adresse | O1 |
| 2 | `tls` | TLS : chiffrer et savoir à qui on parle | O1 |
| 2 | `certificats` | Les certificats et leur date d'expiration | O1 |
| 2 | `http1` | HTTP/1.1, vu ligne par ligne | O1 |
| 2 | `http2` | HTTP/2 : plusieurs requêtes sur une connexion | O1 |
| 2 | `http3` | HTTP/3 : quitter TCP pour QUIC | O1 |
| 2 | `websockets` | Garder la ligne ouverte : les WebSockets | O1 |
| 2 | `grpc` | gRPC : appeler une fonction à distance | O1 |
| 3 | `vie-processus` | La vie d'un processus : parent, enfant, zombie | O2 |
| 3 | `threads` | Processus ou threads ? | O2 |
| 3 | `signaux` | Demander l'arrêt ou l'imposer : les signaux | O2 |
| 3 | `descripteurs-fichiers` | Tout est fichier : les descripteurs | O2 |
| 3 | `fuite-descripteurs` | « Too many open files » : la fuite de descripteurs | O2 |
| 3 | `droits-processus` | Sous quel utilisateur tourne un programme | O2 |
| 4 | `service-linux` | Un programme qui tourne sans toi : le service | O2 |
| 4 | `systemd` | Démarrer, arrêter, surveiller avec systemd | O2 |
| 4 | `unite-service` | Écrire un fichier de service | O2 |
| 4 | `journalctl` | Lire les journaux avec journalctl | O2 |
| 4 | `redemarrage-boucle` | Un service qui redémarre en boucle | O2 |
| 5 | `pile-tas` | La pile et le tas | O3 |
| 5 | `memoire-virtuelle` | Chaque processus croit avoir toute la mémoire : la MMU | O3 |
| 5 | `lire-free` | Lire free et vmstat sans paniquer | O3 |
| 5 | `swap` | Le swap : de la mémoire sur le disque | O3 |
| 5 | `oom-killer` | Quand Linux tue un programme : l'OOM killer | O3 |
| 5 | `fuite-memoire` | Repérer une fuite de mémoire | O3 |
| 6 | `systeme-fichiers` | Comment un fichier est rangé sur le disque | O3 |
| 6 | `cache-disque` | Pourquoi la deuxième lecture est plus rapide : le cache | O3 |
| 6 | `io-synchrone` | Attendre le disque : les entrées-sorties synchrones | O3 |
| 6 | `io-asynchrone` | Faire autre chose en attendant : l'asynchrone | O3 |
| 6 | `io-uring` | io_uring : l'idée, en deux files | O3 |
| 6 | `contention-io` | Trop de programmes sur le même disque | O3 |
| 7 | `conteneur-processus` | Un conteneur est un processus isolé | O4 |
| 7 | `namespaces` | Les namespaces : limiter ce qu'il voit | O4 |
| 7 | `cgroups` | Les cgroups : limiter ce qu'il consomme | O4 |
| 7 | `conteneur-manuel` | Isoler un programme à la main avec unshare et chroot | O4 |
| 7 | `images-couches` | Les images, empilées en couches | O4 |
| 7 | `reseau-conteneur` | Le réseau d'un conteneur | O4 |
| 7 | `volumes` | Garder les données : les volumes | O4 |
| 8 | `methode-couches` | Une méthode : du symptôme à la couche | O5 |
| 8 | `outil-ss` | Qui écoute sur ce port ? ss | O5 |
| 8 | `outil-curl` | Voir toute la conversation : curl -v | O5 |
| 8 | `outil-openssl` | Interroger un certificat : openssl s_client | O5 |
| 8 | `outil-lsof` | Quels fichiers sont ouverts ? lsof | O5 |
| 8 | `outil-strace` | Ce que le programme demande à Linux : strace | O5 |
| 8 | `outil-charge` | Processeur, mémoire ou disque : trouver ce qui sature | O5 |
| 9 | `service-a-reparer` | Le service fourni et ses règles du jeu | O6 |
| 9 | `hypothese-preuve` | Une hypothèse, une commande, une preuve | O6 |
| 9 | `corriger-verifier` | Corriger, puis prouver que c'est réparé | O6 |
| 9 | `runbook` | Écrire un runbook utilisable à 3 heures du matin | O6 |
| 9 | `post-mortem` | Après la panne : le post-mortem sans coupable | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| adresse IP (IP address) | B | `adresse-ip` |
| port, socket | A | `ports-sockets` |
| TCP, UDP | A | `tcp` |
| DNS | A | `dns` |
| TLS | A | `tls` |
| certificat (certificate) | B | `certificats` |
| WebSocket | A | `websockets` |
| gRPC | A | `grpc` |
| processus (process) | B | `vie-processus` |
| thread | A | `threads` |
| signal (signal) | B | `signaux` |
| descripteur de fichier (file descriptor) | B | `descripteurs-fichiers` |
| systemd | A | `systemd` |
| pile, tas (stack, heap) | B | `pile-tas` |
| swap | A | `swap` |
| OOM killer | A | `oom-killer` |
| entrées-sorties (I/O) | B | `io-synchrone` |
| conteneur (container) | B | `conteneur-processus` |
| namespace | A | `namespaces` |
| cgroup | A | `cgroups` |
| volume (volume) | B | `volumes` |
| runbook | A | `runbook` |
| post-mortem | A | `post-mortem` |

## Fil rouge et ancrage local

- **Situation** : à Libreville, une compagnie de bus vend ses billets en ligne. Le vendredi soir, le site ne répond plus. Le développeur est injoignable et tu n'as pas le code. Tu dois trouver la panne, couche par couche, et laisser une fiche claire à la personne qui prendra la suite.
- **Personnages** : Prisca, responsable du guichet, qui décrit ce que voient les clients, et Arnaud, l'administrateur du serveur.
- **Données utilisées** : un petit service de billetterie fourni, avec 5 pannes préparées, des réservations fictives et des certificats de test créés en local. Aucun vrai site n'est interrogé pour les exercices notés.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.8-ex01 à ex04 | Du nom à la machine : le réseau | O1 | 1 | non |
| 0.8-ex05 à ex08 | Parler au web, en sécurité | O1 | 1–2 | non |
| 0.8-ex09 à ex12 | Les processus, de l'intérieur | O2 | 2 | non |
| 0.8-ex13 à ex15 | Les services et leurs journaux | O2 | 2 | non |
| 0.8-ex16 à ex18 | La mémoire | O3 | 2 | non |
| 0.8-ex19 à ex21 | Le disque et les entrées-sorties | O3 | 2–3 | non |
| 0.8-ex22 à ex24 | Ce qu'est vraiment un conteneur | O4 | 2–3 | non |
| 0.8-ex25 à ex29 | La boîte à outils du diagnostic | O5 | 2–3 | non |
| 0.8-ex30 | L'astreinte | O6 | 3 | non |
| 0.8-ex31 | Exercice clé : déboguer un service en panne à tous les niveaux (TP 0.8) | O2, O3, O5, O6 | 3 | oui → GRILLE.md (`RUNBOOK.md`) |

**Exercice clé (TP 0.8).** Un script fourni installe une panne à la fois. Les tests vérifient que le service répond de nouveau et que la cause a disparu. La grille évalue `RUNBOOK.md` : symptôme, outil, cause, correctif et preuve pour chaque panne. Le service est un programme FastAPI fourni et déjà configuré : l'apprenant n'a pas besoin de connaître FastAPI, enseigné en 4.2. Le conteneur fait à la main est un bonus ; le Dockerfile commenté s'écrit sans devoir lancer Docker.

## Ressources matérielles

- **RAM maximale** : moins de 1 Go, WSL non compris (objectif, à mesurer à l'étape 2 du circuit). Docker n'est pas nécessaire, ce qui garde le module faisable avec 4 Go de RAM.
- **Téléchargements** : strace, lsof, openssl et les dépendances du service, une seule fois. TODO(vérifier) : taille.
- **Temps de calcul le plus long** : négligeable. La fuite de mémoire et la charge du disque sont limitées pour ne pas bloquer le PC.
- **Dépendances nouvelles** : fastapi et uvicorn, installés dans l'environnement de l'exercice.
- **Système** : Linux ou WSL 2. macOS n'a ni strace, ni namespaces, ni systemd : une machine virtuelle Linux est nécessaire. TODO(vérifier) : solution gratuite et légère pour Mac.
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

Les outils de diagnostic montrent des données privées : arguments, fichiers ouverts, contenu des échanges. L'apprenant ne les utilise que sur sa propre machine et retire tout secret de son runbook. Les certificats de test ne servent jamais à un vrai site, et désactiver la vérification TLS n'est jamais un correctif accepté.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [HTTP, sur MDN](https://developer.mozilla.org/fr/docs/Web/HTTP) | français | documentation | gratuit en ligne | La référence sur HTTP, en français. |
| [High Performance Browser Networking](https://hpbn.co/) | anglais | livre en ligne | CC BY-NC-ND 4.0 | TCP, UDP, TLS, HTTP/2 et WebSockets expliqués en profondeur. |
| [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) | anglais | livre en PDF | gratuit en ligne | Processus, mémoire et disque, un court chapitre à la fois. |
| [Le blog de Julia Evans](https://jvns.ca/) | anglais | blog | gratuit | strace, DNS et réseau, racontés simplement. |
| [Linux Performance (Brendan Gregg)](https://www.brendangregg.com/linuxperf.html) | anglais | blog d'expert | gratuit | Quel outil pour quelle partie du système. |
| [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) | anglais | documentation | gratuit | La page officielle du manuel Linux sur l'isolation. |
| [systemd dans WSL](https://learn.microsoft.com/fr-fr/windows/wsl/systemd) | français | documentation | gratuit | Activer systemd sous Windows avec WSL. |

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

- TODO(vérifier) : taille des paquets à installer (strace, lsof, fastapi, uvicorn).
- TODO(vérifier) : versions de WSL et de Windows 10 nécessaires pour systemd, et comportement des cgroups sous WSL 2.
- TODO(vérifier) : solution gratuite et légère pour les apprenants sur Mac.
- TODO(vérifier) : chaque panne doit pouvoir être installée et retirée sans risque pour le PC de l'apprenant.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
