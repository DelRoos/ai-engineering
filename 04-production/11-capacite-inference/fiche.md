---
id: "4.11"
titre: "Inférence à grande échelle : mathématiques de capacité"
parcours: "04-production"
promesse: "Calculer à la main combien de mémoire, de GPU et d'argent demande un service LLM, avant de louer quoi que ce soit."
question_saut: "Tu sais déjà calculer la mémoire d'un modèle 70B en 4 bits avec 8 000 tokens de contexte, et le nombre de GPU pour une charge donnée ?"
qcm: true
prerequis: ["3.8", "3.11", "4.10"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 4.11 — Inférence à grande échelle : mathématiques de capacité

## Extrait du programme

- **Contenu** : Cache KV (formule, taille par token, effet du contexte, du modèle et de la précision) ; prefill et decode, batching continu, chunked prefill ; throughput ; latence (TTFT, TPOT, P50/P95/P99) ; dimensionnement (combien de GPU pour N requêtes par seconde avec TTFT < 2 s et TPOT < 100 ms) ; coût par million de tokens, par requête et par utilisateur, élasticité ; optimisations (prefix caching, décodage spéculatif, routage MoE, ordonnancement des batchs)
- **Exercice clé** : TP 4.11 : dimensionner un service LLM pour 100 000 utilisateurs

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Calculer à la main la mémoire des poids et du cache KV. | ex01 à ex04, exercice clé (ex23), qcm |
| O2 | Estimer le débit maximal d'une carte pour le prefill et pour le decode. | ex05 à ex08, qcm |
| O3 | Relier TTFT, TPOT et percentiles à un objectif de service. | ex09 à ex11, qcm |
| O4 | Dimensionner un service pour N requêtes par seconde sous un objectif de latence. | ex12 à ex15, exercice clé (ex23), qcm |
| O5 | Chiffrer un service par million de tokens, par requête et par utilisateur. | ex16 à ex18, exercice clé (ex23), qcm |
| O6 | Prévoir le gain d'une optimisation et rédiger un rapport de capacité. | ex19 à ex22, exercice clé (ex23), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | La mémoire d'un modèle | 4 |
| 2 | Le débit | 4 |
| 3 | La latence | 3 |
| 4 | Combien de GPU | 4 |
| 5 | Le coût | 3 |
| 6 | Optimiser et convaincre | 5 |

## Notions, dans l'ordre

Le module 3.8 a montré le cache KV, le prefill, le decode et le batching continu sur un PC. Le module 4.10 a donné la loi de Little. Ici, on relie les deux par le calcul : mémoire, débit, latence, nombre de GPU, puis coût. Chaque formule est vérifiée sur un petit modèle local.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `decrire-charge` | Décrire la charge : requêtes, tokens lus, tokens écrits | O1 |
| 1 | `memoire-des-poids` | La mémoire des poids : paramètres et octets par paramètre | O1 |
| 1 | `formule-cache-kv` | Le cache KV : construire la formule | O1 |
| 1 | `cache-par-token` | Combien d'octets par token : l'effet de l'architecture (MHA, GQA) | O1 |
| 1 | `memoire-totale` | Mémoire totale : poids, cache, marge et Go contre Gio | O1 |
| 1 | `calcul-70b-4bits` | Un 70B en 4 bits avec 8 000 tokens, calculé de tête | O1 |
| 2 | `prefill-limite-calcul` | Le prefill : limité surtout par le calcul | O2 |
| 2 | `decode-limite-memoire` | Le decode : limité surtout par la bande passante mémoire | O2 |
| 2 | `plafond-theorique` | Le plafond théorique, et la part qu'on atteint vraiment | O2 |
| 2 | `batching-et-debit` | Le batching continu : plus de débit, jusqu'où ? | O2 |
| 2 | `chunked-prefill` | Le chunked prefill : ne plus bloquer ceux qui génèrent | O2 |
| 2 | `requetes-en-memoire` | Combien de requêtes tiennent ensemble en mémoire | O2 |
| 3 | `ttft-tpot` | TTFT et TPOT : attendre le premier mot, puis les suivants | O3 |
| 3 | `latence-totale` | Reconstituer la latence totale d'une réponse | O3 |
| 3 | `percentiles-llm` | P50, P95, P99 : pourquoi la moyenne trompe | O3 |
| 3 | `debit-contre-latence` | Débit contre latence : on ne gagne pas sur les deux | O3 |
| 3 | `goodput` | Le goodput : ne compter que les requêtes servies à temps | O3 |
| 4 | `utilisateurs-vers-requetes` | De 100 000 utilisateurs à des requêtes par seconde | O4 |
| 4 | `heure-de-pointe` | L'heure de pointe, pas la moyenne | O4 |
| 4 | `nombre-de-gpu` | Deux limites, mémoire et débit : garder la plus exigeante | O4 |
| 4 | `un-ou-plusieurs-gpu` | Répliquer ou couper le modèle : réplicas et tensor parallel | O4 |
| 4 | `marge-panne-croissance` | La marge : panne, pic et croissance | O4 |
| 4 | `verifier-en-petit` | Vérifier la méthode sur un petit modèle local | O4 |
| 5 | `cout-million-tokens` | Du prix d'une heure de GPU au coût par million de tokens | O5 |
| 5 | `taux-occupation` | Le taux d'occupation : le GPU vide coûte autant | O5 |
| 5 | `cout-par-utilisateur` | Le coût par utilisateur et par mois | O5 |
| 5 | `elasticite` | L'élasticité : suivre la charge, malgré le temps de démarrage | O5 |
| 5 | `louer-ou-api` | Louer un GPU, payer une API ou rester en local : trouver le seuil | O5 |
| 6 | `gain-prefix-caching` | Prefix caching : calculer le gain selon la part commune | O6 |
| 6 | `gain-decodage-speculatif` | Décodage spéculatif : quand il gagne, quand il perd | O6 |
| 6 | `routage-moe` | MoE : tous les poids en mémoire, une partie en calcul | O6 |
| 6 | `ordonnancer-batchs` | Ordonnancer les batchs : longs, courts et prioritaires | O6 |
| 6 | `analyse-hypotheses` | Quelle hypothèse change le plus le résultat | O6 |
| 6 | `rapport-capacite` | Le rapport de capacité : calcul, mesure, limites | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| TTFT (time to first token) | A | `ttft-tpot` |
| TPOT (time per output token) | A | `ttft-tpot` |
| throughput | A | `plafond-theorique` |
| goodput | A | `goodput` |
| chunked prefill | A | `chunked-prefill` |
| tensor parallel | A | `un-ou-plusieurs-gpu` |
| prefix caching | A | `gain-prefix-caching` |
| élasticité (autoscaling) | B | `elasticite` |
| taux d'occupation (utilization) | B | `taux-occupation` |

## Fil rouge et ancrage local

- **Situation** : Une mutuelle de Dakar veut offrir un assistant santé à ses 100 000 adhérents. Un fournisseur propose huit GPU haut de gamme, un autre assure qu'un seul suffit. Le directeur te demande qui dit vrai, chiffres à l'appui.
- **Personnages** : Ndèye, directrice des systèmes d'information ; Papa Ousmane, directeur financier ; deux fournisseurs.
- **Données utilisées** : fiches techniques publiques des cartes et fichiers de configuration de modèles ouverts ; charge simulée ; aucun dossier d'adhérent.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 4.11-ex01 à ex04 | La mémoire d'un modèle | O1 | 1 | non |
| 4.11-ex05 à ex08 | Le débit | O2 | 2 | non |
| 4.11-ex09 à ex11 | La latence | O3 | 2 | non |
| 4.11-ex12 à ex15 | Combien de GPU | O4 | 3 | non |
| 4.11-ex16 à ex18 | Le coût | O5 | 2 | non |
| 4.11-ex19 à ex22 | Optimiser et convaincre | O6 | 3 | non |
| 4.11-ex23 | Exercice clé : dimensionner un service LLM pour 100 000 utilisateurs | O1, O4, O5, O6 | 3 | oui → GRILLE.md (CAPACITY_REPORT.md) |

L'exercice clé est le TP 4.11 du programme. Le modèle « 7B » doit être nommé, car l'architecture change tout : en FP16, avec 4 000 tokens et 32 séquences, le cache KV demande environ 67 Go pour un modèle à 32 couches de dimension 4 096 sans GQA, et environ 17 Go avec 8 têtes KV sur 32. Les tests tirent au hasard le modèle, le contexte et la charge.

## Épreuve de niveau expert

**Épreuve** : le service prévu pour 10 requêtes par seconde sature à 4. Le calcul semblait juste et la carte n'est pas pleine. Trouver l'hypothèse fausse, refaire le dimensionnement et défendre la nouvelle facture devant le directeur financier.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | L'hypothèse fausse (longueur réelle des réponses, pic, occupation ou architecture), prouvée par une mesure à petite échelle |
| Comparer | Trois dimensionnements avec la même charge : mémoire, débit, latence P95 et coût mensuel daté |
| Choisir | Une recommandation avec sa marge, sa limite de validité et ce qui la ferait changer |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Calcul de la mémoire des poids et du cache KV | établie | autonome, à la main puis en Python |
| Estimation du débit par la bande passante mémoire | établie, approchée | comparée à une mesure sur un petit modèle |
| Décodage spéculatif et prefix caching | établie, gain selon la charge | calcul et essai local |
| Service sur plusieurs GPU | coûteuse | calcul et extrapolation documentée, sans GPU exigé |

## Ressources matérielles

- **RAM maximale** : 4 Go, avec un petit modèle quantifié servi en local
- **Téléchargements** : un petit modèle GGUF, 1 Go environ, une seule fois ; celui du module 3.8 convient
- **Temps de calcul le plus long** : quelques minutes de mesure sur processeur ; les calculs sont immédiats
- **Dépendances nouvelles** : aucune ; llama.cpp ou Ollama est déjà installé au module 3.8
- **API payante** : aucune ; les prix de GPU et d'API se lisent sur des pages publiques et sont datés

## Point de contrôle sécurité et éthique

- Surdimensionner coûte de l'argent et de l'énergie ; sous-dimensionner laisse des personnes sans réponse : le rapport chiffre les deux.
- Dans la santé, l'endroit où tournent les GPU compte autant que leur prix : le rapport indique le pays d'hébergement.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [PagedAttention et vLLM, l'article](https://arxiv.org/abs/2309.06180) | anglais | article | accès libre | Pourquoi la mémoire du cache limite le débit. |
| [Orca, le batching continu](https://www.usenix.org/conference/osdi22/presentation/yu) | anglais | article | accès libre | L'idée d'origine du batching à chaque itération. |
| [DistServe](https://arxiv.org/abs/2401.09670) | anglais | article | accès libre | Le goodput, et la séparation du prefill et du decode. |
| [Le décodage spéculatif](https://arxiv.org/abs/2211.17192) | anglais | article | accès libre | La formule du gain attendu. |
| [vLLM, la documentation](https://docs.vllm.ai/en/latest/) | anglais | documentation | accès libre | Les réglages que le calcul doit expliquer. |
| [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) | anglais | livre | lecture gratuite en ligne | Objectifs de service et calcul de capacité. |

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

- TODO(vérifier) : les fiches techniques des A100, L40S et T4 : mémoire et bande passante, avec la page du constructeur.
- TODO(vérifier) : les prix horaires de GPU et les prix d'API, relevés et datés au moment du cours.
- TODO(vérifier) : le modèle 7B et le modèle 70B à retenir comme exemples, avec leur fichier de configuration et leur licence.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
