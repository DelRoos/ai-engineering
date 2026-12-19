# Formation AI Engineer

Une formation **gratuite et open source** pour devenir AI Engineer, en français. Un seul parcours, du premier code jusqu'au métier : 7 étapes, 59 modules, 6 projets publics, puis une spécialisation au choix, sans durée imposée. Tout se fait **sur ton PC**, même modeste : 8 Go de RAM, sans carte graphique, sans rien payer.

<p align="center">
  <img src="docs/images/accueil.jpg" alt="Page d'accueil du site de la formation : « Deviens AI Engineer. Gratuitement, sur ton propre PC. », à côté d'un terminal qui montre la vérification automatique d'un projet." width="900">
</p>

> **État au 16 décembre 2026** — Les cinq chapitres de préparation du PC et les neuf premiers chapitres Python sont disponibles en version de travail. Les étapes suivantes sont planifiées. Les six projets et le correcteur IA restent à produire.

## Commencer aujourd’hui

1. Lis le [premier chapitre](00-fondations/00-preparer-son-pc/cours/01-ton-pc-est-il-pret.mdx), puis les quatre suivants.
2. Suis le [diagnostic de ton installation](00-fondations/00-preparer-son-pc/exercices/01-verification-installation/ENONCE.md). Aucun code ni QCM à écrire en 0.0.
3. Lis [Premiers pas](00-fondations/01-python/cours/01-premiers-pas.mdx) et fais les exercices 01 à 05.
4. Lance `python outils/check.py 00-fondations/01-python --chapitre 1` puis `python outils/qcm.py 0.1 --chapitre 1`.
5. Remplace 1 par le numéro du chapitre terminé. L’exercice 64 attend le chapitre 14. Le suivi automatique reste en préparation.

## Pour qui ?

Pour tout le monde, du débutant motivé qui n'a jamais codé jusqu'au développeur qui veut se spécialiser en IA. Tout le monde suit le même parcours, dans l'ordre.

Tu maîtrises déjà un module ? Passe son QCM (80 % de bonnes réponses) et son exercice clé (tous les tests au vert) sur ton PC. S'ils sont réussis, tu passes au module suivant. Dix modules avancés demandent en plus un mini-projet.

La formation est pensée pour l'Afrique francophone : les exemples et les projets partent de situations réelles (agriculture, santé, mobile money, langues locales), avec les exigences de qualité de l'industrie internationale.

## Le parcours

<p align="center">
  <img src="docs/images/parcours.svg" alt="Les 7 étapes du parcours en escalier, du débutant à l'expert, avec leur nombre de modules et leur projet." width="900">
</p>

| Étape | Thème | Modules | Projet |
| --- | --- | --- | --- |
| 0 | Fondations : préparer son PC, Python, Git, Linux, maths, données, statistiques, optimisation, systèmes | 9 | Un outil en ligne de commande qui analyse un jeu de données public |
| 1 | Développement assisté par IA, données terrain, machine learning classique, benchmarking | 9 | Un modèle de prédiction entraîné en partie sur des données que tu as collectées |
| 2 | Deep learning, entraînement distribué, performance | 7 | Un classifieur de maladies des plantes, optimisé pour mobile |
| — | Consolidation 1 | — | Reproduire un papier de recherche récent |
| 3 | LLM, RAG, agents, IA locale, langues africaines, théorie, interprétabilité | 13 | Un assistant RAG sur des documents officiels et un agent avec outils, utilisables hors ligne |
| 4 | Ingénierie de production, pipelines de données, systèmes distribués, capacité | 12 | La mise en production du projet 3 |
| — | Consolidation 2 | — | Proposer une contribution open source majeure |
| 5 | Sécurité, éthique, alignement, sûreté des agents, Green AI | 6 | L'audit de sécurité et de biais d'un système existant |
| 6 | Capstone, produit, entrepreneuriat, carrière, frontières | 3 + capstone | Une solution complète, utilisée par un utilisateur réel et présentée en anglais en vidéo |

Quatre modules transversaux accompagnent les étapes : lire et reproduire un papier, écrire un benchmark, faire sa veille, progresser en anglais jusqu'au niveau C1. Après l'étape 4, tu choisis une spécialisation parmi cinq : agents, inférence, sécurité, multimodal ou données.

Trois grandes sections complètent le parcours :

| Section | Thème | Contenu |
| --- | --- | --- |
| 7 | [Collecte de données et automatisation avec IA](07-collecte-automatisation/) : scraping, navigateur, tâches automatisées, collecte distribuée, qualité des données, défense d'un site, corpus pour l'IA | 21 modules |
| 8 | [Automatisation no code](08-automatisation-no-code/) : n8n, Make, Power Automate, outils d'une PME | 6 modules |
| 9 | [Les grands projets](09-projets/) : des projets réalistes, rangés par familles | 12 familles |

Les chapitres et les leçons de chaque module sont listés dans son fichier `fiche.md`.

Il n'y a pas de durée imposée : chaque module a autant de leçons que son sujet l'exige, et tu passes à la suite quand tes exercices et ton QCM sont réussis.

Le détail de chaque module est dans [docs/programme.md](docs/programme.md).

## Comment ça marche

Tu clones ce dépôt une fois, puis tu travailles en local. La connexion ne sert qu'à télécharger les mises à jour, les jeux de données et les modèles.

1. **Tu lis le cours** d'un module, sur le site de la formation ou directement dans les fichiers du dépôt.
2. **Tu fais les exercices** sur ton PC. Des tests automatiques les corrigent, et chaque exercice a des indices à dévoiler un par un.
3. **Tu passes le QCM** du module dans ton terminal.
4. **À la fin de chaque étape, tu réalises un projet.** Il est validé par ses tests, des contrôles de qualité, un badge vert sur GitHub, puis un examen oral mené par un agent IA qui vérifie que tu comprends ton code.

<p align="center">
  <img src="docs/images/module-python.jpg" alt="Page du module 0.1 Python pour l'ingénieur : le programme découpé en chapitres thématiques, avec le chapitre 1 ouvert sur ses leçons." width="560">
  <br>
  <sub>Le programme d'un module sur le site : un chapitre par thème, chacun avec ses leçons et ses exercices.</sub>
</p>

Il n'y a ni compte, ni inscription, ni diplôme, et tu peux tout terminer seul, sans mentor. Une mention expert, facultative, ajoute un regard humain sur tes projets les plus importants. Ta preuve de niveau, c'est ton **portfolio GitHub** : 6 projets publics dont les tests passent, vérifiables par un recruteur en quelques minutes.

## Matériel minimum

| Élément | Minimum | Confortable |
| --- | --- | --- |
| Processeur | 64 bits, 4 cœurs | 8 cœurs |
| Mémoire vive | 8 Go (4 Go suffisent pour les étapes 0 et 1) | 16 Go |
| Disque libre | 40 Go | 100 Go, en SSD |
| Carte graphique | Aucune | Aucune nécessaire |
| Système | Linux, Windows (avec WSL) ou macOS | Linux |

Tous les outils sont gratuits. Quand une API payante apporte vraiment quelque chose, la formation recommande la moins chère et propose toujours une alternative locale gratuite.

## Démarrer

```bash
git clone https://github.com/DelRoos/ai-engineering.git
cd ai-engineering
```

Commence ensuite par le module **0.0 Préparer son PC** ([fiche](00-fondations/00-preparer-son-pc/fiche.md)) : il installe Python, Git et VS Code, et vérifie que tout fonctionne.

## Où en est le projet

- [x] Programme complet ([docs/programme.md](docs/programme.md))
- [x] Guide pédagogique, format du contenu, glossaire et modèles de fichiers
- [x] Fiches des modules de l'étape 0 : objectifs, chapitres et leçons (en attente de validation)
- [x] Plateforme web : page d'accueil, liste des modules, page de chaque module
- [ ] Cours, exercices et QCM de l'étape 0
- [ ] Outils de l'apprenant : `check.py`, `qcm.py`, `progression.py`
- [ ] Agent correcteur et examen oral avec l'IA
- [ ] Étapes 1 à 6
- [ ] Fiches des 10 modules restants parmi ceux ajoutés le 18 décembre 2026, des modules transversaux et des spécialisations

## Organisation du dépôt

```
ai-engineering/
├── docs/              # programme, guide pédagogique, format du contenu, glossaire, images
├── templates/         # modèles à copier : fiche, cours, exercice, QCM, projet
├── 00-fondations/     # étape 0 : un dossier par module (fiche, cours, exercices, QCM)
├── 01-ml/ … 06-capstone/
├── 07-collecte-automatisation/, 08-automatisation-no-code/, 09-projets/
├── outils/            # outils de l'apprenant : correction, QCM, progression
└── plateforme/        # le site web de la formation (Next.js)
```

## Le site de la formation

Le site affiche les cours à partir des fichiers du dépôt. Tu n'en as **pas besoin** pour suivre la formation : tout est lisible directement ici. Pour le lancer sur ton PC (Node.js 20 ou plus récent) :

```bash
cd plateforme
npm install
npm run dev    # http://localhost:3000
```

Détails techniques dans [plateforme/README.md](plateforme/README.md).

## Contribuer

Les contributions sont les bienvenues : corrections, relectures, exercices, traductions.

- Lis d'abord [AGENTS.md](AGENTS.md) : les règles d'écriture et le circuit de production d'un module, de la fiche à la relecture.
- Le [guide pédagogique](docs/guide-pedagogique.md) explique comment écrire un cours, un exercice et un QCM.
- Le [format du contenu](docs/format-contenu.md) décrit les fichiers que la plateforme sait lire.
- Pour une erreur ou une idée, ouvre une issue.

## Licences

- Contenus pédagogiques : [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr)
- Code : [MIT](https://opensource.org/license/mit)
