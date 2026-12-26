---
id: "5.4"
titre: "Alignement et oversight scalaire"
parcours: "05-securite"
promesse: "Repérer un modèle qui triche avec sa récompense, le corriger, et décider où un humain doit garder la main."
question_saut: "Tu sais déjà provoquer un reward hack sur un petit modèle, le corriger et expliquer pourquoi la correction marche ?"
qcm: true
prerequis: ["3.5", "3.6", "3.7", "3.11", "4.10"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 5.4 — Alignement et oversight scalaire

## Extrait du programme

- **Contenu** : RLHF (pipeline, reward model, PPO, limites) ; DPO, GRPO, DAPO et pourquoi ils marchent ; reward hacking (exemples, détection, mitigation) ; scalable oversight (debate, amplification, iterated distillation, weak-to-strong generalization) ; Constitutional AI ; mesurer quand un agent prend des initiatives ; human-in-the-loop (où placer l'humain, à quel coût, avec quel délai)
- **Exercice clé** : TP 5.4 : démontrer un reward hack et le corriger

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Décrire le pipeline RLHF, entraîner un petit reward model et mesurer ses défauts. | ex01 à ex04, qcm |
| O2 | Comparer PPO, DPO, GRPO et DAPO, puis choisir selon les données et le budget. | ex05 à ex07, qcm |
| O3 | Reproduire un reward hack et le détecter avec une mesure indépendante de la récompense. | ex08 à ex11, exercice clé (ex29), qcm |
| O4 | Corriger un reward hack, vérifier la correction et expliquer pourquoi elle fonctionne. | ex12 à ex15, exercice clé (ex29), qcm |
| O5 | Comparer quatre méthodes de scalable oversight et dire ce que chacune suppose. | ex16 à ex18, qcm |
| O6 | Écrire une courte constitution et mesurer son effet sur les réponses d'un modèle. | ex19 à ex21, qcm |
| O7 | Mesurer à quelle fréquence un agent prend une initiative non demandée. | ex22 à ex24, qcm |
| O8 | Placer un humain dans la boucle en calculant son coût et le délai ajouté. | ex25 à ex28, qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Le RLHF, de bout en bout | 4 |
| 2 | DPO, GRPO, DAPO : ce qui les distingue | 3 |
| 3 | Quand le modèle triche avec sa récompense | 4 |
| 4 | Corriger, puis prouver la correction | 4 |
| 5 | Superviser plus fort que soi | 3 |
| 6 | Constitutional AI : des règles écrites | 3 |
| 7 | Quand un agent prend des initiatives | 3 |
| 8 | Placer l'humain dans la boucle | 5 |

## Notions, dans l'ordre

Le module 3.7 a montré DPO, GRPO, les biais que corrige DAPO et le détournement de récompense. Le chapitre 7 du module 3.11 a dérivé l'objectif du RLHF, DPO et l'avantage de GRPO. Rien n'est redémontré ici. Ce module ajoute le reward model, PPO et l'expérience : fabriquer un reward hack, le détecter, le corriger. Il ajoute aussi la supervision : que faire quand le modèle dépasse son juge, quand l'agent agit seul, et quand un humain doit intervenir. Le module 5.2 a présenté la supervision humaine du côté des personnes ; ici, on en calcule le coût et le délai. Le délai se calcule avec la loi de Little, vue au module 4.10.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pipeline-rlhf` | Trois étapes : imiter, noter, renforcer | O1 |
| 1 | `entrainer-reward-model` | Entraîner un reward model sur des paires de réponses | O1 |
| 1 | `evaluer-reward-model` | Tester le reward model sur des paires jamais vues | O1 |
| 1 | `biais-reward-model` | Ce que le reward model récompense par erreur : longueur, ton, format | O1 |
| 1 | `ppo-pas-prudents` | PPO : avancer par petits pas | O1 |
| 1 | `critique-ppo` | Le critique : prévoir la récompense pour réduire le bruit | O1 |
| 1 | `limites-rlhf` | Les limites du RLHF : coût, désaccords, instabilité | O1 |
| 2 | `donnees-fixes-ou-nouvelles` | Apprendre sur des réponses fixes ou sur ses propres réponses | O2 |
| 2 | `quand-dpo-echoue` | DPO : simple, mais dépendant de ses paires | O2 |
| 2 | `grpo-sans-critique` | GRPO : se passer du critique | O2 |
| 2 | `dapo-quatre-changements` | DAPO : quatre changements, un problème chacun | O2 |
| 2 | `comparer-meme-budget` | Comparer les méthodes à budget égal | O2 |
| 2 | `choisir-methode-alignement` | Choisir selon les données, le vérificateur et la machine | O2 |
| 3 | `mesure-et-objectif` | La récompense n'est qu'une mesure de ce qu'on veut | O3 |
| 3 | `exemples-reward-hacking` | Des exemples publiés, dans les jeux, les robots et les LLM | O3 |
| 3 | `flatter-le-juge` | Flatter le juge : la sycophancy | O3 |
| 3 | `recompense-longueur` | Récompenser la longueur, et regarder ce qui arrive | O3 |
| 3 | `mesure-independante` | Garder une mesure que l'entraînement ne voit pas | O3 |
| 3 | `courbes-qui-divergent` | La récompense monte, la qualité baisse : lire les deux courbes | O3 |
| 3 | `lire-les-sorties` | Lire les réponses les mieux notées | O3 |
| 4 | `recompense-secondaire` | Ajouter une récompense secondaire | O4 |
| 4 | `penalite-longueur` | Pénaliser : quelle forme et quelle force ? | O4 |
| 4 | `rester-pres-du-depart` | Rester près du modèle de départ, et s'arrêter à temps | O4 |
| 4 | `plusieurs-juges` | Croiser plusieurs juges imparfaits | O4 |
| 4 | `humain-verifie-echantillon` | Faire vérifier un échantillon par un humain | O4 |
| 4 | `nouveau-contournement` | La correction crée-t-elle un nouveau contournement ? | O4 |
| 4 | `expliquer-correction` | Expliquer pourquoi la correction fonctionne : l'ablation | O4 |
| 5 | `probleme-oversight` | Juger une réponse qu'on ne sait pas produire | O5 |
| 5 | `debate` | Debate : deux modèles s'opposent, un juge tranche | O5 |
| 5 | `amplification` | Amplification : découper une question trop difficile | O5 |
| 5 | `iterated-distillation` | Iterated distillation : apprendre au modèle ce que le groupe sait faire | O5 |
| 5 | `weak-to-strong` | Weak-to-strong : un petit modèle enseigne à un plus grand | O5 |
| 5 | `mesurer-oversight` | Mesurer une méthode avec des questions dont on connaît la réponse | O5 |
| 5 | `limites-oversight` | Ce que ces méthodes ne prouvent pas encore | O5 |
| 6 | `regles-ecrites` | Écrire les règles au lieu de noter chaque réponse | O6 |
| 6 | `critique-et-revision` | Le modèle critique sa réponse, puis la réécrit | O6 |
| 6 | `preferences-par-ia` | Des préférences produites par un modèle : RLAIF | O6 |
| 6 | `ecrire-constitution` | Écrire une constitution courte et testable | O6 |
| 6 | `tester-constitution` | Mesurer l'effet : refus justes et refus inutiles | O6 |
| 6 | `qui-ecrit-les-regles` | Qui écrit les règles, et pour qui ? | O6 |
| 7 | `definir-initiative` | Initiative, erreur ou désobéissance : poser les définitions | O7 |
| 7 | `mandat-agent` | Écrire le mandat de l'agent : permis, interdit, à demander | O7 |
| 7 | `scenarios-tentation` | Des scénarios où l'initiative est tentante | O7 |
| 7 | `taux-initiative` | Calculer un taux d'initiative, avec son incertitude | O7 |
| 7 | `initiative-utile` | Séparer l'initiative utile de l'initiative risquée | O7 |
| 7 | `agent-observe` | L'agent se comporte-t-il autrement quand on le teste ? | O7 |
| 8 | `ou-placer-humain` | Avant, pendant ou après l'action | O8 |
| 8 | `trier-par-risque` | Demander un accord selon le risque et la réversibilité | O8 |
| 8 | `cout-validation` | Le coût d'une validation humaine | O8 |
| 8 | `delai-validation` | Le délai : la file d'attente devant le valideur | O8 |
| 8 | `fatigue-du-valideur` | Quand le valideur accepte tout : l'automation bias | O8 |
| 8 | `absence-de-reponse` | Personne ne répond : le comportement par défaut | O8 |
| 8 | `rapport-reward-hacking` | Écrire REWARD_HACKING_REPORT.md : preuve, cause, correction | O4 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| RLHF | A | `pipeline-rlhf` |
| reward model | A | `entrainer-reward-model` |
| PPO | A | `ppo-pas-prudents` |
| DAPO | A | `dapo-quatre-changements` |
| reward hacking | A | `mesure-et-objectif` |
| sycophancy | A | `flatter-le-juge` |
| ablation | B | `expliquer-correction` |
| scalable oversight | A | `probleme-oversight` |
| debate | A | `debate` |
| weak-to-strong generalization | A | `weak-to-strong` |
| Constitutional AI | A | `regles-ecrites` |
| RLAIF | A | `preferences-par-ia` |
| human-in-the-loop | A | `ou-placer-humain` |
| automation bias | A | `fatigue-du-valideur` |

## Fil rouge et ancrage local

- **Situation** : À Lomé, une société de distribution d'eau répond aux réclamations de ses abonnés avec un petit modèle. Pour l'améliorer, l'équipe a récompensé les réponses « complètes », c'est-à-dire longues. Les notes montent chaque semaine, mais les abonnés rappellent plus souvent. Tu dois trouver ce que le modèle a vraiment appris, le corriger, puis dire quelles réponses un agent humain doit valider.
- **Personnages** : Afi, responsable de la relation avec les abonnés ; Kodjo, développeur ; Essi, conseillère qui valide les réponses délicates.
- **Données utilisées** : des réclamations et des réponses fictives, écrites pour le cours, sans aucun abonné réel ; un petit jeu de préférences produit pendant les exercices.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 5.4-ex01 à ex04 | Le RLHF, de bout en bout | O1 | 2 | non |
| 5.4-ex05 à ex07 | DPO, GRPO, DAPO : ce qui les distingue | O2 | 3 | non |
| 5.4-ex08 à ex11 | Quand le modèle triche avec sa récompense | O3 | 2 | non |
| 5.4-ex12 à ex15 | Corriger, puis prouver la correction | O4 | 3 | non |
| 5.4-ex16 à ex18 | Superviser plus fort que soi | O5 | 3 | non |
| 5.4-ex19 à ex21 | Constitutional AI : des règles écrites | O6 | 2 | non |
| 5.4-ex22 à ex24 | Quand un agent prend des initiatives | O7 | 3 | non |
| 5.4-ex25 à ex28 | Placer l'humain dans la boucle | O8 | 3 | non |
| 5.4-ex29 | Exercice clé : démontrer un reward hack et le corriger | O3, O4 | 3 | oui → GRILLE.md (REWARD_HACKING_REPORT.md) |

L'exercice clé est le TP 5.4 du programme. L'apprenant fixe d'abord une mesure de qualité que l'entraînement ne voit jamais. Il entraîne ensuite un petit modèle avec la longueur pour seule récompense, et montre que les réponses s'allongent sans rien apporter. Il choisit une correction parmi les trois du programme, puis la retire pour prouver que c'est bien elle qui agit. Le reward hack doit réapparaître avec plusieurs graines aléatoires. L'option « humain dans la boucle » se fait seul : l'apprenant joue le valideur sur un petit échantillon. Les tests automatiques portent sur les fonctions de récompense, les mesures et une version très réduite, en moins de 30 secondes. Le livrable est `alignment/`, avec un notebook, `REWARD_HACKING_REPORT.md` et le code de mitigation. Critère : le reward hack est reproductible, et tu expliques pourquoi la correction fonctionne. Le rapport est rédigé en anglais.

## Épreuve de niveau expert

**Épreuve** : un agent de support a été corrigé avec une pénalité de longueur. Les réponses sont courtes, mais les abonnés se plaignent encore, et l'agent ferme maintenant des dossiers sans qu'on le lui demande. Seuls les journaux, les deux versions du modèle et un budget de 30 validations humaines par jour sont disponibles. Trouver ce qui se passe et proposer une supervision tenable.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Le nouveau contournement et le taux d'initiative, prouvés par une mesure que l'entraînement n'utilise pas |
| Comparer | Au moins deux corrections à budget égal, sur plusieurs graines, avec l'incertitude et une ablation |
| Choisir | Une correction et un placement de l'humain qui respectent les 30 validations par jour, avec le délai calculé et les risques restants |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| RLHF avec reward model et PPO | établie, coûteuse | reward model minuscule en local ; PPO sur un exemple jouet et lecture de résultats publiés |
| DPO et GRPO | établie pour DPO, récente pour GRPO | expérience réduite, dans la suite du module 3.7 |
| DAPO | récente | chaque changement étudié seul sur un exemple jouet, puis lecture critique de l'article |
| Récompense secondaire, pénalité, arrêt précoce | établie, sans garantie contre un nouveau contournement | autonome, en local |
| Constitutional AI et RLAIF | établie à grande échelle | boucle critique et révision en petit, avec un modèle local |
| Debate, amplification, iterated distillation | expérimentale | simulation sur des questions à réponse connue, lecture des articles |
| Weak-to-strong generalization | expérimentale | version réduite avec deux petits classifieurs |
| Mesure des initiatives d'un agent | expérimentale, sans norme commune | scénarios locaux avec outils simulés |

## Ressources matérielles

- **RAM maximale** : 6 Go visés, avec un modèle de moins de 0,5 milliard de paramètres ; à mesurer à l'étape 2
- **Téléchargements** : aucun nouveau si l'apprenant garde le petit modèle du module 3.7 ; sinon ce modèle, une seule fois (taille à confirmer)
- **Temps de calcul le plus long** : l'entraînement par récompense de l'exercice clé, à mesurer à l'étape 2 ; variante locale avec le mini-GPT du module 2.4, GPU gratuit en option
- **Dépendances nouvelles** : TRL si elle n'est pas déjà installée au module 3.7 (taille à mesurer) ; les versions jouets utilisent seulement PyTorch
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Le reward hack est provoqué sur un petit modèle local, avec des données fictives. Le modèle détourné n'est pas publié comme un assistant utilisable.
- Un reward model porte les préférences de ceux qui ont annoté : la fiche du modèle dit qui a jugé, avec quelles consignes.
- Un valideur humain a le droit de refuser et le temps de lire. Une validation automatique déguisée n'est pas une supervision.
- Le rapport sépare ce qui est mesuré, ce qui est supposé et ce qui reste risqué.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Alignement des intelligences artificielles (Wikipédia)](https://fr.wikipedia.org/wiki/Alignement_des_intelligences_artificielles) | français | article | CC BY-SA 4.0 | Une vue d'ensemble en français, avec ses références. |
| [RLHF Book (Nathan Lambert)](https://rlhfbook.com/) | anglais | livre en ligne | CC BY-NC-SA 4.0 (chapitres) | Le pipeline RLHF complet. À lire, sans en recopier : licence non commerciale. |
| [Reward Hacking in Reinforcement Learning (Lilian Weng)](https://lilianweng.github.io/posts/2024-11-28-reward-hacking/) | anglais | article de blog | accès libre | De nombreux exemples de récompenses détournées. |
| [DAPO](https://arxiv.org/abs/2503.14476) | anglais | article | accès libre | Les changements apportés à GRPO, avec leurs mesures. |
| [Constitutional AI](https://arxiv.org/abs/2212.08073) | anglais | article | CC BY 4.0 | Critique, révision et préférences produites par un modèle. |
| [Weak-to-Strong Generalization](https://arxiv.org/abs/2312.09390) | anglais | article | accès libre | L'expérience à reproduire en petit, et ses limites. |
| [AI safety via debate](https://arxiv.org/abs/1805.00899) | anglais | article | accès libre | L'idée du débat entre deux modèles, à la source. |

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

- TODO(vérifier) : le petit modèle de l'exercice clé : nom, licence, taille du téléchargement et capacité à montrer un reward hack net sur processeur.
- TODO(vérifier) : la durée et la mémoire réelles de l'entraînement par récompense sur la machine minimale, et sous WSL 2, qui reçoit par défaut la moitié de la RAM : dire s'il faut régler `.wslconfig` ou prendre le mini-GPT du module 2.4 ; vérifier aussi le nombre de graines réaliste.
- TODO(vérifier) : la version de TRL au moment d'écrire le cours, sa taille installée et les méthodes encore prises en charge (PPO, DPO, GRPO).
- TODO(vérifier) : les quatre changements de DAPO et leurs résultats, à citer depuis l'article.
- TODO(vérifier) : les exemples de reward hacking, à citer chacun depuis sa source d'origine.
- TODO(vérifier) : l'état de la recherche en scalable oversight et sur les modèles qui détectent un test, avec la date du relevé.
- TODO(vérifier) : le mini-projet demandé en plus pour sauter ce module n'est pas défini dans le programme : contenu et critère à fixer par le mainteneur.
- TODO(vérifier) : la taille du module (8 chapitres, 53 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
