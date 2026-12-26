---
id: "5.6"
titre: "Green AI et IA durable"
parcours: "05-securite"
promesse: "Mesurer l'énergie et le carbone d'un modèle, diviser son empreinte par deux et savoir quand il vaut mieux ne rien entraîner."
question_saut: "Tu sais déjà mesurer l'empreinte d'un entraînement, la diviser par deux et dire quelle part de ton chiffre est une estimation ?"
qcm: true
prerequis: ["1.9", "2.5", "2.7", "3.7", "3.8", "3.11", "4.8"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 5.6 — Green AI et IA durable

## Extrait du programme

- **Contenu** : Mesure (FLOPs, kWh, gCO2eq, CodeCarbon, MLPerf Power) ; entraînement et inférence, rapport coût/utilité ; leviers (quantification, distillation, pruning, modèles sparse, MoE) ; quand ne pas entraîner, réutiliser ou fine-tuner ; reporting carbone et réglementation (dont la CSRD européenne) ; arbitrage entre petits et grands modèles
- **Exercice clé** : TP 5.6 : mesurer et réduire l'empreinte d'un entraînement

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Convertir une puissance et une durée en kWh, puis en gCO2eq, en citant le facteur utilisé. | ex01 à ex04, exercice clé (ex22), qcm |
| O2 | Mesurer un entraînement avec CodeCarbon et dire ce qui est mesuré ou estimé. | ex05 à ex08, exercice clé (ex22), qcm |
| O3 | Comparer l'énergie d'un entraînement à celle de l'inférence et la rapporter à l'utilité obtenue. | ex09 à ex11, qcm |
| O4 | Réduire l'empreinte d'un modèle et prouver le gain sans perdre plus de 5 % de qualité. | ex12 à ex15, exercice clé (ex22), qcm |
| O5 | Décider s'il faut entraîner, fine-tuner ou réutiliser, et choisir la taille du modèle. | ex16 à ex18, exercice clé (ex22), qcm |
| O6 | Écrire un rapport carbone qui sépare mesures, estimations et chiffres publiés, et situe la réglementation. | ex19 à ex21, exercice clé (ex22), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Du calcul au carbone | 4 |
| 2 | Mesurer honnêtement | 4 |
| 3 | Entraînement, inférence et utilité | 3 |
| 4 | Réduire l'empreinte | 4 |
| 5 | Choisir avant de calculer | 3 |
| 6 | Rendre compte | 4 |

## Notions, dans l'ordre

Le module 2.5 a enseigné la quantification, le pruning et la distillation ; le module 2.7, l'accélération d'un entraînement ; le module 3.8, l'inférence locale ; le module 3.11, l'attention sparse et MoE ; le module 4.8, le coût et le choix d'un modèle plus petit. Le module 5.2 a introduit la mesure de l'énergie. Ici, on ne réapprend aucune technique : on vérifie, avec une mesure en kWh, si elle économise vraiment quelque chose. Le module ajoute le carbone, le rapport entre coût et utilité, la décision de ne pas entraîner et le rapport à publier.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `puissance-et-energie` | Watts et kilowattheures : ne pas confondre puissance et énergie | O1 |
| 1 | `flops-et-energie` | Les FLOPs : utiles, mais ils ne donnent pas l'énergie | O1 |
| 1 | `kwh-vers-gco2eq` | Du kWh au gCO2eq : le facteur d'émission | O1 |
| 1 | `electricite-du-pays` | La même tâche, deux pays, deux empreintes | O1 |
| 1 | `groupe-electrogene-solaire` | Réseau, groupe électrogène ou solaire : quel facteur prendre ? | O1 |
| 1 | `perimetre-mesure` | Ce qu'on compte : machine, refroidissement, fabrication, eau | O1 |
| 2 | `codecarbon` | CodeCarbon : une première mesure | O2 |
| 2 | `mesure-ou-estimation` | Capteur ou estimation : lire la méthode utilisée | O2 |
| 2 | `codecarbon-hors-ligne` | Mesurer sans connexion, avec le bon pays | O2 |
| 2 | `consommation-au-repos` | Retirer ce que le PC consomme déjà au repos | O2 |
| 2 | `repeter-mesure-energie` | Répéter la mesure et donner son incertitude | O2 |
| 2 | `verifier-au-wattmetre` | Vérifier l'ordre de grandeur : batterie ou wattmètre | O2 |
| 2 | `mlperf-power` | MLPerf Power : comment l'industrie mesure | O2 |
| 3 | `cout-entrainement-complet` | Compter aussi les essais ratés | O3 |
| 3 | `energie-par-reponse` | L'énergie d'une réponse, multipliée par l'usage | O3 |
| 3 | `point-de-bascule` | Le jour où l'inférence dépasse l'entraînement | O3 |
| 3 | `energie-par-tache-reussie` | L'énergie par tâche réussie, pas par requête | O3 |
| 3 | `cout-utilite` | Mettre l'utilité en face du coût | O3 |
| 3 | `effet-rebond` | L'effet rebond : moins cher, donc plus utilisé | O3 |
| 4 | `entrainer-moins-longtemps` | Entraîner moins longtemps : arrêt précoce et données utiles | O4 |
| 4 | `reduire-taille-modele` | Réduire la taille du modèle avant de l'entraîner | O4 |
| 4 | `quantifier-pour-economiser` | Quantifier : un gain à l'inférence, pas toujours à l'entraînement | O4 |
| 4 | `distiller-pour-economiser` | Distiller : compter aussi l'énergie du professeur | O4 |
| 4 | `pruning-gain-reel` | Pruning : des zéros ne suffisent pas à économiser | O4 |
| 4 | `sparse-economie` | Les modèles sparse : calculer moins, si le matériel suit | O4 |
| 4 | `moe-economie` | MoE : moins de calcul par token, toute la mémoire occupée | O4 |
| 4 | `empreinte-divisee-par-deux` | Prouver une division par deux, qualité comprise | O4 |
| 5 | `ne-pas-entrainer` | Ne pas entraîner : la règle simple d'abord | O5 |
| 5 | `reutiliser-modele` | Réutiliser un modèle existant | O5 |
| 5 | `fine-tuner-ou-entrainer` | Fine-tuner plutôt qu'entraîner de zéro | O5 |
| 5 | `petit-ou-grand-modele` | Petit ou grand modèle : le seuil de qualité suffisant | O5 |
| 5 | `courbe-qualite-energie` | Tracer la qualité contre l'énergie | O5 |
| 5 | `frequence-reentrainement` | À quelle fréquence réentraîner ? | O5 |
| 6 | `trois-scopes` | Les trois scopes d'un bilan carbone | O6 |
| 6 | `csrd` | La CSRD : qui doit publier, et quoi | O6 |
| 6 | `csrd-fournisseur-africain` | Fournisseur africain d'un client européen : ce qu'on peut te demander | O6 |
| 6 | `autres-cadres-ia` | Les autres cadres : AI Act et référentiel de l'IA frugale | O6 |
| 6 | `mesures-ou-estimations-publiees` | Chiffres publiés : mesure du fournisseur ou estimation d'un tiers | O6 |
| 6 | `compensation-ecoblanchiment` | Compenser n'est pas réduire : éviter l'écoblanchiment | O6 |
| 6 | `rapport-carbone` | Écrire CARBON_REPORT.md : méthode, chiffres, limites | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| FLOPs | A | `flops-et-energie` |
| kilowattheure (kWh) | B | `puissance-et-energie` |
| gCO2eq | B | `kwh-vers-gco2eq` |
| intensité carbone (carbon intensity) | B | `electricite-du-pays` |
| PUE | A | `perimetre-mesure` |
| CodeCarbon | A | `codecarbon` |
| TDP | A | `mesure-ou-estimation` |
| inférence (inference) | B | `energie-par-reponse` |
| effet rebond (rebound effect) | B | `effet-rebond` |
| pruning | A | `pruning-gain-reel` |
| sparse | A | `sparse-economie` |
| Mixture of Experts (MoE) | A | `moe-economie` |
| scopes 1, 2 et 3 | A | `trois-scopes` |
| CSRD | A | `csrd` |

## Fil rouge et ancrage local

- **Situation** : À Ouagadougou, un bureau d'études prévoit la production de mini-centrales solaires de village. Son modèle est réentraîné chaque nuit, sur un PC alimenté par le réseau, puis par un groupe électrogène pendant les coupures. Un client européen demande l'empreinte carbone du service. Tu dois la mesurer, la diviser par deux et dire si ce réentraînement quotidien sert vraiment.
- **Personnages** : Rasmata, ingénieure en énergie solaire ; Idrissa, développeur ; Salif, gérant, qui doit répondre au client.
- **Données utilisées** : une série de production solaire simulée, créée pour le cours (quelques Mo visés) ; des facteurs d'émission publics, cités avec leur source et leur année.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 5.6-ex01 à ex04 | Du calcul au carbone | O1 | 1 | non |
| 5.6-ex05 à ex08 | Mesurer honnêtement | O2 | 2 | non |
| 5.6-ex09 à ex11 | Entraînement, inférence et utilité | O3 | 2 | non |
| 5.6-ex12 à ex15 | Réduire l'empreinte | O4 | 3 | non |
| 5.6-ex16 à ex18 | Choisir avant de calculer | O5 | 3 | non |
| 5.6-ex19 à ex21 | Rendre compte | O6 | 3 | non |
| 5.6-ex22 | Exercice clé : mesurer et réduire l'empreinte d'un entraînement | O1, O2, O4, O5, O6 | 3 | oui → GRILLE.md (CARBON_REPORT.md) |

L'exercice clé est le TP 5.6 du programme. La mesure avant et la mesure après suivent le même protocole : même PC, même pays, même qualité demandée, mesures répétées. Le bilan tient deux lignes séparées, entraînement et inférence. En effet, quantifier un modèle déjà entraîné réduit l'inférence, pas l'entraînement passé ; et distiller demande de compter le professeur. La division par deux porte sur l'entraînement et doit rester possible sans GPU, par exemple avec un modèle plus petit et un arrêt précoce. Sur beaucoup de PC, CodeCarbon estime la puissance : le rapport le dit et donne aussi la durée. La perte de qualité, inférieure à 5 %, se calcule sur la métrique choisie avant de commencer. Les tests automatiques vérifient les calculs et les fichiers de mesure, pas une valeur exacte en kWh. Le rapport compare ensuite l'ordre de grandeur avec des chiffres publiés par des fournisseurs de modèles, en séparant mesures publiées et estimations de tiers. Critère : l'empreinte est mesurée avant et après, divisée par 2, et l'arbitrage est écrit. Le livrable est `green-ai/`, avec un notebook, `CARBON_REPORT.md` et le code d'optimisation ; le rapport est rédigé en anglais.

## Épreuve de niveau expert

**Épreuve** : un fournisseur propose de remplacer trois petits modèles par un seul grand modèle « plus vert », car il tourne dans un centre de données alimenté en énergie renouvelable. Seuls sa plaquette, ses chiffres annuels et les mesures locales sont disponibles. Dire si l'annonce est comparable, puis recommander une solution.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Les différences de périmètre : énergie ou carbone, électricité achetée ou réellement consommée, fabrication, inférence, compensation |
| Comparer | Les deux solutions ramenées à une tâche réussie, avec une fourchette basse et une fourchette haute |
| Choisir | Une recommandation qui reste valable dans la fourchette, ou l'information précise à demander avant de décider |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Conversion en kWh puis en gCO2eq | établie, dépend du facteur choisi | autonome, à la main puis en Python |
| CodeCarbon | établie, précision variable selon le PC | autonome, en local, avec la méthode de mesure notée |
| MLPerf Power | établie, demande un matériel dédié | lecture critique de résultats publiés |
| Quantification, distillation, pruning | établie, gain d'énergie à vérifier | expérience réduite, dans la suite du module 2.5 |
| Modèles sparse et MoE | établie, coûteuse à grande échelle | version miniature et calcul à la main |
| Empreinte publiée des grands modèles | récente, méthodes encore différentes | lecture critique, sans classement |

## Ressources matérielles

- **RAM maximale** : 4 Go visés, à mesurer à l'étape 2
- **Téléchargements** : CodeCarbon et ses dépendances (taille à mesurer) ; aucun modèle obligatoire, données fournies dans le dépôt
- **Temps de calcul le plus long** : l'entraînement de référence, répété plusieurs fois ; durée visée de quelques minutes par essai, à mesurer à l'étape 2
- **Dépendances nouvelles** : CodeCarbon, sous licence MIT (taille installée à mesurer) ; PyTorch est déjà installé au module 2.2
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un chiffre de carbone sans méthode, sans pays et sans périmètre peut tromper : le rapport donne toujours les trois.
- CodeCarbon peut envoyer des mesures à un service en ligne : le module utilise le mode local et hors ligne, sans compte.
- Aucun achat de matériel n'est demandé. Le wattmètre est facultatif, et on n'ouvre jamais une alimentation électrique.
- L'empreinte se compare à l'utilité : un service de santé utile n'est pas jugé comme une démonstration.
- La réglementation est présentée pour s'orienter, avec sa date ; ce n'est pas un conseil juridique.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Bonnes pratiques pour une IA frugale (ministère de la Transition écologique, AFNOR)](https://www.data.gouv.fr/datasets/bonnes-pratiques-pour-la-mise-en-oeuvre-dune-ia-frugale) | français | fiches pratiques | CC BY 4.0 | Des pratiques concrètes, en français, pour réduire l'empreinte d'un projet. |
| [CodeCarbon, la méthode](https://docs.codecarbon.io/latest/explanation/methodology/) | anglais | documentation | accès libre | Savoir quand le chiffre est mesuré et quand il est estimé. |
| [Intensité carbone de l'électricité (Our World in Data)](https://ourworldindata.org/grapher/carbon-intensity-electricity) | anglais | données | CC BY 4.0 (sauf données de tiers) | Le facteur de chaque pays, avec son année. |
| [MLPerf Power](https://arxiv.org/abs/2410.12032) | anglais | article | CC BY 4.0 | Une méthode commune pour mesurer l'énergie. |
| [L'empreinte carbone de BLOOM](https://arxiv.org/abs/2211.02001) | anglais | article | CC BY-NC-SA 4.0 | Un bilan complet : fabrication, entraînement et usage. À citer, sans en recopier. |
| [L'impact de l'IA à l'échelle de Google](https://arxiv.org/abs/2508.15734) | anglais | article | CC BY 4.0 | Un chiffre publié par un fournisseur, avec son périmètre à discuter. |
| [La CSRD (Commission européenne)](https://finance.ec.europa.eu/financial-markets/company-reporting-and-auditing/company-reporting/corporate-sustainability-reporting_en) | anglais | page officielle | accès libre | Suivre l'état du texte et ses changements. |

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

- La CSRD après la directive (UE) 2026/470 (texte officiel lu le 26 décembre 2026, CELEX 32026L0470) : en vigueur depuis le 18 mars 2026 ; plus de 1 000 salariés en moyenne et plus de 450 millions d'euros de chiffre d'affaires net ; transposition au plus tard le 19 mars 2027 ; pour une entreprise de pays tiers, le seuil passe de 150 à 450 millions d'euros de chiffre d'affaires net dans l'Union. TODO(vérifier) : l'état de la transposition et le calendrier exact au moment d'écrire le cours.
- Règlement délégué (UE) 2026/1563 (ESRS révisées) : en vigueur le 10 novembre 2026, applicable aux exercices commençant le 1er janvier 2027 ou après. Règlement délégué (UE) 2026/1560 (norme volontaire) : en vigueur trois jours après sa publication ; son article 3, le plafond de la chaîne de valeur, s'applique aux exercices commençant le 1er janvier 2027 ou après. Une entreprise de la chaîne de valeur qui ne dépasse pas 1 000 salariés en moyenne a le droit de refuser les informations qui vont au-delà de cette norme (directive 2026/470). TODO(vérifier) : si ce droit couvre un fournisseur établi hors de l'Union.
- Règlement (UE) 2024/1689, annexe XI, section 1 : la documentation d'un modèle d'usage général indique sa consommation d'énergie connue ou estimée. TODO(vérifier) : les exceptions, dont l'open source, et les modifications depuis 2024.
- Le facteur d'émission du Burkina Faso : CodeCarbon donne 562,13 gCO2eq/kWh, étiqueté 2024 (relevé du 26 décembre 2026). Il reprend Our World in Data, qui affiche la même valeur pour 2023 : c'est probablement une donnée de 2023 reportée. TODO(vérifier) : comparer à une source indépendante d'Our World in Data, et trouver un facteur sourcé pour un groupe électrogène et pour le solaire.
- TODO(vérifier) : la méthode de mesure de CodeCarbon sous WSL 2, sur un Mac et sans droits d'administrateur, et la version à épingler.
- TODO(vérifier) : la possibilité de diviser par deux l'empreinte d'un entraînement avec moins de 5 % de perte sur la machine minimale ; dire si ces 5 % sont relatifs ou en points.
- TODO(vérifier) : les chiffres publiés par les fournisseurs de modèles, à relever avec leur date et leur périmètre.
- TODO(vérifier) : la licence de réutilisation des facteurs d'émission intégrés aux exercices.
- TODO(vérifier) : la taille du module (6 chapitres, 40 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
