---
id: "3.11"
titre: "Théorie des LLM"
parcours: "03-llm"
promesse: "Expliquer pourquoi les LLM marchent, où ils cassent, et prévoir un résultat par le calcul avant de lancer l'expérience."
question_saut: "Tu sais déjà expliquer sans notes ce que Chinchilla a changé, pourquoi 4 bits suffisent souvent et d'où vient la perte de DPO ?"
qcm: true
prerequis: ["0.6", "0.7", "2.4", "3.1", "3.7", "3.8"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-19
---

# Fiche du module 3.11 — Théorie des LLM

## Extrait du programme

- **Contenu** : Scaling laws (Kaplan, Chinchilla, compute-optimal) ; tokenisation (BPE, WordPiece, Unigram) et effet sur les langues peu dotées ; quantification (pourquoi 4 bits fonctionne, où ça casse, QAT et PTQ, GGUF, AWQ, GPTQ) ; attention (complexité O(n²), linéaire, sparse, sliding window, FlashAttention) ; architectures (MoE, MLA, GQA, Mamba) ; inférence (prefill et decode, cache KV, sampling, beam search, décodage spéculatif) ; alignement (le pourquoi mathématique de RLHF, DPO et GRPO)
- **Exercice clé** : TP 3.11 : trois expériences de théorie appliquée

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Ajuster une loi de puissance et prédire la perte d'un modèle jamais entraîné. | ex01 à ex04, exercice clé (ex31), qcm |
| O2 | Programmer BPE et mesurer le coût d'un tokenizer pour une langue peu dotée. | ex05 à ex08, exercice clé (ex31), qcm |
| O3 | Mesurer l'erreur de quantification et expliquer le point de rupture. | ex09 à ex13, exercice clé (ex31), qcm |
| O4 | Calculer le coût d'une attention et dire ce que chaque variante économise. | ex14 à ex16, qcm |
| O5 | Comparer des architectures par leurs calculs, leur mémoire et leurs limites. | ex17 à ex19, qcm |
| O6 | Expliquer ce que chaque méthode de génération garantit, ou ne garantit pas. | ex20 à ex23, qcm |
| O7 | Dériver la perte de DPO et relier RLHF, DPO et GRPO. | ex24 à ex27, qcm |
| O8 | Mener trois expériences réduites et écrire ce qu'elles prouvent. | ex28 à ex30, exercice clé (ex31), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Les scaling laws | 4 |
| 2 | La tokenisation en profondeur | 4 |
| 3 | Pourquoi la quantification marche | 5 |
| 4 | Le coût de l'attention | 3 |
| 5 | Les architectures modernes | 3 |
| 6 | La théorie de l'inférence | 4 |
| 7 | Les mathématiques de l'alignement | 4 |
| 8 | Relier théorie et expérience | 4 |

## Notions, dans l'ordre

Les modules 2.4, 3.1, 3.7 et 3.8 ont montré ces techniques et comment s'en servir. Ici, on revient sur chacune avec une seule question : pourquoi ? Chaque formule est construite pas à pas, puis vérifiée par une petite expérience. Le module 4.11 s'appuie sur ces calculs.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `loi-de-puissance` | Une droite en échelle log-log : la loi de puissance | O1 |
| 1 | `compter-flops` | Compter le calcul d'un entraînement | O1 |
| 1 | `kaplan` | Kaplan : la perte baisse de façon prévisible | O1 |
| 1 | `chinchilla` | Chinchilla : le modèle était trop gros pour ses données | O1 |
| 1 | `compute-optimal` | Compute-optimal : partager un budget entre taille et données | O1 |
| 1 | `ajuster-et-predire` | Ajuster sa courbe, prédire, puis vérifier | O1 |
| 1 | `limites-scaling` | Ce que les scaling laws ne disent pas | O1 |
| 2 | `compression-tokens` | Un tokenizer est un compresseur | O2 |
| 2 | `bpe-de-zero` | BPE de zéro : compter, fusionner, recommencer | O2 |
| 2 | `octets-unicode` | Octets et Unicode : aucun caractère inconnu | O2 |
| 2 | `wordpiece` | WordPiece : choisir la fusion autrement | O2 |
| 2 | `unigram` | Unigram : partir de tout, puis retirer | O2 |
| 2 | `surcout-langues` | Le surcoût des langues peu dotées : mesure et conséquences | O2 |
| 2 | `taille-vocabulaire` | Un vocabulaire plus grand : ce qu'on gagne, ce qu'on paie | O2 |
| 3 | `arrondir-poids` | Arrondir un poids : échelle, zéro et erreur | O3 |
| 3 | `pourquoi-4-bits` | Pourquoi 4 bits suffisent souvent | O3 |
| 3 | `poids-extremes` | Les valeurs extrêmes : là où ça casse | O3 |
| 3 | `quantifier-par-groupes` | Quantifier par petits groupes : l'idée des formats GGUF | O3 |
| 3 | `gptq` | GPTQ : corriger l'erreur au fur et à mesure | O3 |
| 3 | `awq` | AWQ : protéger les poids qui comptent | O3 |
| 3 | `ptq-ou-qat` | PTQ ou QAT : après ou pendant l'entraînement | O3 |
| 3 | `point-de-rupture` | Trouver le point de rupture avec la perplexité | O3 |
| 4 | `cout-quadratique` | O(n²) : d'où vient le carré | O4 |
| 4 | `temps-ou-memoire` | Deux coûts à ne pas confondre : calcul et mémoire | O4 |
| 4 | `flashattention` | FlashAttention : même résultat, moins de trajets en mémoire | O4 |
| 4 | `sliding-window` | Regarder seulement autour : sliding window | O4 |
| 4 | `sparse-attention` | L'attention sparse : choisir qui regarde qui | O4 |
| 4 | `attention-lineaire` | L'attention linéaire : ce qu'on perd en changeant l'ordre | O4 |
| 5 | `gqa` | GQA : partager les clés et les valeurs | O5 |
| 5 | `mla` | MLA : compresser le cache au lieu de le partager | O5 |
| 5 | `moe-routage` | MoE : router chaque token vers quelques experts | O5 |
| 5 | `moe-equilibre` | Garder les experts occupés : l'équilibre de charge | O5 |
| 5 | `espace-etats` | Les modèles à espace d'états : une mémoire de taille fixe | O5 |
| 5 | `mamba` | Mamba : choisir ce qu'on retient | O5 |
| 5 | `comparer-architectures` | Comparer sans se laisser impressionner | O5 |
| 6 | `deux-regimes` | Prefill et decode : pourquoi deux régimes si différents | O6 |
| 6 | `kv-cache-exactitude` | Le cache KV ne change pas le résultat : la preuve | O6 |
| 6 | `sampling-distribution` | Ce que température, top-k et top-p font à la distribution | O6 |
| 6 | `beam-search-biais` | Beam search : la suite la plus probable n'est pas la meilleure | O6 |
| 6 | `speculatif-exact` | Décodage spéculatif : pourquoi la distribution reste la même | O6 |
| 6 | `taux-acceptation` | Le taux d'acceptation décide du gain | O6 |
| 7 | `bradley-terry` | Des préférences à un score : Bradley-Terry | O7 |
| 7 | `objectif-rlhf` | L'objectif du RLHF : la récompense moins la divergence KL | O7 |
| 7 | `politique-optimale` | La politique optimale, dérivée pas à pas | O7 |
| 7 | `gradient-politique` | Le gradient de politique : renforcer ce qui a marché | O7 |
| 7 | `deriver-dpo` | De RLHF à DPO : faire disparaître la récompense | O7 |
| 7 | `avantage-grpo` | GRPO : un avantage calculé dans le groupe | O7 |
| 7 | `surapprendre-recompense` | Trop optimiser une récompense imparfaite | O7 |
| 8 | `hypothese-chiffree` | Écrire une prédiction chiffrée avant de lancer | O8 |
| 8 | `experience-reduite` | Réduire une expérience sans la vider de son sens | O8 |
| 8 | `lire-article-theorie` | Lire un article théorique : hypothèses, résultat, portée | O8 |
| 8 | `ecart-theorie-mesure` | Expliquer un écart entre théorie et mesure | O8 |
| 8 | `rapport-theorie` | Écrire THEORY.md : preuves, courbes et limites | O8 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| scaling law | A | `loi-de-puissance` |
| compute-optimal | A | `compute-optimal` |
| BPE (byte pair encoding) | A | `bpe-de-zero` |
| PTQ, QAT | A | `ptq-ou-qat` |
| perplexité (perplexity) | B | `point-de-rupture` |
| sliding window | A | `sliding-window` |
| Mixture of Experts (MoE) | A | `moe-routage` |
| state space model | A | `espace-etats` |
| sampling | A | `sampling-distribution` |
| beam search | A | `beam-search-biais` |
| décodage spéculatif (speculative decoding) | B | `speculatif-exact` |
| policy gradient | A | `gradient-politique` |

## Fil rouge et ancrage local

- **Situation** : À Kaolack, une maison d'édition scolaire publie en français et en wolof. Elle veut son propre petit modèle de langue. Un prestataire lui promet un modèle « dix fois plus gros, donc dix fois meilleur ». Avant de signer, l'éditrice te demande ce que la théorie prévoit, et ce que tu peux vérifier sur un PC.
- **Personnages** : Astou, éditrice ; Modou, linguiste et locuteur du wolof.
- **Données utilisées** : un corpus français et un corpus wolof de petite taille, sous licence ouverte ; source, taille et licence à confirmer avant le cours.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 3.11-ex01 à ex04 | Les scaling laws | O1 | 2 | non |
| 3.11-ex05 à ex08 | La tokenisation en profondeur | O2 | 2 | non |
| 3.11-ex09 à ex13 | Pourquoi la quantification marche | O3 | 3 | non |
| 3.11-ex14 à ex16 | Le coût de l'attention | O4 | 3 | non |
| 3.11-ex17 à ex19 | Les architectures modernes | O5 | 3 | non |
| 3.11-ex20 à ex23 | La théorie de l'inférence | O6 | 3 | non |
| 3.11-ex24 à ex27 | Les mathématiques de l'alignement | O7 | 3 | non |
| 3.11-ex28 à ex30 | Relier théorie et expérience | O8 | 3 | non |
| 3.11-ex31 | Exercice clé : trois expériences de théorie appliquée | O1, O2, O3, O8 | 3 | oui → GRILLE.md (THEORY.md) |

L'exercice clé est le TP 3.11 du programme, en trois parties : A (scaling laws), B (quantification), C (BPE de zéro). Partie A : trois tailles donnent une droite, pas une preuve. L'apprenant prédit donc d'abord la perte d'un quatrième modèle, de 2,5 millions de paramètres, puis l'entraîne. Le modèle de 20 millions est le plus coûteux : l'apprenant calcule sa durée avant de le lancer, et peut l'entraîner sur un GPU gratuit ou partir des points de mesure fournis. Partie B : dans les formats GGUF, « 2 bits » et « 4 bits » sont des moyennes approchées ; on note la taille réelle par poids. `THEORY.md` est rédigé en anglais, selon le palier de l'étape 3.

## Épreuve de niveau expert

**Épreuve** : un article annonce qu'une nouvelle architecture « bat les Transformers avec dix fois moins de calcul ». Seuls l'article, ses tableaux et un petit modèle public sont disponibles. Dire ce qui est prouvé, ce qui ne l'est pas, et si l'éditrice doit en tenir compte.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | L'hypothèse ou la comparaison fragile de l'article : budget, données, longueur de contexte ou réglage du modèle de référence |
| Comparer | Une prédiction calculée à la main, puis une expérience réduite à budget égal, avec l'écart expliqué |
| Choisir | Une recommandation qui sépare ce qui est démontré, mesuré et supposé, et dit quelle expérience ferait changer d'avis |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Scaling laws | établie, coefficients propres à chaque cadre | expérience réduite sur de très petits modèles |
| BPE, WordPiece et Unigram | établie | BPE autonome en Python pur ; les deux autres sur de petits exemples |
| Quantification PTQ, GPTQ et AWQ | établie | essai local avec GGUF ; GPTQ et AWQ par le calcul et les résultats publiés |
| QAT | établie, coûteuse | petit réseau en local, puis lecture documentée |
| MoE, MLA et GQA | établie | calculs à la main et versions miniatures |
| Mamba et attention linéaire | récente, comparaison encore discutée | version miniature et lecture critique |
| RLHF, DPO et GRPO | établie pour RLHF et DPO, récente pour GRPO | dérivation à la main et exemple jouet ; la pratique est au module 3.7 |

## Ressources matérielles

- **RAM maximale** : 4 Go
- **Téléchargements** : un modèle ouvert d'environ 0,5 milliard de paramètres en FP16, 1 Go environ, une seule fois ; les versions 8, 4 et 2 bits sont produites sur le PC
- **Temps de calcul le plus long** : l'entraînement du modèle de 20 millions de paramètres, probablement plusieurs heures sur 4 cœurs, à mesurer à l'étape 2 ; points de mesure fournis pour ceux qui ne peuvent pas le lancer
- **Dépendances nouvelles** : aucune ; PyTorch et llama.cpp sont déjà installés aux modules 2.2 et 3.8
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un tokenizer mal adapté fait payer plus cher et répondre moins bien dans certaines langues : le module chiffre cet écart.
- Le corpus wolof est utilisé avec sa licence et sa source ; aucun texte n'est copié d'un site sans autorisation.
- La quantification peut abîmer une langue plus qu'une autre : la perplexité est mesurée en français et en wolof.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Scaling Laws for Neural Language Models (Kaplan)](https://arxiv.org/abs/2001.08361) | anglais | article | accès libre | Les premières lois, et leurs hypothèses. |
| [Chinchilla](https://arxiv.org/abs/2203.15556) | anglais | article | accès libre | Le partage du budget entre taille et données. |
| [Les tokenizers, cours Hugging Face](https://huggingface.co/learn/llm-course/fr/chapter6/1) | français | cours | accès libre | BPE, WordPiece et Unigram expliqués en français. |
| [minbpe (Karpathy)](https://github.com/karpathy/minbpe) | anglais | dépôt | MIT | Un BPE court, à lire après avoir écrit le sien. |
| [GPTQ](https://arxiv.org/abs/2210.17323) | anglais | article | accès libre | Corriger l'erreur de quantification. |
| [DPO](https://arxiv.org/abs/2305.18290) | anglais | article | accès libre | La dérivation complète, à suivre ligne par ligne. |
| [Stanford CS336](https://stanford-cs336.github.io/) | anglais | cours | accès libre | Construire un modèle de langue de zéro, avec ses exercices. |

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

- TODO(vérifier) : le corpus wolof et le corpus français : source, taille, licence et qualité.
- TODO(vérifier) : le modèle d'environ 0,5 milliard de paramètres à quantifier, sa licence et les formats GGUF disponibles à 2 bits.
- TODO(vérifier) : la durée réelle des entraînements de 1, 5 et 20 millions de paramètres sur la machine minimale, et la taille de corpus qui évite de surapprendre.
- TODO(vérifier) : les coefficients de Kaplan et de Chinchilla, à citer depuis les articles ; vérifier aussi les critiques publiées de l'ajustement de Chinchilla.
- TODO(vérifier) : la taille du module (8 chapitres, 53 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
