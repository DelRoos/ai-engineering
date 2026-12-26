---
id: "2.6"
titre: "Entraînement distribué (théorie et expérience réduite)"
parcours: "02-deep-learning"
promesse: "Calculer si un modèle tient en mémoire et combien de temps il demande, puis partager son entraînement entre deux processus et mesurer le vrai gain."
question_saut: "Tu sais déjà calculer la mémoire d'entraînement d'un modèle 7B, expliquer un all-reduce et dire ce que ZeRO 3 découpe de plus que ZeRO 1 ?"
qcm: true
prerequis: ["0.8", "1.9", "2.4", "2.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 2.6 — Entraînement distribué (théorie et expérience réduite)

## Extrait du programme

- **Contenu** : Data parallelism (DDP, all-reduce des gradients, communication et calcul) ; model parallelism (tensor parallel de Megatron, pipeline parallel avec GPipe et 1F1B) ; sharding (ZeRO 1, 2 et 3, FSDP, DeepSpeed) ; gradient checkpointing ; budget mémoire (poids, gradients, états de l'optimiseur, activations) ; budget temps (FLOPs par token, taux d'utilisation, surcoût de communication) ; mixed precision (FP16, BF16, FP8)
- **Exercice clé** : TP 2.6 : entraîner sur 2 processus avec DDP, puis simuler FSDP

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Calculer à la main le budget mémoire d'un entraînement : poids, gradients, optimiseur, activations. | ex01 à ex04, exercice clé (ex27), qcm |
| O2 | Estimer la durée d'un entraînement et le surcoût de communication. | ex05 à ex07, exercice clé (ex27), qcm |
| O3 | Écrire un all-reduce entre plusieurs processus et corriger un programme bloqué. | ex08 à ex11, qcm |
| O4 | Entraîner un modèle avec DDP sur 2 processus et expliquer le speedup mesuré. | ex12 à ex15, exercice clé (ex27), qcm |
| O5 | Comparer tensor parallel et pipeline parallel sur un petit réseau coupé à la main. | ex16 à ex18, qcm |
| O6 | Expliquer ce que ZeRO 1, 2, 3 et FSDP découpent, et coder un sharding manuel. | ex19 à ex22, exercice clé (ex27), qcm |
| O7 | Choisir une précision, un checkpointing et une stratégie de distribution selon un budget. | ex23 à ex26, exercice clé (ex27), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Compter la mémoire | 4 |
| 2 | Compter le temps | 3 |
| 3 | Faire travailler plusieurs processus | 4 |
| 4 | Partager les données avec DDP | 4 |
| 5 | Couper le modèle | 3 |
| 6 | Découper l'état : ZeRO et FSDP | 4 |
| 7 | Économiser, puis choisir | 5 |

## Notions, dans l'ordre

Le module 2.5 a rendu un modèle plus petit, et le module 0.8 a montré les processus et le réseau. Ici, on calcule ce qu'un entraînement demande, puis on le partage entre plusieurs processus. Le module 2.2 a montré la demi-précision. Le module 2.7 reprendra le budget mémoire, le checkpointing et la mixed precision sur une seule machine, avec un profileur : ici, on calcule leur effet avant de lancer. Les modules 4.10 et 4.11 traiteront ensuite les pannes entre machines et la capacité d'un service.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pourquoi-distribuer` | Trop lent ou trop gros : deux raisons de distribuer | O1 |
| 1 | `budget-poids` | Les poids : nombre de paramètres et octets par paramètre | O1 |
| 1 | `budget-gradients-optimiseur` | Les gradients et les états de l'optimiseur | O1 |
| 1 | `budget-activations` | Les activations : elles grandissent avec le batch et la longueur | O1 |
| 1 | `budget-7b` | Un modèle 7B calculé à la main, de FP32 à 4 bits | O1 |
| 1 | `verifier-budget` | Vérifier son calcul sur un petit modèle | O1 |
| 2 | `flops-par-token` | Compter les FLOPs par token, à l'aller et au retour | O2 |
| 2 | `taux-utilisation` | Puissance annoncée et puissance obtenue : le taux d'utilisation | O2 |
| 2 | `duree-entrainement` | Estimer la durée d'un entraînement | O2 |
| 2 | `cout-communication` | Le prix d'un échange : délai fixe et débit | O2 |
| 2 | `calcul-ou-communication` | Calculer ou communiquer : quel temps domine ? | O2 |
| 2 | `speedup-theorique` | Speedup et efficacité : le gain théorique | O2 |
| 3 | `rang-et-groupe` | Lancer plusieurs processus : rank et world size | O3 |
| 3 | `operations-collectives` | Diffuser, rassembler, réduire : les opérations collectives | O3 |
| 3 | `all-reduce` | All-reduce : tout le monde repart avec la même somme | O3 |
| 3 | `anneau-all-reduce` | L'all-reduce en anneau, étape par étape | O3 |
| 3 | `backends-communication` | Gloo sur processeur, NCCL sur GPU | O3 |
| 3 | `processus-bloques` | Quand les processus s'attendent sans fin | O3 |
| 4 | `data-parallelism` | Même modèle, données différentes | O4 |
| 4 | `moyenne-des-gradients` | Pourquoi la moyenne des gradients équivaut à un grand batch | O4 |
| 4 | `repartir-les-donnees` | Donner à chaque processus sa part des données | O4 |
| 4 | `ddp-pytorch` | DDP dans PyTorch : ce qu'il fait à ta place | O4 |
| 4 | `batch-global` | Batch global, batch local et taux d'apprentissage | O4 |
| 4 | `un-seul-rang-ecrit` | Sauvegarder, évaluer et afficher sans doublon | O4 |
| 4 | `speedup-mesure` | Mesurer le vrai speedup, à nombre de threads égal | O4 |
| 5 | `model-parallelism` | Un modèle trop gros pour une seule carte | O5 |
| 5 | `tensor-parallel-lineaire` | Tensor parallel : couper une couche par lignes ou par colonnes | O5 |
| 5 | `tensor-parallel-attention` | Megatron : répartir les têtes d'attention et la couche feed-forward | O5 |
| 5 | `pipeline-parallel` | Pipeline parallel : chaque processus garde quelques couches | O5 |
| 5 | `gpipe` | GPipe : des micro-batchs pour réduire l'attente | O5 |
| 5 | `un-forward-un-backward` | 1F1B : alterner aller et retour pour garder moins d'activations | O5 |
| 5 | `combiner-parallelismes` | Combiner données, tenseurs et pipeline | O5 |
| 6 | `copies-inutiles-ddp` | Ce que DDP garde en double | O6 |
| 6 | `zero-1` | ZeRO 1 : partager les états de l'optimiseur | O6 |
| 6 | `zero-2` | ZeRO 2 : partager aussi les gradients | O6 |
| 6 | `zero-3` | ZeRO 3 : partager aussi les poids | O6 |
| 6 | `fsdp` | FSDP : le sharding complet dans PyTorch | O6 |
| 6 | `deepspeed` | DeepSpeed : lire une configuration et la comparer à FSDP | O6 |
| 6 | `sharding-manuel` | Simuler FSDP à la main sur 2 processus | O6 |
| 7 | `checkpointing-budget` | Gradient checkpointing : moins d'activations, plus de calcul | O7 |
| 7 | `fp16-et-echelle` | FP16 : des gradients trop petits, et comment les sauver | O7 |
| 7 | `bf16-plage` | BF16 : la plage de FP32, avec moins de précision | O7 |
| 7 | `fp8` | FP8 : deux formats, et des échelles à régler | O7 |
| 7 | `precision-et-budget` | Ce que la mixed precision change dans le budget | O7 |
| 7 | `choisir-strategie` | Choisir une stratégie : l'ordre des questions à se poser | O7 |
| 7 | `rapport-distribue` | Écrire THEORY.md : calculs, mesures et écarts | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| data parallelism | A | `data-parallelism` |
| model parallelism | A | `model-parallelism` |
| all-reduce | A | `all-reduce` |
| rank, world size | A | `rang-et-groupe` |
| processus (process) | B | `rang-et-groupe` |
| speedup | A | `speedup-theorique` |
| batch | A | `batch-global` |
| tensor parallel | A | `tensor-parallel-lineaire` |
| pipeline parallel | A | `pipeline-parallel` |
| micro-batch | A | `gpipe` |
| sharding | A | `zero-1` |
| gradient checkpointing | A | `checkpointing-budget` |
| mixed precision | A | `precision-et-budget` |
| FLOPs | A | `flops-par-token` |

## Fil rouge et ancrage local

- **Situation** : À Brazzaville, un service de navigation fluviale entraîne un petit Transformer sur ses bulletins de niveau du fleuve. L'entraînement prend toute la nuit. Le service a deux ordinateurs identiques, et un fournisseur lui propose aussi de louer huit GPU pour un modèle 7B. Avant de décider, l'équipe te pose deux questions : est-ce que ça tient en mémoire, et combien de temps va-t-on vraiment gagner ?
- **Personnages** : Prisca, responsable des bulletins ; Dieudonné, technicien informatique.
- **Données utilisées** : bulletins fictifs produits par un script à graine fixe, quelques Mo, sans téléchargement.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 2.6-ex01 à ex04 | Compter la mémoire | O1 | 1 | non |
| 2.6-ex05 à ex07 | Compter le temps | O2 | 2 | non |
| 2.6-ex08 à ex11 | Faire travailler plusieurs processus | O3 | 2 | non |
| 2.6-ex12 à ex15 | Partager les données avec DDP | O4 | 2 | non |
| 2.6-ex16 à ex18 | Couper le modèle | O5 | 3 | non |
| 2.6-ex19 à ex22 | Découper l'état : ZeRO et FSDP | O6 | 3 | non |
| 2.6-ex23 à ex26 | Économiser, puis choisir | O7 | 3 | non |
| 2.6-ex27 | Exercice clé : entraîner sur 2 processus avec DDP, puis simuler FSDP | O1, O2, O4, O6, O7 | 3 | oui → GRILLE.md (THEORY.md et explication orale) |

L'exercice clé est le TP 2.6 du programme. Les 2 processus tournent sur le même PC : ils se partagent les cœurs et la mémoire. Le speedup peut donc être faible, voire inférieur à 1. C'est un résultat valable, si l'écart avec la théorie est expliqué. La comparaison fixe le nombre de threads de chaque processus et suit la méthode du module 1.9. Le budget du modèle 7B se calcule à la main : ce modèle n'est jamais chargé. Le sharding manuel doit donner les mêmes poids que l'entraînement à un seul processus, à une petite tolérance près. L'apprenant calcule sans outil le budget mémoire d'un modèle donné, puis l'explique à voix haute. L'agent correcteur évalue cette explication avec GRILLE.md. Sans micro, l'apprenant parle à voix haute, puis donne à l'agent la transcription de son explication. Livrable : `distributed-training/`, avec les scripts DDP, le notebook de calcul et `THEORY.md`. Deux GPU gratuits en ligne restent une option, si l'offre du moment le permet.

## Épreuve de niveau expert

Facultative à l'étape 2.

**Épreuve** : un collègue a entraîné un modèle avec DDP sur 2 processus. Le programme va moins vite qu'avec un seul, et la perte finale est moins bonne. Son script et ses journaux sont fournis. Trouver les causes, corriger, puis dire s'il faut vraiment distribuer ce modèle.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La cause de la lenteur et celle de la perte (threads, répartition des données, batch global), chacune isolée par une mesure |
| Comparer | Un processus, DDP et sharding manuel, avec le même nombre d'exemples vus et le même nombre de cœurs : temps, mémoire et perte |
| Choisir | Une recommandation pour ce PC, puis pour huit GPU et un modèle 7B, avec le budget calculé et ses limites |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| DDP et all-reduce | établie | autonome, 2 processus sur processeur |
| Gradient checkpointing | établie | autonome, sur un petit modèle |
| Tensor parallel et pipeline parallel (Megatron, GPipe, 1F1B) | établie, coûteuse | petit réseau coupé à la main, puis lecture des résultats publiés |
| ZeRO, FSDP et DeepSpeed | établie, coûteuse | sharding manuel sur 2 processus ; configurations à lire |
| FP16 et BF16 | établie sur GPU | effets numériques visibles sur processeur ; gain de vitesse non garanti |
| FP8 | récente, demande un matériel adapté | arrondi simulé et lecture critique |

## Ressources matérielles

- **RAM maximale** : 3 Go visés pour 2 processus, à mesurer à l'étape 2 du circuit ; moins de 1 Go pour les tests
- **Téléchargements** : aucun ; les bulletins sont produits par un script
- **Temps de calcul le plus long** : l'entraînement comparé à 1 et 2 processus, réglé pour rester court ; durée à mesurer sur 2 puis 4 cœurs
- **Dépendances nouvelles** : aucune ; `torch.distributed` est fourni avec PyTorch (module 2.2). DeepSpeed est étudié sans installation
- **API payante** : aucune
- **Système** : sous Windows, les scripts se lancent dans WSL ; la documentation de PyTorch 2.16 décrit la prise en charge directe de Windows comme un prototype (page lue le 26 décembre 2026)

## Point de contrôle sécurité et éthique

- Les processus communiquent seulement sur le PC, par l'adresse locale. Ces échanges ne sont pas chiffrés : le port n'est jamais ouvert sur Internet.
- Un checkpoint venu d'un inconnu peut exécuter du code au chargement : on recharge seulement ses propres fichiers, avec l'option qui n'accepte que des poids.
- Plus de machines ne veut pas dire moins d'énergie : le rapport compare le temps total de calcul, pas seulement la durée.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Parallélisme de données avec PyTorch (IDRIS, CNRS)](http://www.idris.fr/docs/jean-zay/intelligence_artificielle/distribution_parallelisme/data-parallelism-pytorch/) | français | documentation | accès libre | DDP expliqué en français, sur un vrai supercalculateur. |
| [PyTorch, débuter avec DDP](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html) | anglais | tutoriel | accès libre | Le premier script, pas à pas. |
| [PyTorch, débuter avec FSDP](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html) | anglais | tutoriel | accès libre | À lire après le sharding manuel. |
| [Transformer Math 101 (EleutherAI)](https://blog.eleuther.ai/transformer-math/) | anglais | article | CC BY 4.0 | Les calculs de mémoire et de temps, avec leurs formules. |
| [ZeRO](https://arxiv.org/abs/1910.02054) | anglais | article | accès libre | Les trois niveaux de sharding, par leurs auteurs. |
| [Megatron-LM sur des grappes de GPU](https://arxiv.org/abs/2104.04473) | anglais | article | accès libre | Combiner tenseurs, pipeline et données. |
| [The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) | anglais | livre en ligne | accès libre | Tout le sujet, avec des mesures à grande échelle. |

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

- TODO(vérifier) : le speedup réel de DDP sur 2 processus, avec 2 puis 4 cœurs, et une taille de modèle qui rend la leçon visible.
- TODO(vérifier) : la mémoire et la durée du TP sur la machine minimale, et le lancement des tests à 2 processus en moins de 30 secondes.
- TODO(vérifier) : le fonctionnement de Gloo sous WSL 2, à tester dans la version de PyTorch retenue. La [documentation de PyTorch 2.16](https://docs.pytorch.org/docs/2.16/distributed.html), lue le 26 décembre 2026, dit Linux et macOS stables, et donne `all_reduce`, `all_gather` et `reduce_scatter` avec Gloo sur processeur.
- TODO(vérifier) : l'offre de 2 GPU gratuits en ligne à la date du cours (service, quota, compte demandé).
- TODO(vérifier) : l'interface de FSDP et de DeepSpeed dans les versions retenues ; le tutoriel PyTorch porte sur FSDP2.
- TODO(vérifier) : le matériel qui accélère FP8, à citer depuis une source datée.
- TODO(vérifier) : la taille du module (7 chapitres, 46 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
