---
id: "4.12"
titre: "Performance engineering à l'échelle"
parcours: "04-production"
promesse: "Mesurer un serveur LLM sous charge, trouver ce qui le freine, et prouver chaque gain par des chiffres."
question_saut: "Tu sais déjà prédire le point de saturation d'un serveur LLM, le mesurer et l'améliorer sans perdre en qualité ?"
qcm: true
prerequis: ["1.9", "2.7", "4.11"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 4.12 — Performance engineering à l'échelle

## Extrait du programme

- **Contenu** : Mesurer un serveur LLM comme vLLM sous charge concurrente ; trouver le goulot (calcul GPU, bande passante mémoire, ordonnancement CPU) ; régler le batching (taille, batching continu, chunked prefill) et le cache KV (prefix caching, cache quantifié) ; routage entre modèles selon la tâche ; rigueur de mesure (warm-up, intervalles de confiance, charge réaliste et adverse)
- **Exercice clé** : TP 4.12 : mesurer et optimiser un serveur LLM

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Écrire un harnais qui mesure TTFT, TPOT et débit sans fausser la mesure. | ex01 à ex04, exercice clé (ex23), qcm |
| O2 | Construire une charge qui ressemble à l'usage réel, et une charge adverse. | ex05 à ex07, qcm |
| O3 | Prédire puis mesurer le point de saturation, et nommer ce qui limite le serveur. | ex08 à ex11, exercice clé (ex23), qcm |
| O4 | Régler un serveur une variable à la fois et justifier chaque réglage. | ex12 à ex15, exercice clé (ex23), qcm |
| O5 | Mesurer l'effet d'un routage sur la latence, le coût et la qualité. | ex16 à ex18, qcm |
| O6 | Démontrer un gain avec un intervalle de confiance et écrire un rapport reproductible. | ex19 à ex22, exercice clé (ex23), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Écrire un harnais de charge | 4 |
| 2 | Une charge réaliste | 3 |
| 3 | Trouver la saturation et le goulot | 4 |
| 4 | Régler le batching et le cache | 4 |
| 5 | Router entre modèles | 3 |
| 6 | Prouver et rapporter | 5 |

## Notions, dans l'ordre

Le module 1.9 a donné la rigueur de mesure, le module 2.7 le profilage et le module 4.11 les calculs. Ici, on les met à l'épreuve d'un vrai serveur. Une règle guide tout le module : prédire, mesurer, changer une seule chose, mesurer encore.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `question-avant-mesure` | Quelle question pose-t-on au serveur ? | O1 |
| 1 | `mesurer-un-flux` | Mesurer un flux : premier token, tokens suivants, fin | O1 |
| 1 | `harnais-asyncio` | Un harnais avec asyncio | O1 |
| 1 | `harnais-locust` | Le même essai avec Locust | O1 |
| 1 | `boucle-ouverte-fermee` | Boucle ouverte ou fermée : ne pas attendre le serveur | O1 |
| 1 | `client-trop-lent` | Quand c'est le client qui est lent | O1 |
| 2 | `longueurs-reelles` | Des longueurs variées, comme dans la vraie vie | O2 |
| 2 | `arrivees-irregulieres` | Des arrivées irrégulières : rafales et creux | O2 |
| 2 | `debuts-communs` | Les débuts communs qui faussent le cache | O2 |
| 2 | `charge-adverse` | La charge adverse : prompts énormes et réponses sans fin | O2 |
| 2 | `echauffement-et-duree` | L'échauffement, la durée et le nombre d'essais | O2 |
| 3 | `predire-saturation` | Prédire avant de mesurer | O3 |
| 3 | `courbe-de-saturation` | Lire la courbe : le débit plafonne, la latence s'envole | O3 |
| 3 | `goulot-calcul` | Le calcul est saturé : comment le reconnaître | O3 |
| 3 | `goulot-memoire` | La bande passante mémoire est saturée | O3 |
| 3 | `goulot-ordonnancement` | L'ordonnancement sur processeur : le goulot oublié | O3 |
| 3 | `metriques-du-serveur` | Lire les mesures du serveur : file d'attente et cache KV | O3 |
| 4 | `une-variable-reglage` | Changer une seule chose à la fois | O4 |
| 4 | `sequences-paralleles` | Le nombre de séquences en parallèle | O4 |
| 4 | `regler-chunked-prefill` | La taille des morceaux de prefill | O4 |
| 4 | `mesurer-prefix-caching` | Le prefix caching, avec et sans débuts communs | O4 |
| 4 | `cache-quantifie` | Quantifier le cache KV : mémoire gagnée, qualité à vérifier | O4 |
| 4 | `quantifier-le-modele` | Changer la quantification du modèle | O4 |
| 5 | `routage-sous-charge` | Ce que le routage change sous charge | O5 |
| 5 | `cout-du-routeur` | Le routeur a aussi une latence | O5 |
| 5 | `debordement` | Déborder vers un autre modèle quand la file grandit | O5 |
| 5 | `isoler-les-longues` | Séparer les longues requêtes des courtes | O5 |
| 5 | `qualite-apres-routage` | Vérifier la qualité, pas seulement la vitesse | O5 |
| 6 | `comparer-deux-reglages` | Comparer deux réglages : différence et intervalle de confiance | O6 |
| 6 | `bruit-de-la-machine` | Le bruit : chaleur, autres programmes, machine partagée | O6 |
| 6 | `gain-sans-perte-qualite` | Un gain qui ne dégrade pas la qualité | O6 |
| 6 | `pieges-des-benchmarks` | Lire un benchmark publié sans se faire piéger | O6 |
| 6 | `regression-performance` | Empêcher un retour en arrière : seuils et CI | O6 |
| 6 | `rapport-performance` | Le rapport de performance | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| harnais de charge (load testing harness) | B | `harnais-asyncio` |
| open loop, closed loop | A | `boucle-ouverte-fermee` |
| point de saturation (saturation point) | B | `courbe-de-saturation` |
| goulot d'étranglement (bottleneck) | B | `goulot-calcul` |
| warm-up | A | `echauffement-et-duree` |
| chunked prefill | A | `regler-chunked-prefill` |
| prefix caching | A | `mesurer-prefix-caching` |
| baseline | A | `comparer-deux-reglages` |

## Fil rouge et ancrage local

- **Situation** : Un centre d'appels de Tananarive utilise un assistant LLM pour ses conseillers. À 10 h, tout va bien. À 11 h, les réponses mettent 40 secondes. L'équipe a déjà changé cinq réglages en même temps, et personne ne sait lequel a aidé. Tu reprends avec méthode.
- **Personnages** : Mialy, cheffe de plateau ; Hery, administrateur système.
- **Données utilisées** : questions de clients fictives, de longueurs variées, générées avec une graine fixe ; arrivées simulées.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 4.12-ex01 à ex04 | Écrire un harnais de charge | O1 | 2 | non |
| 4.12-ex05 à ex07 | Une charge réaliste | O2 | 2 | non |
| 4.12-ex08 à ex11 | Trouver la saturation et le goulot | O3 | 3 | non |
| 4.12-ex12 à ex15 | Régler le batching et le cache | O4 | 3 | non |
| 4.12-ex16 à ex18 | Router entre modèles | O5 | 2 | non |
| 4.12-ex19 à ex22 | Prouver et rapporter | O6 | 3 | non |
| 4.12-ex23 | Exercice clé : mesurer et optimiser un serveur LLM | O1, O3, O4, O6 | 3 | oui → GRILLE.md (PERF_REPORT.md) |

L'exercice clé est le TP 4.12 du programme. La voie par défaut est un petit modèle servi par llama.cpp sur processeur ; vLLM sur un GPU gratuit est une option. Sur processeur, la saturation arrive très tôt : les paliers à 50 et 100 requêtes servent à observer la file d'attente. Les tests automatiques utilisent un faux serveur dont la capacité est tirée au hasard.

## Épreuve de niveau expert

**Épreuve** : un réglage augmente le débit de 30 % dans ton essai, mais les utilisateurs se plaignent davantage. Trouver ce que l'essai ne mesurait pas, refaire la mesure avec une charge réaliste et décider de garder ou non ce réglage.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Ce que l'essai cachait : longueurs, arrivées, percentiles ou qualité, avec la mesure qui le montre |
| Comparer | Les deux réglages sous charge réaliste et adverse : TTFT et TPOT P95, débit, qualité, intervalles de confiance |
| Choisir | Garder, annuler ou limiter le réglage, avec un seuil surveillé dans la CI |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Essais de charge avec Locust ou asyncio | établie | autonome, en local |
| Batching continu et prefix caching | établie | autonome avec llama.cpp ; vLLM sur GPU gratuit en option |
| Chunked prefill | établie sur les serveurs GPU | calcul et résultats documentés, essai en option |
| Cache KV quantifié | récente, qualité à vérifier | expérience réduite sur un petit modèle |

## Ressources matérielles

- **RAM maximale** : 4 Go pour le serveur et le harnais
- **Téléchargements** : un petit modèle GGUF en deux quantifications, 2 Go environ, une seule fois
- **Temps de calcul le plus long** : une série complète peut durer plus d'une heure sur 4 cœurs, à mesurer à l'étape 2 ; les tests automatiques restent sous 30 secondes
- **Dépendances nouvelles** : locust, httpx ; llama.cpp est déjà installé au module 3.8
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- On charge seulement son propre serveur : envoyer une charge à un service tiers sans accord écrit est une attaque.
- Les charges d'essai n'utilisent jamais de vraies conversations de clients.
- Un serveur d'essai reste sur la machine locale, sans port ouvert sur Internet.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | anglais | dépôt | MIT | Le serveur utilisé par défaut, et ses outils de mesure. |
| [vLLM, la documentation](https://docs.vllm.ai/en/latest/) | anglais | documentation | accès libre | Les réglages de batching et de cache. |
| [Locust](https://docs.locust.io/en/stable/) | anglais | documentation | accès libre | Écrire un essai de charge en Python. |
| [La méthode USE (Brendan Gregg)](https://www.brendangregg.com/usemethod.html) | anglais | article | accès libre | Chercher un goulot sans deviner. |
| [The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) | anglais | article | accès libre | Pourquoi les requêtes les plus lentes comptent. |
| [Google SRE, gérer la surcharge](https://sre.google/sre-book/handling-overload/) | anglais | livre | lecture gratuite en ligne | Que faire au-delà de la saturation. |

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

- TODO(vérifier) : les options du serveur llama.cpp pour les séquences parallèles, le cache et sa quantification, dans la version retenue.
- TODO(vérifier) : la possibilité de lancer vLLM sur les GPU gratuits de Colab et de Kaggle, à la date du cours.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
