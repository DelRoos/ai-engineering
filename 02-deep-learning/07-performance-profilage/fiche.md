---
id: "2.7"
titre: "Performance engineering et profilage"
parcours: "02-deep-learning"
promesse: "Trouver ce qui ralentit un entraînement, le corriger, et prouver chaque gain au lieu de deviner."
question_saut: "Tu sais déjà lire un flame graph, dire si un entraînement attend ses données ou son calcul, et prouver un gain de vitesse ?"
qcm: true
prerequis: ["0.8", "1.9", "2.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-19
---

# Fiche du module 2.7 — Performance engineering et profilage

## Extrait du programme

- **Contenu** : Profilage CPU (`cProfile`, `py-spy`, `perf`, flame graphs) et GPU (`torch.profiler`, Nsight, TensorBoard) ; goulots CPU, GPU, I/O et mémoire ; DataLoader (`num_workers`, `pin_memory`, `persistent_workers`, prefetching) ; mémoire (gradient checkpointing, mixed precision) ; opérateurs (fusion, produit matriciel, quantification des activations) ; mesure sous charge concurrente (throughput, latence)
- **Exercice clé** : TP 2.7 : rendre un pipeline d'entraînement 3 fois plus rapide

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Établir une mesure de départ et calculer le gain maximal possible. | ex01 à ex03, exercice clé (ex27), qcm |
| O2 | Profiler un programme Python et lire un flame graph. | ex04 à ex07, qcm |
| O3 | Trouver les opérateurs les plus coûteux d'un entraînement PyTorch. | ex08 à ex11, qcm |
| O4 | Régler le chargement des données pour que le modèle n'attende plus. | ex12 à ex15, exercice clé (ex27), qcm |
| O5 | Choisir une technique de mémoire en connaissant son coût en temps. | ex16 à ex18, qcm |
| O6 | Accélérer un calcul et expliquer pourquoi il va plus vite. | ex19 à ex22, exercice clé (ex27), qcm |
| O7 | Mesurer un modèle sous charge et documenter le gain et le coût de chaque optimisation. | ex23 à ex26, exercice clé (ex27), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Mesurer avant d'optimiser | 3 |
| 2 | Profiler le processeur | 4 |
| 3 | Profiler PyTorch | 4 |
| 4 | Nourrir le modèle | 4 |
| 5 | Alléger la mémoire | 3 |
| 6 | Accélérer les opérateurs | 4 |
| 7 | Sous charge, puis rapporter | 5 |

## Notions, dans l'ordre

Le module 2.5 a rendu le modèle plus petit. Ici, on rend le programme plus rapide. Le module 1.9 a donné la méthode de mesure, le module 0.8 les outils de Linux. Une règle guide tout le module : profiler, formuler une hypothèse, changer une seule chose, mesurer encore.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `mesure-de-depart` | Pas d'optimisation sans mesure de départ | O1 |
| 1 | `decouper-le-temps` | Découper une étape : données, forward, backward, mise à jour | O1 |
| 1 | `loi-amdahl` | La loi d'Amdahl : le gain que tu ne dépasseras jamais | O1 |
| 1 | `quatre-goulots` | Calcul, mémoire, disque ou attente : les quatre goulots | O1 |
| 1 | `resultat-identique` | Plus vite, mais toujours juste : protéger le résultat | O1 |
| 2 | `cprofile` | cProfile : compter les appels | O2 |
| 2 | `temps-propre-cumule` | Temps propre et temps cumulé : où est le vrai coupable ? | O2 |
| 2 | `py-spy` | py-spy : observer un programme sans le modifier | O2 |
| 2 | `flame-graph` | Lire un flame graph | O2 |
| 2 | `perf-linux` | perf : voir aussi le code compilé | O2 |
| 2 | `cout-du-profileur` | Le profileur ralentit aussi : instrumenter ou échantillonner | O2 |
| 3 | `torch-profiler` | torch.profiler : le temps de chaque opérateur | O3 |
| 3 | `trace-chronologique` | Lire une trace dans le temps | O3 |
| 3 | `executer-en-differe` | Sur GPU, le calcul est différé : synchroniser avant de mesurer | O3 |
| 3 | `outils-gpu` | Nsight et TensorBoard : ce qu'ils montrent en plus | O3 |
| 3 | `memoire-profil` | Suivre la mémoire : le pic et son origine | O3 |
| 3 | `threads-pytorch` | Combien de threads pour PyTorch ? | O3 |
| 4 | `modele-qui-attend` | Le modèle attend-il ses données ? | O4 |
| 4 | `num-workers` | num_workers : préparer les données en parallèle | O4 |
| 4 | `workers-et-memoire` | Les workers coûtent de la mémoire : le bon nombre sur 8 Go | O4 |
| 4 | `prefetching` | Préparer d'avance : prefetch_factor et persistent_workers | O4 |
| 4 | `pin-memory` | pin_memory : utile seulement avec un GPU | O4 |
| 4 | `pretraiter-une-fois` | Décoder une fois, relire mille fois | O4 |
| 4 | `format-des-donnees` | Mille petits fichiers ou un seul grand | O4 |
| 5 | `budget-memoire-entrainement` | Où part la mémoire : poids, gradients, optimiseur, activations | O5 |
| 5 | `mixed-precision` | Mixed precision : calculer avec moins de bits | O5 |
| 5 | `bf16-sur-processeur` | FP16 et BF16 : ce que ton processeur accélère, ou pas | O5 |
| 5 | `gradient-checkpointing` | Gradient checkpointing : recalculer au lieu de garder | O5 |
| 5 | `accumuler-gradients` | Accumuler les gradients : un grand batch en petits morceaux | O5 |
| 6 | `vectoriser` | Remplacer une boucle Python par un tenseur | O6 |
| 6 | `produit-matriciel` | Pourquoi un produit matriciel bien écrit va si vite | O6 |
| 6 | `disposition-memoire` | L'ordre des données en mémoire | O6 |
| 6 | `copies-inutiles` | Les copies et les conversions cachées | O6 |
| 6 | `fusion-operateurs` | Fusionner des opérateurs : torch.compile | O6 |
| 6 | `quantifier-activations` | Quantifier aussi les activations | O6 |
| 7 | `debit-et-latence` | Throughput et latence : deux objectifs différents | O7 |
| 7 | `charge-concurrente` | Plusieurs demandes en même temps | O7 |
| 7 | `taille-batch-service` | Grouper les demandes : ce qu'on gagne, ce qu'on attend | O7 |
| 7 | `une-optimisation-a-la-fois` | Une optimisation à la fois, dans quel ordre ? | O7 |
| 7 | `gains-non-additifs` | Les gains ne s'additionnent pas | O7 |
| 7 | `journal-optimisation` | Le journal d'optimisation : gain, coût, explication | O7 |
| 7 | `savoir-s-arreter` | Savoir s'arrêter | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| profiler | A | `cprofile` |
| flame graph | A | `flame-graph` |
| goulot d'étranglement (bottleneck) | B | `quatre-goulots` |
| worker | A | `num-workers` |
| prefetching | A | `prefetching` |
| mixed precision | A | `mixed-precision` |
| gradient checkpointing | A | `gradient-checkpointing` |
| throughput | A | `debit-et-latence` |
| latence (latency) | B | `debit-et-latence` |
| speedup | A | `loi-amdahl` |

## Fil rouge et ancrage local

- **Situation** : Au port d'Agadir, une entreprise trie les sardines d'après leurs photos. Chaque époque d'entraînement prend 10 minutes, et l'équipe n'essaie plus qu'une idée par jour. Le responsable veut acheter une machine plus chère. Tu demandes d'abord une chose : où passe le temps ?
- **Personnages** : Salma, ingénieure ; Brahim, responsable du tri.
- **Données utilisées** : petites images produites par un script à graine fixe, pour éviter un gros téléchargement ; pipeline volontairement lent fourni dans le starter.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 2.7-ex01 à ex03 | Mesurer avant d'optimiser | O1 | 1 | non |
| 2.7-ex04 à ex07 | Profiler le processeur | O2 | 2 | non |
| 2.7-ex08 à ex11 | Profiler PyTorch | O3 | 2 | non |
| 2.7-ex12 à ex15 | Nourrir le modèle | O4 | 2 | non |
| 2.7-ex16 à ex18 | Alléger la mémoire | O5 | 3 | non |
| 2.7-ex19 à ex22 | Accélérer les opérateurs | O6 | 3 | non |
| 2.7-ex23 à ex26 | Sous charge, puis rapporter | O7 | 3 | non |
| 2.7-ex27 | Exercice clé : rendre un pipeline d'entraînement 3 fois plus rapide | O1, O4, O6, O7 | 3 | oui → GRILLE.md (OPTIMIZATION_LOG.md) |

L'exercice clé est le TP 2.7 du programme. Le pipeline lent contient plusieurs défauts de nature différente : données décodées à chaque époque, boucle Python, copies inutiles. Au moins un réglage connu n'y apporte rien, pour obliger à mesurer. Le gain de 3 fois doit rester possible avec 2 cœurs, sans GPU, et sans baisser la précision du modèle. Les tests automatiques portent sur une version réduite, qui tourne en moins de 30 secondes : ils vérifient le résultat du calcul, puis le rapport entre les deux temps mesurés sur la même machine.

## Épreuve de niveau expert

**Épreuve** : un collègue a activé huit workers, la mixed precision et le gradient checkpointing. Sur ton PC, l'entraînement est devenu plus lent et le programme est parfois tué. Trouver l'effet de chaque réglage, garder ce qui sert et l'expliquer.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La cause de la lenteur et celle de l'arrêt, prouvées par un profil et une mesure de mémoire |
| Comparer | Chaque réglage mesuré seul puis combiné : temps, pic de mémoire et précision, avec intervalles de confiance |
| Choisir | La configuration retenue pour ce PC, et ce qui changerait sur une machine avec GPU |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| cProfile, py-spy et flame graphs | établie | autonome, en local |
| perf | établie, selon le système | démonstration sous Linux ; les compteurs matériels peuvent manquer sous WSL |
| torch.profiler | établie | autonome sur processeur ; GPU gratuit en option |
| Nsight et pin_memory | établie, demande un GPU NVIDIA | traces fournies à lire, essai en option sur GPU gratuit |
| Mixed precision | établie sur GPU | essai sur processeur : le gain dépend du modèle de processeur |
| torch.compile | établie, gain variable | essai local, temps de compilation compris |

## Ressources matérielles

- **RAM maximale** : 3 à 4 Go, selon le nombre de workers
- **Téléchargements** : py-spy, quelques Mo ; les images sont produites sur place
- **Temps de calcul le plus long** : 10 minutes par époque pour le pipeline lent ; l'apprenant profile une partie de l'époque, pas l'époque entière
- **Dépendances nouvelles** : py-spy ; PyTorch est déjà installé au module 2.2
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un profileur lit la mémoire d'un programme : on observe seulement ses propres programmes, et une trace se relit avant d'être publiée.
- Une optimisation peut changer les résultats : la précision est comparée avant et après, par catégorie et pas seulement en moyenne.
- Un calcul plus court consomme moins d'énergie : le journal l'indique quand la mesure est possible.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Les profileurs de Python](https://docs.python.org/3/library/profile.html) | anglais | documentation | accès libre | cProfile et la lecture de ses résultats. |
| [py-spy](https://github.com/benfred/py-spy) | anglais | dépôt | MIT | Profiler un programme en marche et produire un flame graph. |
| [Flame Graphs (Brendan Gregg)](https://www.brendangregg.com/flamegraphs.html) | anglais | article | accès libre | Les comprendre avec la personne qui les a inventés. |
| [PyTorch, la recette du profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) | anglais | tutoriel | accès libre | Un premier profil pas à pas. |
| [PyTorch, guide de réglage](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide.html) | anglais | guide | accès libre | La liste des optimisations à tester, et non à croire. |
| [PyTorch, charger les données](https://docs.pytorch.org/docs/stable/data.html) | anglais | documentation | accès libre | Les workers, la mémoire et leurs pièges. |
| [Making Deep Learning Go Brrrr](https://horace.io/brrr_intro.html) | anglais | article | accès libre | Calcul, mémoire ou surcoût : raisonner avant d'agir. |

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

- TODO(vérifier) : le gain de 3 fois, à obtenir sur la machine minimale avec 2 puis 4 cœurs avant d'écrire l'énoncé.
- TODO(vérifier) : les droits demandés par py-spy et les limites de perf sous WSL 2, dans les versions retenues.
- TODO(vérifier) : l'état de torch.compile sous Windows et sous WSL, dans la version de PyTorch retenue.
- TODO(vérifier) : l'outil conseillé pour afficher une trace PyTorch à la date du cours.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
