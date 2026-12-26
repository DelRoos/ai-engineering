---
id: "B"
titre: "Inférence et performance"
parcours: "11-specialisations"
promesse: "Choisir, régler et dimensionner un service de LLM, et prouver par le calcul et la mesure qu'il tiendra sa charge."
question_saut: "Tu sais déjà comparer deux moteurs de service, expliquer d'où vient chaque milliseconde et défendre un dimensionnement pour 1 000 requêtes par seconde ?"
qcm: false
prerequis: ["2.7", "3.8", "3.11", "4.8", "4.11", "4.12"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module B — Inférence et performance

## Extrait du programme

- **Contenu** : vLLM, SGLang, TensorRT-LLM, quantification avancée, cache KV, décodage spéculatif, capacity planning, benchmarking, profilage GPU
- **Exercice clé** : Service LLM dimensionné pour 1 000 requêtes par seconde, avec un SLO de latence P95 < 500 ms, documenté

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Traduire « 1 000 requêtes par seconde, P95 < 500 ms » en un SLO mesurable et en tokens par seconde. | ex01 à ex03, exercice clé (ex36) |
| O2 | Reproduire en petit un résultat publié et améliorer une baseline sur un benchmark au protocole écrit d'avance. | ex04 à ex07, GRILLE.md (note de reproduction) |
| O3 | Coder un mini-moteur à batching continu et expliquer les décisions de l'ordonnanceur de vLLM. | ex08 à ex11 |
| O4 | Comparer vLLM, SGLang et TensorRT-LLM, et justifier un choix pour une charge et un matériel donnés. | ex12 à ex14, exercice clé (ex36), GRILLE.md (note de choix) |
| O5 | Choisir une quantification avancée en mesurant la perte par langue et par tâche. | ex15 à ex18, exercice clé (ex36) |
| O6 | Calculer quand déplacer, partager ou recalculer un cache KV entre plusieurs serveurs. | ex19 à ex22, exercice clé (ex36) |
| O7 | Mesurer le gain ou la perte du décodage spéculatif selon la charge du serveur. | ex23 à ex25 |
| O8 | Lire une trace de profilage GPU et nommer ce qui limite le calcul. | ex26 à ex28 |
| O9 | Dimensionner un service pour 1 000 requêtes par seconde à partir d'un simulateur calé sur des mesures locales. | ex29 à ex32, exercice clé (ex36) |
| O10 | Préparer une contribution open source utile et défendre un dossier de service, limites comprises. | ex33 à ex35, exercice clé (ex36), GRILLE.md |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Le contrat : 1 000 requêtes par seconde | 3 |
| 2 | Papiers et benchmarks | 4 |
| 3 | Dans le moteur : vLLM | 4 |
| 4 | SGLang, TensorRT-LLM et le choix du moteur | 3 |
| 5 | Quantification avancée | 4 |
| 6 | Le cache KV entre plusieurs serveurs | 4 |
| 7 | Décodage spéculatif avancé | 3 |
| 8 | Profiler le GPU | 3 |
| 9 | Dimensionner et tenir la charge | 4 |
| 10 | Contribuer et défendre | 4 |

## Notions, dans l'ordre

Le module 3.8 a montré les mécanismes de l'inférence et présenté les moteurs. Le module 3.11 a expliqué la quantification et le décodage spéculatif. Le module 4.8 a traité le cache, le routage et le coût d'une application. Les modules 4.11 et 4.12 ont donné le calcul de capacité et la mesure sous charge, et le module 2.7 le profilage. Ce track ne les refait pas. Quatre notions repartent de ces modules pour aller plus loin : l'élasticité et le gain du décodage spéculatif (4.11), la trace (2.7) et le budget de latence (4.8). Le track ouvre les moteurs, passe d'un serveur à plusieurs et va jusqu'à une cible qu'aucun PC ne peut atteindre. Règle constante : calculer, mesurer en petit, extrapoler, puis dire ce qui n'est pas prouvé.

**Ordre conseillé** : ce track s'ouvre après l'étape 4 et tous ses prérequis y sont. L'étape 5 n'est pas nécessaire pour le commencer. Le module 5.6 aide à compléter le dossier avec l'énergie consommée.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `slo-a-preciser` | 500 ms, mais pour quoi ? Premier token ou réponse entière | O1 |
| 1 | `requetes-en-tokens` | De 1 000 requêtes par seconde à des tokens par seconde | O1 |
| 1 | `occupation-et-attente` | Plus le serveur est occupé, plus la file s'allonge | O1 |
| 1 | `budget-500-ms` | Partager 500 ms entre réseau, file, prefill et génération | O1 |
| 1 | `classes-de-trafic` | Trafic immédiat et trafic qui peut attendre : deux SLO | O1 |
| 1 | `budget-erreur` | Le budget d'erreur : combien de requêtes peuvent rater le SLO | O1 |
| 2 | `carte-des-papiers` | La carte des papiers : quelle idée répond à quel problème | O2 |
| 2 | `lire-papier-systeme` | Lire un papier de systèmes : charge, matériel, baseline | O2 |
| 2 | `reproduire-une-courbe` | Reproduire une courbe sur un PC, à une autre échelle | O2 |
| 2 | `mlperf-inference` | MLPerf Inference : des scénarios et des règles communes | O2 |
| 2 | `protocole-avant-mesure` | Écrire le protocole avant de mesurer | O2 |
| 2 | `baseline-bien-reglee` | Régler aussi la baseline : une comparaison juste | O2 |
| 2 | `benchmark-a-battre` | Choisir un benchmark à battre à sa portée | O2 |
| 3 | `vie-d-une-requete` | Suivre une requête, de l'arrivée au dernier token | O3 |
| 3 | `mini-moteur` | Écrire un mini-moteur à batching continu | O3 |
| 3 | `ordonnanceur` | L'ordonnanceur : qui calcule au prochain tour ? | O3 |
| 3 | `allouer-des-blocs` | Allouer et libérer les blocs du cache KV | O3 |
| 3 | `preemption` | Plus de place : interrompre une requête et la reprendre | O3 |
| 3 | `hachage-des-prefixes` | Reconnaître un préfixe déjà calculé grâce à une empreinte | O3 |
| 3 | `parametres-vllm` | Les paramètres de vLLM qui changent vraiment le résultat | O3 |
| 4 | `radix-attention` | SGLang : ranger les préfixes dans un arbre | O4 |
| 4 | `programmes-llm` | SGLang : décrire plusieurs appels comme un seul programme | O4 |
| 4 | `sortie-contrainte-rapide` | Produire du JSON valide sans ralentir le serveur | O4 |
| 4 | `tensorrt-llm` | TensorRT-LLM : un moteur pensé pour les cartes NVIDIA | O4 |
| 4 | `moteur-et-materiel` | Quel moteur accepte quel matériel ? | O4 |
| 4 | `comparer-les-moteurs` | Comparer des moteurs à réglages équivalents | O4 |
| 4 | `choisir-un-moteur` | Choisir : débit, latence, maintenance, dépendance à un constructeur | O4 |
| 5 | `activations-extremes` | Quantifier les activations d'un LLM : le problème des valeurs extrêmes | O5 |
| 5 | `smoothquant` | SmoothQuant : déplacer la difficulté vers les poids | O5 |
| 5 | `rotations` | Tourner l'espace pour étaler les valeurs : QuaRot | O5 |
| 5 | `formats-flottants-courts` | FP8 et formats plus courts : garder une virgule flottante | O5 |
| 5 | `bits-par-couche` | Donner plus de bits aux couches sensibles | O5 |
| 5 | `donnees-de-calibration` | Les données de calibration : elles décident de ce qui est protégé | O5 |
| 5 | `cache-en-2-bits` | Descendre le cache KV à 2 bits : l'idée de KIVI | O5 |
| 5 | `perte-par-langue` | Mesurer la perte par langue et par tâche | O5 |
| 6 | `etages-du-cache` | GPU, mémoire vive, disque : les étages du cache | O6 |
| 6 | `recalculer-ou-deplacer` | Recalculer ou déplacer : trouver le seuil | O6 |
| 6 | `evincer` | Que jeter quand le cache est plein ? | O6 |
| 6 | `router-par-prefixe` | Envoyer la requête là où son préfixe existe déjà | O6 |
| 6 | `separer-prefill-decode` | Séparer prefill et decode sur des machines différentes | O6 |
| 6 | `transfert-du-cache` | Le coût du transfert entre machines | O6 |
| 6 | `cache-et-clients` | Un cache partagé peut trahir un client : l'isoler | O6 |
| 7 | `sources-de-brouillon` | D'où vient le brouillon : petit modèle, n-grammes ou têtes | O7 |
| 7 | `brouillon-n-grammes` | Copier depuis le prompt : le brouillon gratuit | O7 |
| 7 | `tetes-de-brouillon` | Des têtes qui prédisent plusieurs tokens : Medusa et EAGLE | O7 |
| 7 | `arbre-de-brouillons` | Vérifier plusieurs suites à la fois : l'arbre | O7 |
| 7 | `speculation-sous-charge` | Serveur plein : quand la spéculation ralentit tout | O7 |
| 7 | `longueur-du-brouillon` | Adapter la longueur du brouillon en cours de route | O7 |
| 8 | `anatomie-gpu` | Dans un GPU : unités de calcul, caches et mémoire | O8 |
| 8 | `roofline` | Le modèle roofline : calcul ou mémoire, en un graphique | O8 |
| 8 | `trace-gpu` | Lire une trace GPU, ligne par ligne | O8 |
| 8 | `occupation-trompeuse` | « GPU à 100 % » ne veut pas dire bien utilisé | O8 |
| 8 | `trous-dans-la-trace` | Les trous dans la trace : le GPU attend le processeur | O8 |
| 8 | `plusieurs-gpu` | Quand les GPU s'attendent entre eux | O8 |
| 8 | `meme-methode-sur-cpu` | La même méthode avec llama.cpp, sur processeur | O8 |
| 9 | `simuler-un-service` | Simuler un service : arrivées, file, réplicas | O9 |
| 9 | `caler-le-simulateur` | Caler le simulateur sur des mesures réelles | O9 |
| 9 | `extrapoler` | Du PC à 1 000 requêtes par seconde : ce qui se transpose | O9 |
| 9 | `fourchette-de-capacite` | Donner une fourchette, pas un seul chiffre | O9 |
| 9 | `repartir-la-charge` | Répartir la charge entre réplicas | O9 |
| 9 | `ajouter-a-temps` | Régler l'autoscaling : quel signal, quel délai, quelle réserve | O9 |
| 9 | `refuser-tot` | Refuser tôt pour protéger les autres | O9 |
| 9 | `essai-de-panne` | Perdre un réplica en plein pic : l'essai | O9 |
| 10 | `trouver-ou-aider` | Trouver où aider dans un moteur open source | O10 |
| 10 | `issue-performance` | Une issue de performance que l'on peut rejouer | O10 |
| 10 | `proposer-une-mesure` | Proposer un correctif, une documentation ou un benchmark | O10 |
| 10 | `dossier-de-service` | Le dossier de service : SLO, calcul, mesures, coût | O10 |
| 10 | `limites-du-dossier` | Écrire ce que l'extrapolation ne prouve pas | O10 |
| 10 | `defendre-ses-choix` | Défendre ses choix quand une hypothèse change | O10 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| SLO (service level objective) | A | `slo-a-preciser` |
| budget d'erreur (error budget) | B | `budget-erreur` |
| benchmark | A | `benchmark-a-battre` |
| baseline | A | `baseline-bien-reglee` |
| scheduler (ordonnanceur) | A | `ordonnanceur` |
| préemption (preemption) | B | `preemption` |
| constrained decoding | A | `sortie-contrainte-rapide` |
| calibration (calibration) | B | `donnees-de-calibration` |
| KV offloading | A | `etages-du-cache` |
| disaggregated prefill | A | `separer-prefill-decode` |
| draft model | A | `sources-de-brouillon` |
| roofline | A | `roofline` |
| load shedding | A | `refuser-tot` |
| autoscaling | A | `ajouter-a-temps` |

## Fil rouge et ancrage local

- **Situation** : À Rabat, un opérateur de télécommunications veut traiter les messages de ses abonnés avec un LLM. Le service trouve le sujet, puis propose une réponse d'une phrase. Aux heures de pointe, il annonce 1 000 requêtes par seconde et exige « moins de 500 ms ». Trois fournisseurs promettent trois nombres de GPU très différents. Tu dois établir ton propre chiffre, avec un PC de 8 Go.
- **Personnages** : Ghita, responsable de la plateforme ; Yassine, ingénieur réseau ; Maïmouna, acheteuse, qui compare les offres.
- **Données utilisées** : messages d'abonnés fictifs en français, avec quelques messages en arabe et en anglais, générés avec une graine fixe ; arrivées simulées ; traces GPU enregistrées et fournies dans le dépôt (à produire et à publier sous licence CC BY-SA 4.0). Le volume de 1 000 requêtes par seconde vient du programme ; les autres chiffres de l'opérateur sont inventés.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| B-ex01 à ex03 | Le contrat : 1 000 requêtes par seconde | O1 | 2 | non |
| B-ex04 à ex07 | Papiers et benchmarks | O2 | 3 | oui → GRILLE.md (note de reproduction) |
| B-ex08 à ex11 | Dans le moteur : vLLM | O3 | 3 | non |
| B-ex12 à ex14 | SGLang, TensorRT-LLM et le choix du moteur | O4 | 3 | oui → GRILLE.md (note de choix) |
| B-ex15 à ex18 | Quantification avancée | O5 | 3 | non |
| B-ex19 à ex22 | Le cache KV entre plusieurs serveurs | O6 | 3 | non |
| B-ex23 à ex25 | Décodage spéculatif avancé | O7 | 3 | non |
| B-ex26 à ex28 | Profiler le GPU | O8 | 3 | non |
| B-ex29 à ex32 | Dimensionner et tenir la charge | O9 | 3 | non |
| B-ex33 à ex35 | Contribuer et défendre | O10 | 3 | oui → GRILLE.md (contribution) |
| B-ex36 | Exercice clé : un service LLM dimensionné pour 1 000 requêtes par seconde | O1, O4, O5, O6, O9, O10 | 3 | oui → GRILLE.md (dossier de service, oral) |

L'exercice clé (ex36) est le projet de spécialisation du programme. Il est validé comme un projet d'étape : tests et contrôles de qualité, puis note de l'agent correcteur d'au moins 14/20. Un examen oral avec l'IA, réussi à 70 %, termine la validation. Le dossier est rédigé en anglais et l'oral se passe en anglais, comme aux étapes 5 et 6.

**La cible dépasse la machine : voici la variante locale, obligatoire.**

1. **Calculer.** Fixer le SLO, puis calculer à la main les tokens par seconde, la mémoire, le nombre de GPU et le coût, avec des prix datés. Exemple de premier calcul : 1 000 requêtes par seconde avec 20 tokens écrits chacune font 20 000 tokens générés par seconde.
2. **Mesurer en petit.** Servir un petit modèle avec llama.cpp sur le PC, à quelques requêtes en parallèle, et relever TTFT, TPOT et débit avec leurs intervalles de confiance.
3. **Simuler.** Caler le simulateur sur ces mesures, vérifier sa prédiction sur une charge jamais utilisée pour le caler, puis lui donner les caractéristiques publiées d'un GPU.
4. **Extrapoler.** Donner une fourchette de réplicas, l'hypothèse qui pèse le plus et la mesure qu'il faudrait faire sur un vrai GPU avant de signer.

Le rendu dit toujours « calculé », « mesuré » ou « simulé » à côté de chaque chiffre. Un essai de vLLM ou de SGLang sur un GPU gratuit en ligne est une option. Il ne rapporte aucun point supplémentaire.

**Le SLO de 500 ms.** Le programme ne dit pas s'il porte sur le premier token ou sur la réponse entière. Par défaut, l'énoncé retient la lecture stricte. À 1 000 requêtes par seconde, la réponse entière, courte (environ 20 tokens), arrive en moins de 500 ms au P95. Le dossier donne aussi le TTFT P95 et dit à partir de quelle longueur la cible n'est plus réaliste.

**Papiers à lire** (une note d'une page chacun, dont un reproduit en petit) :

- [PagedAttention et vLLM](https://arxiv.org/abs/2309.06180), [SGLang](https://arxiv.org/abs/2312.07104), [Sarathi-Serve](https://arxiv.org/abs/2403.02310) et [DistServe](https://arxiv.org/abs/2401.09670) pour le service ;
- [SmoothQuant](https://arxiv.org/abs/2211.10438), [QuaRot](https://arxiv.org/abs/2404.00456) et [KIVI](https://arxiv.org/abs/2402.02750) pour la quantification ;
- [Medusa](https://arxiv.org/abs/2401.10774) et [EAGLE](https://arxiv.org/abs/2401.15077) pour le décodage spéculatif.

**Benchmarks à battre** : la référence est toujours une baseline mesurée sur le même PC. Chaque comparaison donne ses intervalles de confiance et un test de significativité, comme dans tout projet d'étape.

- Débit utile (goodput) de llama.cpp avec ses réglages par défaut, sur la charge de l'opérateur : l'améliorer sans perte de qualité au-delà du seuil écrit d'avance.
- Erreur du simulateur : prédire le P95 d'une charge nouvelle avec moins de 20 % d'erreur. Ce seuil s'inspire du TP 4.12, qui l'applique au point de saturation ; il reste à confirmer.
- Règles de [MLPerf Inference](https://arxiv.org/abs/1911.02549) : les lire et appliquer un de ses scénarios en petit. Ses scores publiés servent de comparaison critique, jamais de seuil de validation.

**Contribution open source** : une issue rejouable, une documentation ou une pull request publique, pour un moteur ou un outil de mesure. Elle est obligatoire et documentée. Son acceptation par les mainteneurs n'est jamais exigée : elle ne compte que pour la mention expert.

Les tests automatiques utilisent un faux serveur et un simulateur à graine fixe : aucun modèle n'est chargé, pour rester sous 30 secondes et 1 Go de RAM.

## Épreuve de niveau expert

**Épreuve** : un fournisseur montre un benchmark où son moteur est « 3 fois plus rapide » que vLLM et propose deux fois moins de GPU que ton calcul. Tu as son rapport, ses courbes et ton PC. Dire ce que son essai prouve, refaire la partie vérifiable et recommander un nombre de GPU à l'opérateur.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Les écarts du protocole : longueurs, cache déjà chaud, baseline mal réglée, percentile absent ou quantification différente |
| Comparer | Les deux dimensionnements recalculés avec la même charge et le même SLO, et une expérience réduite sur le point le plus douteux |
| Choisir | Une fourchette de GPU, le risque accepté, et l'essai à exiger du fournisseur avant de signer |
| Maintenir | Les mesures à relancer à chaque nouvelle version du moteur ou du modèle, et le seuil qui déclenche une alerte |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| vLLM et SGLang | établie | lecture du code et mini-moteur en local ; exécution sur GPU gratuit en option |
| TensorRT-LLM | établie, demande un GPU NVIDIA | documentation, traces fournies et comparaison critique |
| SmoothQuant | établie | version miniature en local |
| QuaRot et cache KV en 2 bits | récente | version miniature et lecture critique |
| Séparer prefill et decode | établie à grande échelle, coûteuse | simulation et calcul du transfert |
| Medusa, EAGLE et arbres de brouillons | récente, déjà reprise par des moteurs courants | n-grammes et petit modèle en local ; EAGLE-3 avec llama.cpp en option, mémoire et gain à mesurer ; Medusa par la lecture |
| Capacity planning par simulation | établie | autonome, en local |
| Profilage GPU | établie, demande un GPU | traces fournies ; même méthode appliquée au processeur |

## Ressources matérielles

- **RAM maximale** : 5 Go visés pour le serveur local, le harnais et le simulateur
- **Téléchargements** : un petit modèle GGUF en deux ou trois quantifications et un modèle de brouillon, à annoncer avec leur taille ; ceux des modules 3.8 et 4.12 sont réutilisés
- **Temps de calcul le plus long** : une série complète de mesures sur 4 cœurs, probablement plus d'une heure, à mesurer à l'étape 2 ; le simulateur doit tourner en quelques secondes
- **Dépendances nouvelles** : aucune imposée ; llama.cpp, httpx et locust viennent des modules 3.8 et 4.12. vLLM, SGLang et TensorRT-LLM ne sont pas à installer sur le PC
- **Matériel spécial** : aucun GPU exigé ; un GPU gratuit en ligne est une option, selon l'offre du moment
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Les messages d'abonnés contiennent des données personnelles : le projet n'utilise que des messages fictifs, et les journaux de mesure ne gardent que des longueurs et des durées.
- Un cache partagé entre clients peut révéler qu'un texte a déjà été envoyé : le dossier décrit l'isolation choisie.
- La quantification peut abîmer une langue plus qu'une autre : la perte est publiée par langue, pas seulement en moyenne.
- Les essais de charge visent seulement un serveur lancé par l'apprenant, jamais un service public.
- Un chiffre simulé n'est jamais présenté comme mesuré.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Documentation de vLLM](https://docs.vllm.ai/en/latest/) | anglais | documentation | accès libre ; code sous Apache-2.0 | L'architecture, les paramètres et les mesures du moteur. |
| [Documentation de SGLang](https://docs.sglang.io/) | anglais | documentation | accès libre ; code sous Apache-2.0 | Le deuxième moteur à comparer, et ses choix différents. |
| [Documentation de TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/) | anglais | documentation | accès libre | Ce que propose un moteur lié à un constructeur. |
| [How to Scale Your Model](https://jax-ml.github.io/scaling-book/) | anglais | livre en ligne | accès libre | Roofline, inférence, service et GPU, avec des calculs à refaire. |
| [llama.cpp, le décodage spéculatif](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md) | anglais | documentation | MIT | Les brouillons qu'on peut essayer sur un PC. |
| [MLPerf Inference](https://github.com/mlcommons/inference) | anglais | dépôt | Apache-2.0 | Un protocole de benchmark public, avec ses règles. |
| [Efficient Memory Management with PagedAttention](https://arxiv.org/abs/2309.06180) | anglais | article | CC BY 4.0 | Le papier à lire en premier. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date : sans objet (validé par le projet)
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : le sens du SLO « P95 < 500 ms » dans le programme (premier token ou réponse entière). La fiche retient la réponse entière par défaut ; le mainteneur tranche avant l'énoncé.
- TODO(vérifier) : le GPU, son prix horaire et le modèle retenus comme exemple, avec la page du constructeur, la licence et la date du relevé.
- TODO(vérifier) : l'installation de vLLM sur processeur : la documentation lue le 26 décembre 2026 demande Linux, avec AVX-512 conseillé et AVX2 en fonctions limitées. Sa consommation de RAM sur 8 Go reste à mesurer avant d'en faire une option.
- TODO(vérifier) : SGLang sur processeur : la documentation lue le 26 décembre 2026 vise les Xeon avec AMX. Le track le traite donc sans installation locale.
- TODO(vérifier) : les méthodes de décodage spéculatif présentes dans la version de llama.cpp retenue, et leur gain sur 2 et 4 cœurs.
- TODO(vérifier) : les paramètres et les moteurs internes de TensorRT-LLM dans la version du cours, et la licence exacte de ses différentes parties.
- TODO(vérifier) : l'origine et la licence des traces GPU à fournir : elles doivent être enregistrées par le projet, sur un GPU gratuit.
- TODO(vérifier) : l'erreur de 20 % du simulateur, à atteindre sur la machine minimale avant d'en faire un critère.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
