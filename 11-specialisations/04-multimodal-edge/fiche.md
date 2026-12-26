---
id: "D"
titre: "Multimodal et edge"
parcours: "11-specialisations"
promesse: "Construire un assistant qui voit, écoute et répond sur un petit appareil, sans connexion, et mesurer l'énergie de chaque réponse."
question_saut: "Tu sais déjà faire tenir un modèle vision-langage et la voix dans une mémoire limitée, et chiffrer l'énergie d'une réponse ?"
qcm: false
prerequis: ["2.5", "3.8", "3.10", "3.12", "4.3"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module D — Multimodal et edge

## Extrait du programme

- **Contenu** : Modèles vision-langage, vidéo, audio en streaming, 3D, world models, quantification pour l'edge, mobile, Raspberry Pi, Jetson
- **Exercice clé** : Assistant multimodal embarqué sur mobile ou edge, avec benchmark énergétique

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Écrire le budget d'un appareil (mémoire, latence, énergie) et choisir une cible réelle ou émulée. | ex01 à ex03, exercice clé (ex37) |
| O2 | Reproduire en petit un résultat multimodal publié et améliorer une baseline sur un jeu de test local. | ex04 à ex07, GRILLE.md (note de reproduction) |
| O3 | Réduire le coût d'un petit modèle vision-langage en mesurant l'effet sur les réponses. | ex08 à ex11, exercice clé (ex37) |
| O4 | Traiter une vidéo en flux avec une mémoire de taille fixe. | ex12 à ex14 |
| O5 | Construire une chaîne vocale en streaming qui respecte un budget de latence. | ex15 à ex18, exercice clé (ex37) |
| O6 | Mesurer le coût d'une scène 3D et tester un petit world model, en disant ce qui est utile sur un appareil. | ex19 à ex21 |
| O7 | Quantifier chaque composant d'un système multimodal selon sa sensibilité. | ex22 à ex25, exercice clé (ex37) |
| O8 | Exporter un modèle vers un moteur embarqué et vérifier qu'il donne les mêmes résultats. | ex26 à ex29, exercice clé (ex37) |
| O9 | Mesurer ou estimer l'énergie par tâche, avec son incertitude, et choisir un compromis. | ex30 à ex33, exercice clé (ex37), GRILLE.md (benchmark énergétique) |
| O10 | Livrer un assistant embarqué robuste, préparer une contribution et défendre ses choix. | ex34 à ex36, exercice clé (ex37), GRILLE.md |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Choisir la cible et son budget | 3 |
| 2 | Papiers et benchmarks | 4 |
| 3 | Un modèle vision-langage compact | 4 |
| 4 | La vidéo en flux | 3 |
| 5 | La voix en streaming sur l'appareil | 4 |
| 6 | 3D et world models à petite échelle | 3 |
| 7 | Quantifier pour l'edge | 4 |
| 8 | Moteurs et appareils | 4 |
| 9 | L'énergie | 4 |
| 10 | L'assistant, la contribution, la défense | 4 |

## Notions, dans l'ordre

Le module 2.5 a donné la quantification, l'export ONNX et les formats mobiles. Le module 3.8 a présenté les petits appareils et l'IA locale. Le module 3.10 a construit un assistant vocal et introduit les modèles vision-langage. Le module 3.12 traite le multimodal avancé : vision-langage, vidéo, audio, 3D et world models. Ce track ne réexplique pas ces modèles. Il les fait tenir ensemble dans un appareil limité : moins de tokens, moins de bits, moins de réveils, moins de joules.

**Ordre conseillé** : ce track s'ouvre après l'étape 4, et ses cinq prérequis viennent des étapes 2, 3 et 4. Le module 4.3 sert à lancer le conteneur plafonné. L'étape 5 n'est pas nécessaire pour le commencer. Le module 5.6 traite aussi la mesure de l'énergie, pour un entraînement et son carbone. Le chapitre 9 en reprend cinq bases, car 5.6 n'est pas un prérequis, et les applique à un appareil sur batterie. Si tu as déjà fait 5.6, passe-les vite.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `budget-de-l-appareil` | Le budget d'un appareil : mémoire, latence, énergie, stockage | O1 |
| 1 | `processeurs-embarques` | CPU, GPU, NPU : qui calcule dans un petit appareil | O1 |
| 1 | `fiche-du-constructeur` | Lire une fiche technique sans se faire piéger par les TOPS | O1 |
| 1 | `limiter-son-pc` | Limiter son PC pour imiter un petit appareil | O1 |
| 1 | `emulateur` | L'émulateur : ce qu'il vérifie, ce qu'il ne mesure pas | O1 |
| 1 | `arm-et-x86` | ARM et x86 : même modèle, vitesses différentes | O1 |
| 2 | `carte-papiers-multimodal` | La carte des papiers : vision, audio, 3D, appareils | O2 |
| 2 | `lire-papier-multimodal` | Lire un papier multimodal : données, taille, protocole | O2 |
| 2 | `benchmarks-multimodaux` | MMMU, Video-MME : ce que ces scores mesurent | O2 |
| 2 | `reponse-sans-image` | Répondre sans regarder l'image : le piège des benchmarks | O2 |
| 2 | `jeu-de-test-local` | Construire un petit jeu de test proche du terrain | O2 |
| 2 | `reproduire-en-reduit` | Reproduire un résultat avec un petit modèle | O2 |
| 2 | `baseline-a-battre` | La baseline à battre : simple, mesurée, sur la même machine | O2 |
| 3 | `ou-part-le-temps` | Où part le temps : encodeur, projection, génération | O3 |
| 3 | `image-en-memoire` | Garder l'image déjà lue pour la question suivante | O3 |
| 3 | `recadrer-avant-de-lire` | Recadrer la zone utile avant de lancer le modèle | O3 |
| 3 | `reduire-tokens-visuels` | Garder les tokens visuels qui comptent | O3 |
| 3 | `objets-inventes` | Compter les objets inventés après chaque réduction | O3 |
| 3 | `verifier-par-un-outil` | Vérifier la réponse avec un outil plus simple : OCR, détecteur, code-barres | O3 |
| 3 | `adapter-petit-modele` | Adapter un petit modèle à une tâche, ou s'en passer | O3 |
| 4 | `flux-continu` | Une vidéo sans fin : traiter au fil de l'eau | O4 |
| 4 | `detecter-un-changement` | Ne réveiller le modèle que si l'image change | O4 |
| 4 | `images-cles` | Choisir les images clés | O4 |
| 4 | `memoire-de-la-video` | Garder une mémoire courte de ce qui s'est passé | O4 |
| 4 | `evenement-en-direct` | Repérer un événement en direct, sans connaître la suite | O4 |
| 4 | `retard-de-detection` | Évaluer un flux : événements manqués, fausses alertes, retard | O4 |
| 5 | `budget-voix-appareil` | Le budget de latence vocal sur un processeur lent | O5 |
| 5 | `tampon-audio` | Le tampon audio : trop court il coupe, trop long il retarde | O5 |
| 5 | `vad-toujours-actif` | Un détecteur de voix toujours actif : combien coûte-t-il ? | O5 |
| 5 | `transcription-compacte` | Choisir un modèle de transcription compact, selon la langue et l'accent | O5 |
| 5 | `mot-de-reveil` | Le mot de réveil : un tout petit modèle toujours actif | O5 |
| 5 | `bruit-du-terrain` | Vent, animaux, moteur : garder une voix lisible sur le terrain | O5 |
| 5 | `voix-legere` | Une voix de synthèse légère, ou des phrases enregistrées | O5 |
| 5 | `priorite-a-la-voix` | Voix et LLM se disputent le processeur : donner la priorité | O5 |
| 6 | `profondeur-d-une-photo` | Estimer la profondeur depuis une seule photo | O6 |
| 6 | `cout-d-une-scene` | Ce que coûte une scène 3D : mémoire, stockage, affichage | O6 |
| 6 | `alleger-une-scene` | Alléger une scène de Gaussian splatting pour l'afficher | O6 |
| 6 | `mesurer-en-3d` | Mesurer un objet : l'échelle manque toujours | O6 |
| 6 | `etat-compact` | Un world model compact : réduire l'état, garder l'essentiel | O6 |
| 6 | `horizon-de-prediction` | Jusqu'où prévoir avant que l'erreur s'accumule | O6 |
| 6 | `calculer-la-surprise` | Prévoir la suite pour ne calculer que ce qui surprend | O6 |
| 6 | `utile-sur-un-appareil` | Ce qui est utile sur un appareil aujourd'hui, et ce qui ne l'est pas | O6 |
| 7 | `entiers-sur-appareil` | Pourquoi beaucoup de petits processeurs préfèrent les entiers | O7 |
| 7 | `statique-ou-dynamique` | Quantification statique ou dynamique | O7 |
| 7 | `par-canal` | Une échelle par canal plutôt qu'une pour tout | O7 |
| 7 | `calibrer-image-et-son` | Calibrer avec des images et des sons du terrain | O7 |
| 7 | `sensibilite-par-composant` | Encodeur, projection, LLM : quantifier chacun à son niveau | O7 |
| 7 | `rattraper-avec-qat` | Rattraper la perte avec un entraînement qui simule l'arrondi | O7 |
| 7 | `operateurs-manquants` | L'opérateur que l'appareil ne sait pas faire | O7 |
| 8 | `choisir-moteur-embarque` | ONNX Runtime, LiteRT, ExecuTorch, llama.cpp : lequel choisir | O8 |
| 8 | `exporter-un-modele` | Exporter : formes fixes, formes variables | O8 |
| 8 | `ecarts-de-conversion` | Trouver où le modèle converti s'écarte de l'original | O8 |
| 8 | `delegues` | Confier une partie du calcul à une puce : les délégués | O8 |
| 8 | `application-mobile` | Le modèle dans une application mobile | O8 |
| 8 | `raspberry-pi-en-detail` | Raspberry Pi : mémoire, stockage, chaleur | O8 |
| 8 | `jetson` | Jetson : un petit GPU embarqué, lu à travers des mesures publiées | O8 |
| 9 | `watts-et-joules` | Watts et joules : la puissance et l'énergie | O9 |
| 9 | `compteur-ou-estimation` | Compteur matériel ou estimation : savoir ce que l'on lit | O9 |
| 9 | `energie-au-repos` | Retirer la consommation au repos | O9 |
| 9 | `energie-par-tache` | L'énergie par tâche réussie | O9 |
| 9 | `chaleur-et-ralentissement` | Quand l'appareil chauffe et ralentit | O9 |
| 9 | `cascade-econome` | Un petit modèle d'abord, le grand seulement si besoin | O9 |
| 9 | `compromis-energie-qualite` | Qualité, latence, énergie : tracer le compromis | O9 |
| 9 | `autonomie` | Combien de réponses avec une charge de batterie ? | O9 |
| 10 | `charger-a-tour-de-role` | Charger les modèles à tour de rôle dans peu de mémoire | O10 |
| 10 | `panne-d-un-sens` | Plus de caméra ou plus de micro : continuer quand même | O10 |
| 10 | `donnees-sur-l-appareil` | Garder photos et voix sur l'appareil, puis les effacer | O10 |
| 10 | `modele-mis-a-jour` | Mettre à jour le modèle, vérifier, revenir en arrière | O10 |
| 10 | `contribuer-edge` | Contribuer : mesure, exemple ou correctif | O10 |
| 10 | `benchmark-publiable` | Publier un benchmark énergétique que l'on peut refaire | O10 |
| 10 | `defendre-embarque` | Défendre un choix quand l'appareil change | O10 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| edge | A | `budget-de-l-appareil` |
| NPU (neural processing unit) | A | `processeurs-embarques` |
| benchmark | A | `benchmarks-multimodaux` |
| baseline | A | `baseline-a-battre` |
| tokens visuels (visual tokens) | B | `reduire-tokens-visuels` |
| keyframe (image clé) | A | `images-cles` |
| voice activity detection (VAD) | A | `vad-toujours-actif` |
| wake word | A | `mot-de-reveil` |
| Gaussian splatting | A | `alleger-une-scene` |
| world model | A | `etat-compact` |
| runtime | A | `choisir-moteur-embarque` |
| delegate (délégué) | A | `delegues` |
| thermal throttling | A | `chaleur-et-ralentissement` |
| énergie par tâche (energy per task) | B | `energie-par-tache` |

## Fil rouge et ancrage local

- **Situation** : À Ngaoundéré, un service d'élevage envoie ses agents visiter des troupeaux de bovins, loin du réseau. Sur place, ils ont les mains prises et peu de batterie. Ils veulent montrer un animal ou une étiquette de médicament, puis poser une question à voix haute. Ils attendent une réponse sourcée, ou un « je ne sais pas ». L'assistant aide à remplir le registre et à retrouver une fiche ; il ne pose jamais de diagnostic à la place du vétérinaire.
- **Personnages** : Hamidou, agent d'élevage ; Clarisse, vétérinaire et responsable des fiches ; Bouba, technicien, qui n'a qu'un PC et un vieux téléphone.
- **Données utilisées** : photos et courtes vidéos de bovins et d'étiquettes sous licence ouverte, ou images fabriquées pour le cours ; questions enregistrées en français par des volontaires qui ont donné leur accord ; fiches pratiques fictives. Sources, tailles et licences à confirmer avant le cours.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| D-ex01 à ex03 | Choisir la cible et son budget | O1 | 2 | non |
| D-ex04 à ex07 | Papiers et benchmarks | O2 | 3 | oui → GRILLE.md (note de reproduction) |
| D-ex08 à ex11 | Un modèle vision-langage compact | O3 | 3 | non |
| D-ex12 à ex14 | La vidéo en flux | O4 | 3 | non |
| D-ex15 à ex18 | La voix en streaming sur l'appareil | O5 | 3 | non |
| D-ex19 à ex21 | 3D et world models à petite échelle | O6 | 3 | non |
| D-ex22 à ex25 | Quantifier pour l'edge | O7 | 3 | non |
| D-ex26 à ex29 | Moteurs et appareils | O8 | 3 | non |
| D-ex30 à ex33 | L'énergie | O9 | 3 | oui → GRILLE.md (benchmark énergétique) |
| D-ex34 à ex36 | L'assistant, la contribution, la défense | O10 | 3 | oui → GRILLE.md (contribution) |
| D-ex37 | Exercice clé : un assistant multimodal embarqué, avec benchmark énergétique | O1, O3, O5, O7, O8, O9, O10 | 3 | oui → GRILLE.md (démo, benchmark énergétique, oral) |

L'exercice clé (ex37) est le projet de spécialisation du programme. Il est validé comme un projet d'étape : tests et contrôles de qualité, puis note de l'agent correcteur d'au moins 14/20. Un examen oral avec l'IA, réussi à 70 %, termine la validation. Le rapport est rédigé en anglais et l'oral se passe en anglais, comme aux étapes 5 et 6.

**La cible par défaut est le PC.** Aucun téléphone, Raspberry Pi, Jetson ou wattmètre n'est exigé, et aucun point ne dépend du matériel. Trois voies donnent accès à la même note :

1. **PC limité (par défaut)** : l'assistant tourne dans un conteneur dont la mémoire et le nombre de cœurs sont plafonnés, pour imiter un petit appareil. Les limites choisies sont écrites dans le rapport.
2. **Émulateur Android (option)** : il vérifie que l'application fonctionne. Il ne mesure ni la vitesse ni l'énergie d'un vrai téléphone. Google indique 16 Go de RAM au minimum pour une expérience optimale (page lue le 26 décembre 2026) : cette voie n'est donc pas celle d'un PC de 8 Go.
3. **Appareil déjà possédé (option)** : téléphone, Raspberry Pi ou Jetson. Personne n'est invité à en acheter un.

Dans les trois cas, le rapport choisit un appareil cible précis. Il calcule à la main, d'après sa fiche technique, la mémoire, la latence et l'énergie attendues. Il compare ce calcul aux mesures faites sur PC, donne une fourchette et dit ce qui reste à vérifier sur le vrai appareil.

**Ce que l'assistant doit faire** : recevoir une image et une question parlée, puis répondre à voix haute sans connexion. Il cite la fiche utilisée et refuse une question hors sujet. Il continue si la caméra ou le micro manque. Les modèles sont chargés à tour de rôle pour tenir dans la mémoire fixée.

**Le benchmark énergétique** compare au moins trois configurations sur les mêmes tâches : qualité, latence P50 et P95, pic de mémoire et énergie par tâche réussie. L'énergie est lue sur un compteur matériel quand le PC en expose un ; sinon elle est estimée. La mesure se lance depuis le système hôte, pas dans le conteneur : Docker y masque le compteur RAPL. Sous WSL ou dans une machine virtuelle, la valeur est le plus souvent une estimation. Le rapport écrit « mesuré » ou « estimé » à côté de chaque valeur, retire la consommation au repos et répète les essais. Une estimation permet de comparer des configurations sur une même machine ; elle ne prédit pas la batterie d'un téléphone.

**Papiers à lire** (une note d'une page chacun, dont un reproduit en petit) :

- [LLaVA](https://arxiv.org/abs/2304.08485), [SmolVLM](https://arxiv.org/abs/2504.05299) et [FastV](https://arxiv.org/abs/2403.06764) pour les modèles vision-langage et leurs tokens ;
- [Whisper](https://arxiv.org/abs/2212.04356) et [Moshi](https://arxiv.org/abs/2410.00037) pour la voix ;
- [3D Gaussian Splatting](https://arxiv.org/abs/2308.04079) et [World Models](https://arxiv.org/abs/1803.10122) pour la 3D et la simulation ;
- [la quantification en entiers](https://arxiv.org/abs/2004.09602) et [MobileLLM](https://arxiv.org/abs/2402.14905) pour les appareils.

**Benchmarks à battre** : la référence est toujours une baseline mesurée sur la même machine. Chaque comparaison donne ses intervalles de confiance et un test de significativité, comme dans tout projet d'étape.

- Énergie par tâche réussie : faire mieux que la chaîne de départ fournie, sans perdre plus de qualité que le seuil écrit d'avance.
- [POPE](https://arxiv.org/abs/2305.10355), sur un sous-ensemble : réduire les objets inventés par le petit modèle par rapport à son réglage de départ.
- [MLPerf Tiny](https://arxiv.org/abs/2106.07597) : lire son protocole et en reprendre les règles utiles. Ses scores et ceux publiés pour Jetson servent de comparaison critique, jamais de seuil de validation.

**Contribution open source** : une mesure rejouable, un exemple, une traduction de documentation ou un correctif public pour un moteur embarqué ou un modèle ouvert. Elle est obligatoire et documentée. Son acceptation par les mainteneurs n'est jamais exigée.

Les tests automatiques utilisent de petits fichiers et des modèles miniatures, pour rester sous 30 secondes et 1 Go de RAM. La 3D et les world models se pratiquent sur une scène déjà calculée et sur un monde jouet : l'entraînement complet d'une scène n'est pas demandé.

## Épreuve de niveau expert

**Épreuve** : l'assistant répond bien au bureau. Sur le terrain, Hamidou signale des réponses fausses après vingt minutes et une batterie vide à midi. Tu as les journaux, des enregistrements et la version limitée sur PC. Trouver les causes, comparer deux corrections et choisir la version à distribuer.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La part de la chaleur, du bruit, de la mémoire et du modèle, chacune isolée par un essai |
| Comparer | Deux corrections, dont une sans changer de modèle : qualité, latence et énergie sur les mêmes tâches, avec intervalles de confiance |
| Choisir | La version distribuée, ce qu'elle abandonne et ce qui reste à vérifier sur un vrai appareil |
| Maintenir | Les mesures à relancer quand le modèle, le moteur ou l'appareil change |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Petits modèles vision-langage quantifiés | établie | autonome, en local, avec une latence parfois élevée |
| Réduction des tokens visuels | récente | expérience réduite sur un petit modèle |
| Voix en streaming (détection, transcription, synthèse) | établie | autonome, en local |
| Gaussian splatting | établie, entraînement coûteux sans GPU | scène fournie, allégée et mesurée ; entraînement par la lecture |
| World models | récente ou expérimentale | monde jouet et lecture critique |
| Quantification statique, par canal et QAT | établie | autonome sur de petits modèles |
| ONNX Runtime, LiteRT, ExecuTorch | établie | un moteur pratiqué sur PC, les autres comparés par leur documentation |
| Raspberry Pi et Jetson | établie, demande un appareil | mesures publiées à lire ; essai en option |
| Énergie estimée par logiciel | établie pour comparer, imprécise en valeur absolue | autonome, avec l'incertitude écrite |

## Ressources matérielles

- **RAM maximale** : 5 Go visés, modèles chargés à tour de rôle ; la limite du conteneur est fixée plus bas pour imiter l'appareil
- **Téléchargements** : un petit modèle vision-langage quantifié, un modèle de transcription et une voix, à annoncer avec leur taille ; ceux des modules 3.10 et 3.12 sont réutilisés quand ils conviennent
- **Temps de calcul le plus long** : le benchmark énergétique complet, avec ses répétitions, probablement plus d'une heure sur 4 cœurs, à mesurer à l'étape 2
- **Dépendances nouvelles** : CodeCarbon et un détecteur de voix ; ONNX Runtime et whisper.cpp ou un équivalent selon les modules précédents. LiteRT, ExecuTorch et Android Studio sont facultatifs
- **Matériel spécial** : aucun ; téléphone, Raspberry Pi, Jetson et wattmètre sont des options pour ceux qui les ont déjà
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Photos et voix restent sur l'appareil et sont effacées après usage. Une personne filmée ou enregistrée a donné son accord.
- L'assistant cite sa fiche et refuse quand il ne sait pas. Il n'indique ni diagnostic ni dose sans la fiche, et rappelle de consulter le vétérinaire.
- La qualité est mesurée séparément selon l'accent, le bruit et la lumière, pas seulement en moyenne.
- Le micro n'écoute pas en secret : un signal visible indique quand il enregistre.
- Une mise à jour de modèle est vérifiée avant installation et peut être annulée.
- La licence de chaque modèle est lue avant de le distribuer dans une application.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Cours audio de Hugging Face](https://huggingface.co/learn/audio-course/fr/chapter0/introduction) | français | cours | accès libre ; dépôt sous Apache-2.0 | Revoir l'audio, la transcription et la synthèse en français. |
| [Cours de vision par ordinateur de la communauté Hugging Face](https://huggingface.co/learn/computer-vision-course/en/unit0/welcome/welcome) | anglais | cours | accès libre ; dépôt sous MIT | Vision, multimodal et 3D dans un même cours. |
| [TinyML and Efficient Deep Learning, MIT](https://hanlab.mit.edu/courses/2024-fall-65940) | anglais | cours | accès libre | La quantification et les petits appareils au niveau expert. |
| [ONNX Runtime sur mobile](https://onnxruntime.ai/docs/tutorials/mobile/) | anglais | documentation | accès libre ; code sous MIT | Passer du PC à une application mobile. |
| [Android Emulator](https://developer.android.com/studio/run/emulator?hl=fr) | français | documentation | accès libre | Vérifier une application sans téléphone, si le PC le permet. |
| [CodeCarbon, la méthode de calcul](https://docs.codecarbon.io/latest/explanation/methodology/) | anglais | documentation | accès libre ; code sous MIT | Savoir ce qui est mesuré et ce qui est estimé. |
| [MLPerf Tiny](https://github.com/mlcommons/tiny) | anglais | dépôt | Apache-2.0 | Un protocole public pour les très petits appareils. |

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

- TODO(vérifier) : les recoupements avec les modules 3.12 et 5.6, dont les fiches sont encore des brouillons : les revoir après leur validation.
- TODO(vérifier) : le petit modèle vision-langage retenu : licence, taille, pic de mémoire et latence par image sur 2 et 4 cœurs.
- TODO(vérifier) : la chaîne complète (vision, transcription, LLM, voix) dans la limite de mémoire fixée, à mesurer avant l'énoncé.
- TODO(vérifier) : la lecture d'un compteur d'énergie selon le système : la documentation de CodeCarbon, lue le 26 décembre 2026, cite RAPL sous Linux et EMI sous Windows 11 hors machine virtuelle. Ailleurs, la valeur peut être une estimation. Le cas de WSL sous Windows 10, celui d'Awa, et le cas du conteneur sont à tester.
- TODO(vérifier) : la configuration demandée par Android Emulator (16 Go de RAM sur la page lue le 26 décembre 2026), et une solution plus légère si elle existe.
- TODO(vérifier) : l'état et les versions de LiteRT, d'ExecuTorch et des délégués au moment du cours.
- TODO(vérifier) : les modèles actuels de Raspberry Pi et de Jetson, leurs mesures publiées et leur consommation, avec la page du constructeur.
- TODO(vérifier) : les images, vidéos et voix : source, licence et accord des personnes.
- TODO(vérifier) : la scène 3D fournie : origine, taille et licence.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
