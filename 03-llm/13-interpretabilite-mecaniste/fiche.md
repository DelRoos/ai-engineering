---
id: "3.13"
titre: "Interprétabilité mécaniste"
parcours: "03-llm"
promesse: "Ouvrir un petit modèle de langue, trouver ce que ses activations représentent et prouver ce qu'elles changent dans ses réponses."
question_saut: "Tu sais déjà entraîner un probe avec une tâche témoin, vérifier un circuit par activation patching et dire ce qu'un SAE ne prouve pas ?"
qcm: true
prerequis: ["1.6", "2.4", "3.5", "3.11"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 3.13 — Interprétabilité mécaniste

## Extrait du programme

- **Contenu** : Probing (classifieurs linéaires sur les activations) ; visualisation de l'attention, ce qu'elle montre et ce qu'elle ne montre pas ; circuits (induction heads, copy heads) ; superposition ; sparse autoencoders (SAE) ; usage pratique : détecter des bugs, des biais et des comportements émergents
- **Exercice clé** : TP 3.13 : probing et SAE sur un petit modèle

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Extraire les activations d'un petit modèle et dire quel niveau de preuve donne une observation. | ex01 à ex03, qcm |
| O2 | Entraîner un probe linéaire et vérifier son résultat avec une tâche témoin. | ex04 à ex07, exercice clé (ex26), qcm |
| O3 | Tracer une carte d'attention et expliquer ce qu'elle ne montre pas. | ex08 à ex10, exercice clé (ex26), qcm |
| O4 | Repérer une induction head et tester son rôle par une intervention. | ex11 à ex14, qcm |
| O5 | Expliquer la superposition à partir d'un modèle jouet entraîné de zéro. | ex15 à ex17, qcm |
| O6 | Entraîner un SAE, mesurer sa qualité, identifier au moins une feature interprétable et expliquer comment le SAE la révèle. | ex18 à ex21, exercice clé (ex26), qcm |
| O7 | Documenter un bug, un biais ou un comportement émergent, avec ses preuves et ses limites. | ex22 à ex25, exercice clé (ex26), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Ouvrir un modèle | 3 |
| 2 | Le probing | 4 |
| 3 | Lire l'attention | 3 |
| 4 | Les circuits | 4 |
| 5 | La superposition | 3 |
| 6 | Les sparse autoencoders | 4 |
| 7 | S'en servir pour trouver un problème | 5 |

## Notions, dans l'ordre

Le module 2.4 a construit l'attention et un mini-GPT ; le module 3.11 a expliqué les choix d'architecture par le calcul. Le module 3.5 a montré l'ablation et les tests contrefactuels sur un système entier. Ici, on applique ces tests à l'intérieur du modèle : ses activations, ses têtes et ses features.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pourquoi-ouvrir` | Une bonne réponse pour une mauvaise raison | O1 |
| 1 | `flux-residuel` | Le residual stream : la mémoire partagée entre les couches | O1 |
| 1 | `capturer-activations` | Capturer les activations avec un hook | O1 |
| 1 | `concept-direction` | Un concept comme une direction | O1 |
| 1 | `logit-lens` | Le logit lens : lire une prédiction avant la dernière couche | O1 |
| 1 | `niveaux-de-preuve` | Observer, prédire, intervenir : trois niveaux de preuve | O1 |
| 2 | `probe-lineaire` | Le probe : un classifieur linéaire sur les activations | O2 |
| 2 | `donnees-de-probe` | Des données sans raccourci pour le probe | O2 |
| 2 | `quel-token-lire` | Quel token lire, et comment résumer une phrase | O2 |
| 2 | `probe-par-couche` | Une courbe par couche : où l'information apparaît | O2 |
| 2 | `tache-temoin` | La tâche témoin : le probe a-t-il tout appris seul ? | O2 |
| 2 | `present-ou-utilise` | Présent dans le modèle, mais utilisé ? | O2 |
| 3 | `carte-attention` | Tracer une carte d'attention | O3 |
| 3 | `profils-de-tetes` | Token précédent, premier token : les profils fréquents | O3 |
| 3 | `poids-et-valeur` | Un grand poids d'attention peut transporter peu de chose | O3 |
| 3 | `attention-explication` | Pourquoi une carte d'attention n'est pas une explication | O3 |
| 3 | `eteindre-une-tete` | Éteindre une tête et mesurer ce qui change | O3 |
| 4 | `idee-de-circuit` | Un circuit : quelques composants qui font une tâche | O4 |
| 4 | `ou-regarder-quoi-copier` | Dans une tête : où regarder et quoi écrire | O4 |
| 4 | `copy-heads` | Les copy heads : recopier un token déjà vu | O4 |
| 4 | `induction-heads` | Les induction heads : continuer une suite déjà vue | O4 |
| 4 | `composer-deux-tetes` | Deux têtes qui travaillent ensemble | O4 |
| 4 | `activation-patching` | L'activation patching : remplacer une activation, regarder la réponse | O4 |
| 4 | `verifier-circuit` | Le circuit trouvé suffit-il, et est-il nécessaire ? | O4 |
| 5 | `neurone-polysemantique` | Un neurone qui répond à plusieurs idées | O5 |
| 5 | `plus-d-idees-que-de-places` | La superposition : plus d'idées que de dimensions | O5 |
| 5 | `role-de-la-rarete` | Pourquoi la rareté des idées rend la superposition possible | O5 |
| 5 | `modele-jouet` | Voir la superposition dans un modèle jouet | O5 |
| 5 | `interferences` | Le prix à payer : les interférences | O5 |
| 6 | `principe-sae` | Le SAE : décomposer une activation en quelques features | O6 |
| 6 | `perte-sae` | Reconstruire ou rester sparse : la perte du SAE | O6 |
| 6 | `stocker-activations` | Préparer des activations sans remplir le disque | O6 |
| 6 | `entrainer-sae` | Entraîner un petit SAE sur processeur | O6 |
| 6 | `features-mortes` | Les features mortes et celles qui s'activent partout | O6 |
| 6 | `evaluer-sae` | Mesurer un SAE : sparsity, reconstruction, perte du modèle | O6 |
| 6 | `nommer-feature` | Donner un nom à une feature, puis essayer de le réfuter | O6 |
| 6 | `limites-sae` | Ce qu'un SAE ne prouve pas | O6 |
| 7 | `trouver-bug` | Remonter d'une erreur étrange à une cause interne | O7 |
| 7 | `trouver-biais` | Un biais porté par une feature | O7 |
| 7 | `suivre-emergence` | Voir un comportement apparaître au fil de l'entraînement | O7 |
| 7 | `modifier-une-direction` | Agir sur une direction : effet voulu et dégâts | O7 |
| 7 | `probe-ou-sae` | Probe, SAE ou simple test de sortie : choisir l'outil | O7 |
| 7 | `du-petit-au-grand` | Ce qu'un petit modèle apprend sur un grand | O7 |
| 7 | `rapport-interpretabilite` | Écrire FINDINGS.md : observation, intervention, limite | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| activation | B | `capturer-activations` |
| hook | A | `capturer-activations` |
| residual stream | A | `flux-residuel` |
| logit lens | A | `logit-lens` |
| probe, probing | A | `probe-lineaire` |
| circuit | B | `idee-de-circuit` |
| induction head | A | `induction-heads` |
| activation patching | A | `activation-patching` |
| superposition | B | `plus-d-idees-que-de-places` |
| polysémantique (polysemantic) | B | `neurone-polysemantique` |
| sparse autoencoder (SAE) | A | `principe-sae` |
| feature | A | `principe-sae` |
| sparsity | A | `perte-sae` |
| steering | A | `modifier-une-direction` |

## Fil rouge et ancrage local

- **Situation** : À Lubumbashi, une compagnie de bus classe les messages de ses voyageurs avec un petit modèle de langue. Les plaintes venues de certaines villes sont plus souvent jugées « agressives », à texte presque identique. L'équipe veut savoir si le modèle réagit au ton du message ou au nom de la ville.
- **Personnages** : Mireille, responsable du service clients ; Ilunga, analyste.
- **Données utilisées** : messages fictifs produits par gabarits, où seule la ville ou le ton change, quelques Mo au plus ; aucun message réel de voyageur.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 3.13-ex01 à ex03 | Ouvrir un modèle | O1 | 2 | non |
| 3.13-ex04 à ex07 | Le probing | O2 | 2 | non |
| 3.13-ex08 à ex10 | Lire l'attention | O3 | 2 | non |
| 3.13-ex11 à ex14 | Les circuits | O4 | 3 | non |
| 3.13-ex15 à ex17 | La superposition | O5 | 3 | non |
| 3.13-ex18 à ex21 | Les sparse autoencoders | O6 | 3 | non |
| 3.13-ex22 à ex25 | S'en servir pour trouver un problème | O7 | 3 | non |
| 3.13-ex26 | Exercice clé : probing et SAE sur un petit modèle | O2, O3, O6, O7 | 3 | oui → GRILLE.md (FINDINGS.md et visualisations) |

L'exercice clé est le TP 3.13 du programme. Pythia-70M est le choix par défaut, car il est plus léger ; GPT-2 small reste possible. Le probe détecte une propriété au choix : la langue, le sentiment ou une entité nommée (ici, la ville). Il est toujours comparé à une tâche témoin et à un classifieur sur les mots seuls. Une feature est dite interprétable si sa description prédit ses activations sur des phrases nouvelles, y compris des phrases qui devraient la laisser éteinte. Le problème documenté est un biais ou un bug. Si le modèle choisi n'en montre pas, l'apprenant rapporte ce résultat, puis documente le cas demandé sur un modèle adapté exprès, fourni et présenté comme tel : on n'invente pas un résultat. Livrable : `mech-interp/`, avec le notebook, les visualisations et `FINDINGS.md`. `FINDINGS.md` est rédigé en anglais, selon le palier de l'étape 3. Les tests automatiques utilisent un mini-modèle et des activations fournies, sans réseau.

## Épreuve de niveau expert

**Épreuve** : un rapport affirme qu'une « feature de la ville » rend le modèle injuste, et propose de l'effacer. Il s'appuie sur une carte d'attention et dix exemples choisis. Le modèle, le SAE et les messages sont fournis. Dire si l'affirmation tient, et s'il faut effacer cette feature.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Les failles du rapport : exemples choisis, corrélation prise pour une cause, tâche témoin absente |
| Comparer | La feature du SAE, une direction de probe et une direction au hasard de même norme, sur les mêmes messages : effet sur le biais et dégâts sur le reste |
| Choisir | Une correction (données, seuil, direction ou aucune), justifiée par une intervention, avec ce qui n'est pas prouvé |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Probing linéaire avec tâche témoin | établie | autonome, en local |
| Cartes d'attention | établie pour observer, contestée comme explication | autonome, toujours suivie d'une intervention |
| Ablation et activation patching | établie | autonome, sur un petit modèle |
| Induction heads | établie sur de petits modèles, rôle exact encore étudié dans les grands | autonome, en local |
| Superposition | hypothèse bien étayée sur des modèles jouets | modèle jouet entraîné de zéro |
| Sparse autoencoders | récente, utilité pratique discutée | petit SAE en local et lecture critique des évaluations |
| Steering par une direction | expérimentale | essai réduit, avec mesure des effets secondaires |

## Ressources matérielles

- **RAM maximale** : 4 Go visés, à mesurer à l'étape 2 du circuit
- **Téléchargements** : Pythia-70M, 166 Mo, une seule fois ; GPT-2 small, 548 Mo, en option (tailles lues sur Hugging Face le 26 décembre 2026). La leçon sur l'émergence demande quelques versions intermédiaires de Pythia-70M, de 166 à 282 Mo chacune selon le format (tailles lues sur `step1000`) ; des mesures déjà faites sont fournies pour les connexions lentes. Le texte d'entraînement du SAE s'y ajoute, taille à vérifier
- **Espace disque** : par le calcul, 500 000 activations de 512 nombres en FP32 prennent environ 1 Go ; le TP peut aussi les produire au fur et à mesure
- **Temps de calcul le plus long** : l'extraction des activations puis l'entraînement du SAE, à mesurer sur 4 cœurs ; un SAE déjà entraîné est fourni pour les exercices
- **Dépendances nouvelles** : aucune obligatoire ; les hooks de PyTorch suffisent. TransformerLens et SAELens sont en option, taille à mesurer
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Une feature nommée « ville » ou « origine » est une hypothèse, pas un verdict sur des personnes : aucune décision réelle ne s'appuie dessus.
- Les messages sont fictifs. Les activations d'un texte privé peuvent révéler son contenu : elles se protègent comme le texte.
- Effacer une direction peut cacher un biais sans le supprimer : la sortie est toujours mesurée par groupe, avant et après.
- Un modèle qui paraît sain à l'intérieur n'est pas prouvé sûr : l'interprétabilité complète les tests des modules 5.1 et 5.2, elle ne les remplace pas.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Comment fonctionnent les transformers, cours Hugging Face](https://huggingface.co/learn/llm-course/fr/chapter1/4) | français | cours | accès libre | Revoir l'architecture avant de l'ouvrir. |
| [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html) | anglais | article | accès libre | Le residual stream et les têtes, écrits comme un calcul. |
| [Toy Models of Superposition](https://transformer-circuits.pub/2022/toy_model/index.html) | anglais | article | accès libre | L'expérience du chapitre 5, avec toutes ses figures. |
| [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html) | anglais | article | accès libre | Un SAE sur un petit modèle, du début à la fin. |
| [Attention is not Explanation](https://arxiv.org/abs/1902.10186) | anglais | article | accès libre | Les limites des cartes d'attention. |
| [Are Sparse Autoencoders Useful?](https://arxiv.org/abs/2502.16681) | anglais | article | CC BY 4.0 | Un regard critique, sur une tâche de probing. |
| [TransformerLens](https://github.com/TransformerLensOrg/TransformerLens) | anglais | dépôt | MIT | L'outil courant, à essayer après les hooks. |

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

- TODO(vérifier) : la qualité de Pythia-70M en français. Si elle est trop faible, faire les messages en français et en anglais, et l'écrire dans le cours.
- TODO(vérifier) : que le biais du fil rouge existe dans le modèle retenu. Échéance : étape 2 du circuit (solution et tests). Le modèle adapté exprès, qui montre un problème connu, doit être prêt et testé à cette étape, et présenté comme tel.
- TODO(vérifier) : la présence d'induction heads nettes dans Pythia-70M, avant d'écrire le chapitre 4.
- TODO(vérifier) : la durée d'extraction et d'entraînement du SAE sur la machine minimale, sa taille et le nombre de tokens nécessaires.
- TODO(vérifier) : le texte utilisé pour entraîner le SAE : source, taille et licence.
- TODO(vérifier) : l'état du débat sur l'utilité des SAE à la date du cours, avec les évaluations publiées.
- TODO(vérifier) : aucune ressource d'introduction à l'interprétabilité mécaniste en français n'a été trouvée le 26 décembre 2026 ; chercher de nouveau avant le cours.
- TODO(vérifier) : la taille du module (7 chapitres, 44 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
