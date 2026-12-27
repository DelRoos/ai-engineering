# Reprise du travail (pour une nouvelle discussion avec Claude Code)

Dis simplement à Claude : « Lis `fabrication/REPRISE.md` et continue. »
Mis à jour le 27 décembre 2026 (module 0.0 complet ; module 0.1 complet — chapitres 1 à 19 + ex64 : 130 leçons, 84 exercices, 19 QCM, relectures expert + Awa ; module 0.2 : 10 chapitres sur 10 — 65 leçons, 43 exercices, 10 QCM ; module 0.3 : chapitres 1 à 4 — 26 leçons, 16 exercices, 4 QCM).

## Règles en vigueur

- **Claude rédige** le contenu (décision du 28 novembre 2026, AGENTS.md § 9 bis). Gemini ne produit plus ; ses anciennes leçons restent valables et suivent le même circuit.
- **Leçon fournie** : 1 200 à 2 000 mots, mécanisme pas à pas, schéma SVG, 2 ou 3 exemples, erreurs fréquentes, 2 mini-exercices, « À retenir ». Chapitre : 3 à 8 notions, 16 000 mots au plus.
- **Circuit d'une leçon** : sources lues (`lire_page.py`) → `sources.yaml` avec citations exactes → `plan.yaml` → `lecon.mdx` et schéma → relire contre la liste des défauts de `outils/production/consignes/redaction.md` → `contenu.py --lecon … --executer` et `sources.py` à 0 bloquant → `tableau_faits.py` → relecture expert (sous-agent) → corrections → contrôles.
- **Relecture élève (Awa, modèle Sonnet)** : sur le chapitre assemblé, lu dans l'ordre. L'expert reste sur le modèle le plus fort, leçon par leçon.
- **Production en parallèle** (pilote du chapitre 7 de 0.2, 25–26 décembre 2026) : un sous-agent `redacteur-lecon` par leçon, lancés ensemble ; règles communes du chapitre dans `fabrication/<module>/<chapitre>/regles-communes.md` (fil rouge, versions, sorties relevées, interdits) ; puis un `relecteur-expert` par leçon ; corrections renvoyées au rédacteur qui a gardé son contexte (SendMessage). Le cadre, l'assemblage, la relecture Awa du chapitre, les exercices (un agent par exercice, règles dans `consignes-exercices.md`) et le QCM suivent dans l'ordre du § 9 bis. Les contrôles de production (`check.py --production`) se lancent **un par un, machine peu chargée** : sous forte charge, les durées sont fausses et des mutants « meurent » par délai dépassé.
- **Pour aller plus vite sans perdre en qualité** (décidé par le mainteneur le 26 décembre 2026, après le chapitre 9 : environ 3 h 05 pour 8 leçons, 5 exercices et un QCM) :
  1. **Règles communes vérifiées avant de lancer les rédacteurs.** Chaque règle qui porte un fait (type de clé, libellé, version, comportement d'une commande) cite la page lue qui la prouve. Au chapitre 9, deux règles écrites de mémoire ont dû être corrigées dans les 8 leçons.
  2. **Premier jet à 1 700 ou 1 800 mots** (`consignes/redaction.md`, défaut 8), pour que les corrections n'obligent pas à couper ailleurs.
  3. **4 ou 5 agents à la fois au plus**, en lançant le suivant dès qu'un agent finit. Au-delà, la charge monte jusqu'à 60, les exercices prennent 2 à 3 fois plus de temps et leurs durées sont fausses.
  4. **Listes de défauts tenues à jour** après chaque chapitre : `redaction.md` (défauts 19 à 24), `exercice.md` et `qcm.md` (nouvelles sections). Chaque défaut trouvé par un relecteur y entre.
  5. **Nouvel ordre du § 9 bis d'AGENTS.md.** Après la relecture expert des leçons, deux voies avancent en même temps :
     - le cadre, l'assemblage et Awa ;
     - les exercices et le QCM.

     La relecture expert du QCM et les contrôles de production viennent après les corrections d'Awa.
- **Une session par chapitre** : mettre ce fichier à jour à la fin de chaque chapitre, puis repartir dans une conversation neuve.
- **Traces de fabrication** : depuis le 25 décembre 2026 (commit `96afee1`), elles vivent dans le dossier `fabrication/` du dépôt `ai-engineering` (plus de dépôt séparé `ai-engineer-fabrication`). Les outils y écrivent par défaut (`dossier_fabrication()` dans `outils/_commun.py`). Les fichiers lourds ou bruts (`visuel/`, `traces/`, `logs/`, `*.jsonl`, `*.log`, `*.db`) sont ignorés par `.gitignore`.

## Où en est la production

Cinq leçons « de démonstration », une par famille, réécrites par Claude et relues (Awa + expert, relecture 2, corrections appliquées), contrôles et tests visuels à 0 bloquant et 0 alerte :

| Module | Leçon | Mots | Rapport |
| --- | --- | --- | --- |
| 0.1 | `premier-programme` | ≈ 1 570 | `00-fondations/01-python/01-premiers-pas/premier-programme/audits/relecture-2-relecteurs.md` |
| 1.4 | `apprendre` | ≈ 1 950 | `01-ml/04-fondements-ml/01-qu-est-ce-qu-apprendre/apprendre/audits/relecture-2-relecteurs.md` |
| 3.4 | `pourquoi-rag` | ≈ 2 000 | `03-llm/04-rag/01-le-principe/pourquoi-rag/audits/relecture-2-relecteurs.md` |
| 4.2 | `api-serveur` | ≈ 1 900 | `04-production/02-api/01-une-api-cote-serveur/api-serveur/audits/relecture-2-relecteurs.md` |
| 5.1 | `owasp-llm` | ≈ 1 960 | `05-securite/01-securite-llm/01-les-menaces/owasp-llm/audits/relecture-2-relecteurs.md` |

Aucune n'a encore son chapitre complet (cadre, exercices, QCM). Aucune n'est assemblée dans `cours/` du dépôt principal.

Module 0.0 : fiche redécoupée en 5 chapitres (28 novembre) ; `autres-cas` reste une notion à part (30 novembre). Les leçons de Gemini sont à l'ancien format : voir la tâche en cours.

## Chapitre 1 du module 0.0, « Ton PC est-il prêt ? » : rédigé et relu (30 novembre 2026), en attente du mainteneur

Les 5 leçons sont réécrites au format fourni (1 500 à 2 000 mots, un schéma chacune), relues par l'expert (sous-agent, une relecture par leçon) et corrigées ; le chapitre assemblé a été relu par Awa (Sonnet) et corrigé. Contrôles : `contenu.py` et `sources.py` à 0 bloquant ; `visuel.py` 0 bloquant, 0 alerte.

| # | Notion | Mots | TODO restants | Rapports (dans le dossier de la leçon, `audits/`) |
| --- | --- | --- | --- | --- |
| 1 | `pc-pret` | ≈ 1 990 | 3 (Virtualisation sous Windows 11 ; cœurs sur Mac ; cœurs et autres bureaux sous Linux) | `relecture-6-expert.md` |
| 2 | `pc-pas-pret` | ≈ 1 990 | 0 | `relecture-4-expert.md` |
| 3 | `passer-64-bits` | ≈ 1 990 | 2 (licence 32 → 64 bits ; libellé « options recommandées ») | `relecture-3-expert.md` |
| 4 | `installer-64-bits` (avec l'ancien `remettre-en-etat`) | ≈ 1 950 | 1 (nom de la colonne des tailles) | `relecture-3-expert.md` |
| 5 | `autres-cas` | ≈ 1 800 | 1 (règle sous 4 Go de RAM) | `relecture-2-expert.md` |

- Cadre : `00-fondations/00-preparer-son-pc/01-connaitre-ton-pc-et-ton-terminal/cadre.mdx`. Relecture Awa et points ouverts : `…/relecture-eleve-chapitre-1.md` (10 questions pour le mainteneur).
- Assemblage : le pilote (`produire.py chapitre 1`) cherche le dossier `01-ton-pc-est-il-pret`, alors que le dossier de fabrication garde son ancien nom ; le chapitre a été assemblé par un script de session (même logique que `assembler`, plus la copie des SVG dans `assets/` du module). À trancher : renommer le dossier de fabrication, ou garder le script.
- Fichiers produits dans `ai-engineer` (non commités) : `00-fondations/00-preparer-son-pc/cours/01-ton-pc-est-il-pret.mdx`, `assets/*.svg` (5), `docs/glossaire.md` (11 termes ajoutés), une ligne au journal des relectures de la fiche.
- Leçons apprises : `lire_page.py` sans `--rafraichir` renvoie le cache ; la date « consultée le » doit être celle du cache (`pages/*.json`, `lue_le`). La plateforme affiche les images sur fond clair ; les schémas ont désormais des cases à fond clair opaque et du texte foncé.
- Coût : expert 87 000 à 125 000 tokens par leçon ; Awa 116 000 pour le chapitre entier.

## Chapitre 2 du module 0.0, « Te repérer dans ton PC et ton terminal » : rédigé et relu (30 novembre 2026), en attente du mainteneur

Dossier de fabrication : `00-fondations/00-preparer-son-pc/02-te-reperer-dans-ton-pc-et-ton-terminal/<notion>/` (nom attendu par le pilote : `produire.py 0.0 chapitre 2` peut assembler).

Décision du mainteneur (30 novembre) : sous Windows, le chapitre 2 se pratique dans **PowerShell** (WSL n'arrive qu'au chapitre 3). Les leçons préviennent qu'à partir du chapitre 3 les mêmes commandes se tapent dans Ubuntu.

| # | Notion | Contenu | Rédigée | Contrôles + tableau | Expert | Corrigée |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `fichiers-dossiers` | fichier, dossier, extension (afficher les extensions), arborescence, dossier personnel, chemin | ≈ 1 980 mots | 0 bloquant | 0 / 7 / 14 | oui (1 TODO : noms traduits de l'Explorateur) |
| 2 | `a-quoi-sert` | Python, Git, VS Code, WSL, terminal : le problème que résout chacun | ≈ 2 000 mots | 0 bloquant | 0 / 6 / 11 | oui |
| 3 | `terminal` | ouvrir PowerShell / Terminal (Mac) / Terminal (Linux), invite, commande, sortie, erreur | ≈ 1 770 mots | 0 bloquant | 1 / 3 / 12 | oui |
| 4 | `naviguer` | `pwd`, `ls`, `cd`, `cd ..`, `~`, chemins absolus et relatifs | ≈ 1 600 mots | 0 bloquant | 0 / 5 / 9 | oui (1 TODO : noms traduits) |
| 5 | `terminal-bases` | copier-coller, historique (flèche haut), Tab, `Ctrl+C`, `clear` | ≈ 1 600 mots | 0 bloquant | 2 / 5 / 11 | oui (2 TODO : option Ctrl de la console ; Mac) |

- Cadre écrit (`cadre.mdx`), chapitre assemblé dans `ai-engineer/00-fondations/00-preparer-son-pc/cours/02-te-reperer-dans-ton-pc-et-ton-terminal.mdx` par `fabrication/scripts/assembler.py` (à lancer depuis `ai-engineer` : `produire.assembler` + copie des SVG dans `assets/`). `contenu.py` : 0 bloquant ; `visuel.py` : 0 bloquant, 0 alerte (après passage des longs paths en blocs de code).
- Relecture Awa (Sonnet) du chapitre : 0 bloquant franc, 1 bloquant conditionnel (OneDrive), 9 gênants ; appliquée. Suite donnée et 6 points ouverts : `relecture-eleve-chapitre-2.md`.
- Fichiers produits dans `ai-engineer` (non commités) : `00-fondations/00-preparer-son-pc/cours/02-te-reperer-dans-ton-pc-et-ton-terminal.mdx`, `assets/*.svg` (5), `docs/glossaire.md` (≈ 20 termes ajoutés ou revus : fichier, dossier, extension, path, shell, invite, commande, alias, Git, VS Code…), une ligne au journal des relectures de la fiche.
- Coût : expert 69 000 à 117 000 tokens par leçon ; Awa 115 000 pour le chapitre.
- Leçons apprises : la pratique dans PowerShell 5.1 diffère d'Ubuntu (casse ignorée, `cd` seul ne bouge pas, `Ctrl+C` = PSReadLine) ; et Ubuntu du chapitre 3 tourne dans la console Windows (WSL), pas dans le Terminal GNOME. Relever chaque comportement sur le PC (Windows 10, PowerShell 5.1, en anglais) ; les messages en français viennent de pages lues. `gnu.org` était injoignable : man7.org pour bash.

## Chapitre 3 du module 0.0, « Installer tes outils » : rédigé et relu (2 décembre 2026), en attente du mainteneur

Dossier : `00-fondations/00-preparer-son-pc/03-installer-tes-outils/`. Relevés réels des 1er et 2 décembre 2026 : `releves-1-decembre-2026.md`, `releve-code-point.txt`.

Décisions du mainteneur (1er décembre 2026) :
- Sous Windows, Python et Git vivent seulement dans Ubuntu (WSL), installés avec apt ; côté Windows, seulement VS Code et l'extension WSL.
- `python3` au chapitre 3 ; `python` seulement dans l'environnement virtuel (chapitre 4). Pas de `python-is-python3`.
- Linux natif trop ancien (Python < 3.11) : passer de LTS en LTS (24.04 donne 3.12), pas de PPA.
- Relevés réels autorisés sur le PC de rédaction : Ubuntu 26.04.1 est installé dans WSL (compte `awa`). Ubuntu Insights refusé (registre `UbuntuInsightsConsent = 0`).

Écarts avec le plan validé, à signaler au mainteneur :
- `python3-pip` n'est plus installé : `python3-venv` seul (2,6 Mo contre 90,8 Mo), pip arrive dans chaque venv (relevé, doc Python). L'expert l'a validé.
- Sur Mac, Python 3.14 (même série qu'Ubuntu 26.04) plutôt que 3.15 : règle de la formation, à confirmer.
- Leçon VS Code : les mentions de Copilot sont mises entre « » (libellés cités) pour passer le contrôle `assistant-ia-etape-0`, puisqu'il s'agit de dire de refuser Copilot.

| # | Notion | État | Rapport expert (audits/) |
| --- | --- | --- | --- |
| 1 | `mettre-a-jour-systeme` | rédigée, relue (0 bloquant, 9 majeurs, 12 mineurs), budget complété avec les extensions VS Code (~75 Mo, ~1,6 Go au total), ramenée sous 2 000 mots, contrôles à 0 bloquant | `relecture-1-expert.md` |
| 2 | `wsl` | rédigée, relue (1 bloquant, 10 majeurs, 15 mineurs), corrections appliquées (dont option hors connexion et retours Awa), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 3 | `installer-python` | rédigée, relue (1 bloquant, 9 majeurs, 11 mineurs), corrections appliquées, contrôles à 0 bloquant | `relecture-1-expert.md` |
| 4 | `installer-git` | rédigée, relue (2 bloquants, 8 majeurs, 8 mineurs), corrections appliquées (dont débordement mobile et précision GitHub), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 5 | `installer-vscode` | rédigée, relevés intégrés (`code .` 631 Mo sur disque, extensions 2,6 Mo WSL + 72 Mo / 265 Mo Python), relue (0 bloquant, 4 majeurs, 3 mineurs), corrigée, contrôles à 0 bloquant | `relecture-1-expert.md` |

- Cadre écrit (`cadre.mdx`), chapitre assemblé dans `ai-engineer/00-fondations/00-preparer-son-pc/cours/03-installer-tes-outils.mdx` (`assembler.py 0.0 3`), `contenu.py` : 0 bloquant ; `visuel.py` : 0 bloquant, 0 alerte (après passage de `user.email=fatou.projets@example.com` en bloc de code).
- Relecture Awa (Flash) du chapitre : 0 bloquant, 5 gênants, 12 confort, 10/10 mini-exercices réussis (`relecture-eleve-chapitre-3.md`) ; les 5 gênants ont été corrigés.
- Fichiers produits/modifiés dans `ai-engineer` (non commités) : `00-fondations/00-preparer-son-pc/cours/03-installer-tes-outils.mdx`, `assets/*.svg` (5), `docs/glossaire.md` (ajout de `barre d'état`), `fiche.md` (journal et budget matériel).

## Chapitre 4 du module 0.0, « Récupérer la formation » : rédigé et relu (3 décembre 2026), en attente du mainteneur

Dossier : `00-fondations/00-preparer-son-pc/04-recuperer-la-formation/`.

| # | Notion | État | Rapport expert (audits/) |
| --- | --- | --- | --- |
| 1 | `cloner-depot` | rédigée, relue (0 bloquant, 6 majeurs, 5 mineurs), corrections appliquées (relevé `git clone` 4,2 Mo sur disque le 3 décembre 2026), contrôles à 0 bloquant et 0 sortie sans date | `relecture-1-expert.md` |
| 2 | `ouvrir-depot` | rédigée, relue (0 bloquant, 2 majeurs, 5 mineurs), corrections appliquées, contrôles à 0 bloquant | `relecture-1-expert.md` |
| 3 | `installer-outils` | rédigée, relue (0 bloquant, 3 majeurs, 4 mineurs), corrections appliquées (relevé `.venv` 55 Mo sur disque le 3 décembre 2026 + retours Awa), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 4 | `mettre-a-jour` | rédigée, relue (1 bloquant, 4 majeurs, 4 mineurs), corrections appliquées (bloquant `--ff-only` corrigé, relevé erreur `Your local changes...`, `git pull` ajouté au glossaire + retours Awa), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 5 | `hors-ligne` | rédigée, relue (0 bloquant, 0 majeur, 4 mineurs), corrections appliquées + passage de `pip download` à `pip wheel` après relecture Awa (testé 100 % hors ligne dans WSL), contrôles à 0 bloquant | `relecture-1-expert.md` |

- Cadre écrit (`cadre.mdx`), chapitre assemblé dans `ai-engineer/00-fondations/00-preparer-son-pc/cours/04-recuperer-la-formation.mdx` (`assembler.py 0.0 4`), `contenu.py` : 0 bloquant ; `visuel.py` : 0 bloquant, 0 alerte.
- Relecture Awa (Flash) du chapitre : 1 bloquant (`pip download` sur `PyYAML` `.tar.gz`, résolu par `pip wheel -r ... -w ~/paquets` testé dans WSL), 4 gênants (corrigés), 5 confort, 10/10 mini-exercices réussis (`relecture-eleve-chapitre-4.md`).
- Fichiers produits/modifiés dans `ai-engineer` (non commités) : `00-fondations/00-preparer-son-pc/cours/04-recuperer-la-formation.mdx`, `assets/*.svg` (5), `docs/glossaire.md` (`cloner`, `dépôt` mis à 0.0, `git pull`), `fiche.md` (journal et catégories vocabulaire).

## Chapitre 5 du module 0.0, « Sauvegarder et vérifier » : rédigé et relu (3 décembre 2026), en attente du mainteneur

Dossier : `00-fondations/00-preparer-son-pc/05-sauvegarder-et-verifier/`.

| # | Notion | État | Rapport expert (audits/) |
| --- | --- | --- | --- |
| 1 | `sauvegarder` | rédigée, relue (0 bloquant, 3 majeurs, 2 mineurs), corrections appliquées (dont retours Awa), contrôles à 0 bloquant et 0 alerte | `relecture-1-expert.md` |
| 2 | `verification` | rédigée, relue (2 bloquants sur `ruff`/`--details` dans `check.py`, 2 majeurs, 3 mineurs), corrections appliquées (dont retrait de `code --version` sous WSL et ajout `pytest`/`ruff` au glossaire), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 3 | `lire-erreur` | rédigée, relue (1 bloquant `SyntaxError` Python 3.11+, 4 majeurs, 5 mineurs), corrections appliquées (exemple `while True print(...)`, SVG lisible, `exception`/`traceback` au glossaire), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 4 | `depanner` | rédigée, relue (1 bloquant `is:answered`, 4 majeurs, 4 mineurs), corrections appliquées (`GitHub Discussions` au glossaire, lecture sans compte vs création au module 0.2), contrôles à 0 bloquant | `relecture-1-expert.md` |
| 5 | `securite` | rédigée, relue (1 bloquant timeout `sudo`, 5 majeurs, 4 mineurs), corrections appliquées (cohérence ch. 3 sur Python WSL, SVG 360px, `double authentification` et `gestionnaire de mots de passe` au glossaire), contrôles à 0 bloquant | `relecture-1-expert.md` |

- Cadre écrit (`cadre.mdx`, aligné sur la sauvegarde sans GitHub), chapitre assemblé dans `ai-engineer/00-fondations/00-preparer-son-pc/cours/05-sauvegarder-et-verifier.mdx` (`assembler.py 0.0 5`), `contenu.py` : 0 bloquant.
- Relecture Awa (Flash) du chapitre : 2 bloquants (cadre vs leçon 1 ; `code --version` dans WSL), 5 gênants, 4 conforts, 10/10 mini-exercices réussis (`audits/relecture-1-eleve.md`) ; tous les bloquants et gênants ont été corrigés.
- Fichiers produits/modifiés dans `ai-engineer` (non commités) : `00-fondations/00-preparer-son-pc/cours/05-sauvegarder-et-verifier.mdx`, `assets/*.svg` (5), `docs/glossaire.md` (7 termes ajoutés), `fiche.md` (circuit et journal).

## Exercice clé `0.0-ex01` (« La vérification de ton installation ») : produit et validé (3 décembre 2026)

- Dossier : `ai-engineer/00-fondations/00-preparer-son-pc/exercices/01-verification-installation/` (`solution/`, `tests/`, `starter/`, `ENONCE.md`, `indices.md`).
- Contrôle `python outils/check.py ... --production --details` : **0 bloquant, 0 alerte** (solution au vert en 1,3 s, 36 Mo RAM max, 20/20 versions fausses détectées = 100 %, `ruff` au vert).

## Module 0.1, chapitre 1 (« Premiers pas ») : complet (3 décembre 2026)

- Fiche validée par le mainteneur le 3 décembre 2026 (`00-fondations/01-python/fiche.md`).
- **8 leçons** dans `00-fondations/01-python/01-premiers-pas/` : `premier-programme`, `executer-script`, `mode-interactif`, `variables`, `type-isinstance`, `commentaires`, `erreurs-debutant`, `aide` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/01-premiers-pas.mdx` (8 SVG copiés dans `assets/`), relecture Awa (`audits/relecture-1-eleve.md` : 0 bloquant, 7 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant**, `visuel.py --chapitre 1` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex01` à `0.1-ex05`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`01-affichage-etal` à `05-bilan-premiers-pas`) : tous validés par `check.py --production` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/01-premiers-pas.yaml` (16 questions, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 13 termes ajoutés dans `docs/glossaire.md` (`affectation`, `casse`, `commentaire`, `documentation`, `mode interactif`, `mot-clé`, `objet`, `PEP 8`, `REPL`, `signature`, `snake_case`, `type`, `TypeError`).

## Module 0.1, chapitre 2 (« Les nombres ») : complet (6 décembre 2026)

- **6 leçons** dans `00-fondations/01-python/02-les-nombres/` : `nombres`, `operateurs`, `priorite-operateurs`, `flottants`, `arrondir`, `conversions` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/02-les-nombres.mdx` (6 SVG copiés dans `assets/`), relecture Awa (`audits/relecture-1-eleve.md` : 0 bloquant, 5 gênants corrigés, 12/12 mini-exercices), `contenu.py --executer` **0 bloquant**, `visuel.py --chapitre 2` **0 bloquant, 0 alerte**.
- **4 exercices (`0.1-ex06` à `0.1-ex09`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`06-calcul-partage` à `09-conversion-saisie`) : tous validés par `check.py --production` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/02-les-nombres.yaml` (12 questions `0.1-q17` à `q28`, tirage 6, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 14 termes ajoutés dans `docs/glossaire.md` (`associativité`, `binaire`, `conversion`, `division entière`, `expression`, `float`, `IEEE 754`, `int`, `modulo`, `opérande`, `opérateur`, `priorité des opérateurs`, `troncature`, `valeur absolue`, `ValueError` — 15 lignes avec `ZeroDivisionError`).

## Module 0.1, chapitre 3 (« Le texte ») : complet (6 décembre 2026)

- **7 leçons** dans `00-fondations/01-python/03-le-texte/` : `chaines`, `indices-chaines`, `caracteres-speciaux`, `methodes-chaines`, `chercher-texte`, `f-strings`, `input` (avec rappel sécurité `eval()`) — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/03-le-texte.mdx` (7 SVG copiés dans `assets/`), relecture Awa (`audits/relecture-1-eleve.md` : 0 bloquant, 6 gênants corrigés, 14/14 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 3` **0 bloquant, 2 alertes**.
- **5 exercices (`0.1-ex10` à `0.1-ex14`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`10-nettoyer-texte` à `14-saisie-securisee`) : tous validés par `check.py --production` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/03-le-texte.yaml` (14 questions `0.1-q29` à `q42`, tirage 7, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 18 termes ajoutés dans `docs/glossaire.md` (`antislash`, `chaîne de caractères`, `concaténation`, `EOFError`, `f-string`, `immuable`, `IndexError`, `indice`, `méthode`, `préfixe`, `raw string`, `saisie utilisateur`, `séparateur`, `séquence d'échappement`, `sous-chaîne`, `spécificateur de format`, `str`, `suffixe`).

## Module 0.1, chapitre 4 (« Décider ») : complet (8 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/04-decider/` : `booleens`, `none`, `indentation`, `if`, `pass`, `and-or-not`, `in-appartenance`, `match` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/04-decider.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 5 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 4` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex15` à `0.1-ex19`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`15-comparer-stock` à `19-menu-caisse-match`) : tous validés par `check.py --production` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/04-decider.yaml` (16 questions `0.1-q43` à `q58`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 18 termes ajoutés dans `docs/glossaire.md` (`bloc de code`, `bool`, `booléen`, `clause`, `comparaison enchaînée`, `conteneur (Python)`, `court-circuit`, `garde`, `indentation`, `IndentationError`, `instruction conditionnelle`, `mot-clé contextuel`, `None`, `NoneType`, `pass`, `pattern matching`, `placeholder`, `singleton`, `TabError`, `test d'appartenance` — 20 entrées au total).

## Module 0.1, chapitre 5 (« Répéter ») : complet (9 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/05-repeter/` : `while`, `for`, `range`, `accumulateurs`, `break-continue`, `else-boucles`, `boucles-imbriquees`, `valider-saisie` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/05-repeter.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 3 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 5` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex20` à `0.1-ex24`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`20-simuler-service-while` à `24-valider-saisie-caisse`) : tous validés par `check.py --production` (**0 bloquant, 0 alerte**).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/05-repeter.yaml` (16 questions `0.1-q59` à `q74`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 19 termes ajoutés dans `docs/glossaire.md` (`accumulateur`, `affectation augmentée`, `boucle`, `boucle externe`, `boucle imbriquée`, `boucle infinie`, `boucle interne`, `break`, `compteur`, `continue`, `entrée vide`, `flag`, `itérable`, `itération`, `KeyboardInterrupt`, `pas`, `range`, `séquence`, `validation de saisie`).

## Module 0.1, chapitre 6 (« Les listes ») : complet (9 décembre 2026)

- **7 leçons** dans `00-fondations/01-python/06-listes/` : `listes`, `slicing`, `methodes-listes`, `resumer-liste`, `copie-listes`, `enumerate-zip`, `trier` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/06-les-listes.mdx` (7 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 3 gênants corrigés, 14/14 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 6` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex25` à `0.1-ex29`)** dans `ai-engineer/00-fondations/01-python/exercices/` (`25-gerer-commandes-listes` à `29-trier-catalogue`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/06-listes.yaml` (14 questions `0.1-q75` à `q88`, tirage 7, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 16 termes ajoutés dans `docs/glossaire.md` (`copie profonde`, `copie superficielle`, `en place`, `enumerate`, `fonction intégrée`, `key`, `list`, `modifiable`, `mutable`, `référence`, `slicing`, `tri en place`, `tri stable`, `tuple`, `valeur par défaut`, `zip`).

## Module 0.1, chapitre 7 (« Tuples, dictionnaires et ensembles ») : complet (9 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/07-tuples-dictionnaires-et-ensembles/` : `tuples`, `unpacking`, `dictionnaires`, `methodes-dict`, `parcourir-dict`, `donnees-imbriquees`, `ensembles`, `operations-ensembles` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/07-tuples-dictionnaires-et-ensembles.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 5 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 7` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex30` à `0.1-ex34`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`30-coordonnees-et-unpacking` à `34-clients-et-stocks-ensembles`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/07-tuples-dictionnaires-ensembles.yaml` (16 questions `0.1-q89` à `q104`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 15 termes ajoutés dans `docs/glossaire.md` (`dictionnaire`, `différence symétrique`, `donnée imbriquée`, `ensemble`, `hachable`, `hashable`, `intersection`, `KeyError`, `paire clé-valeur`, `RuntimeError`, `tuple packing`, `union`, `unpacking`, `valeur de hachage`, `vue (de dictionnaire)`).

## Module 0.1, chapitre 8 (« Les compréhensions ») : complet (9 décembre 2026)

- **5 leçons** dans `00-fondations/01-python/08-les-comprehensions/` : `comprehensions`, `comprehensions-imbriquees`, `comprehensions-dict`, `any-all`, `comprehension-ou-boucle` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/08-les-comprehensions.mdx` (5 SVG copiés dans `assets/`), relecture Awa (2 bloquants corrigés, 10/10 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 8` **0 bloquant, 0 alerte**.
- **3 exercices (`0.1-ex35` à `0.1-ex37`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`35-filtrer-transformer-comprehensions` à `37-verifier-lots-any-all`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/08-les-comprehensions.yaml` (10 questions `0.1-q105` à `q114`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 12 termes ajoutés dans `docs/glossaire.md` (`all`, `any`, `aplatissement`, `compréhension de dictionnaire`, `compréhension de liste`, `compréhension d'ensemble`, `effet de bord`, `expression conditionnelle`, `expression génératrice`, `filtre`, `instruction`, `lisibilité`).

## Module 0.1, chapitre 9 (« Des collections bien outillées ») : complet (9 décembre 2026)

- **6 leçons** dans `00-fondations/01-python/09-des-collections-bien-outillees/` : `import`, `counter`, `defaultdict`, `namedtuple`, `itertools`, `comparer-sequences` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/09-des-collections-bien-outillees.mdx` (6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 4 gênants corrigés, 12/12 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 9` **0 bloquant, 0 alerte**.
- **4 exercices (`0.1-ex38` à `0.1-ex41`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`38-compter-ventes-counter` à `41-combiner-itineraires-itertools`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/09-des-collections-bien-outillees.yaml` (12 questions `0.1-q115` à `q126`, tirage 6, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 15 termes ajoutés dans `docs/glossaire.md` (`attribut`, `AttributeError`, `bibliothèque standard`, `Counter`, `default_factory`, `defaultdict`, `espace de nommage`, `évaluation paresseuse`, `identité`, `import`, `itérateur`, `multiset`, `namedtuple`, `ordre lexicographique`, `produit cartésien`).

## Module 0.1, chapitre 10 (« Les fonctions ») : complet (16 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/10-les-fonctions/` : `pourquoi-fonctions`, `def`, `return`, `arguments`, `defaut-modifiable`, `portee`, `fonctions-pures`, `decouper` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/10-les-fonctions.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 8 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 10` **0 bloquant, 1 alerte**.
- **5 exercices (`0.1-ex42` à `0.1-ex46`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`42-tarif-livraison-def-return` à `46-decouper-bulletin-notes`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/10-les-fonctions.yaml` (16 questions `0.1-q127` à `q142`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 17 termes ajoutés dans `docs/glossaire.md` (`argument positionnel`, `composabilité`, `def`, `docstring`, `duplication de code`, `early return`, `fonction pure`, `modularité`, `mutable default`, `paramètre (de fonction)`, `portée`, `règle LEGB`, `return`, `test unitaire`, `UnboundLocalError`, `valeur de retour`, `valeur sentinelle`).

## Module 0.1, chapitre 11 (« Aller plus loin avec les fonctions ») : complet (16 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/11-aller-plus-loin-avec-les-fonctions/` : `args-kwargs`, `parametres-speciaux`, `lambda`, `fonction-argument`, `decorateurs`, `annotations`, `types-avances`, `docstrings` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/11-aller-plus-loin-avec-les-fonctions.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 2 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 11` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex47` à `0.1-ex51`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`47-ticket-caisse-args-kwargs` à `51-documenter-convertisseur-cfa`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/11-aller-plus-loin-avec-les-fonctions.yaml` (16 questions `0.1-q143` à `q158`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 18 termes ajoutés dans `docs/glossaire.md` (`*args`, `**kwargs`, `alias générique`, `autocomplétion`, `callback`, `décorateur`, `fonction anonyme`, `fonction d'ordre supérieur`, `lambda`, `Optional`, `paramètre seulement nommé`, `paramètre seulement positionnel`, `prédicat`, `sucre syntaxique`, `type checker`, `type hint`, `type union`, `wrapper`).

## Module 0.1, chapitre 12 (« Itérateurs et générateurs ») : complet (16 décembre 2026)

- **5 leçons** dans `00-fondations/01-python/12-iterateurs-et-generateurs/` : `iterateurs`, `generateurs`, `expressions-generatrices`, `protocole-iteration`, `pipelines-generateurs` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/12-iterateurs-et-generateurs.mdx` (5 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 3 gênants corrigés, 10/10 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 12` **0 bloquant, 0 alerte**.
- **3 exercices (`0.1-ex52` à `0.1-ex54`, difficulté 2)** dans `ai-engineer/00-fondations/01-python/exercices/` (`52-generateur-ventes-sandaga` à `54-pipeline-transactions-momo`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/12-iterateurs-et-generateurs.yaml` (10 questions `0.1-q159` à `q168`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 12 termes ajoutés dans `docs/glossaire.md` (`__iter__`, `__next__`, `épuisé, épuisée`, `flux`, `fonction génératrice`, `générateur`, `iter`, `next`, `protocole d'itération`, `StopIteration`, `yield`, `yield from`).

## Module 0.1, chapitre 13 (« Les fichiers ») : complet (17 décembre 2026)

- **7 leçons** dans `00-fondations/01-python/13-les-fichiers/` : `lire-fichier`, `with`, `encodage`, `ecrire-fichier`, `pathlib`, `os-shutil`, `csv` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/13-les-fichiers.mdx` (7 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 4 gênants corrigés, 14/14 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 13` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex55` à `0.1-ex59`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`55-lire-journal-caisse` à `59-analyse-marche-csv`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/13-les-fichiers.yaml` (14 questions `0.1-q169` à `q182`, tirage 7, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 16 termes ajoutés dans `docs/glossaire.md` (`arborescence`, `bytes`, `context manager`, `CSV`, `encodage`, `en-tête`, `FileExistsError`, `FileNotFoundError`, `glob`, `métadonnées`, `mode d'ouverture`, `objet fichier`, `OSError`, `path-like`, `UnicodeDecodeError`, `UTF-8`, `with`).

## Module 0.1, chapitre 14 (« Les erreurs ») : complet (17 décembre 2026)

- **8 leçons** dans `00-fondations/01-python/14-les-erreurs/` : `lire-erreur`, `try-except`, `plusieurs-exceptions`, `else-finally`, `raise`, `chainer-exceptions`, `exceptions-perso`, `assert` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/14-les-erreurs.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 6 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 14` **0 bloquant, 0 alerte**.
- **4 exercices (`0.1-ex60` à `0.1-ex63`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`60-lecture-saisie-securisee` à `63-controle-stock-assert`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/14-les-erreurs.yaml` (16 questions `0.1-q183` à `q198`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 22 termes ajoutés dans `docs/glossaire.md` (`__cause__`, `__context__`, `action de nettoyage`, `assert`, `assertion`, `AssertionError`, `BaseException`, `CapWords`, `chaînage d'exceptions`, `except`, `Exception`, `exception active`, `exception personnalisée`, `finally`, `frame`, `gestionnaire d'exception`, `LookupError`, `PermissionError`, `pile d'appels`, `raise`, `sous-classe`, `SystemExit`, `try`).

## Module 0.1, chapitre 15 (« Les classes ») et exercice `0.1-ex64` : complets (17 décembre 2026)

- **Exercice `0.1-ex64`** (`64-diagnostic-installation`, objectifs `O4, O5`, difficulté 3) : validé par `check.py --production --details` (**0 bloquant, 0 alerte**, 40/40 mutants tués).
- **8 leçons** dans `00-fondations/01-python/15-les-classes/` : `classes`, `init-self`, `methodes`, `variables-classe`, `methodes-classe-statiques`, `prive`, `methodes-speciales`, `dataclasses` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/15-les-classes.mdx` (8 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 8 gênants corrigés, 16/16 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 15` **0 bloquant, 0 alerte**.
- **5 exercices (`0.1-ex65` à `0.1-ex69`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`65-etals-marche-init-methodes` à `69-billets-car-dataclasses`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/15-les-classes.yaml` (16 questions `0.1-q199` à `q214`, tirage 8, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 24 termes ajoutés dans `docs/glossaire.md` (`__eq__`, `__init__`, `__len__`, `__repr__`, `__str__`, `champ`, `classe`, `cls`, `constructeur`, `constructeur alternatif`, `dataclass`, `dunder`, `FrozenInstanceError`, `instance`, `instanciation`, `isinstance`, `méthode de classe`, `méthode spéciale`, `méthode statique`, `name mangling`, `NotImplemented`, `self`, `variable de classe`, `variable d'instance`).

## Module 0.1, chapitre 16 (« Concevoir avec des objets ») : complet (17 décembre 2026)

- **6 leçons** dans `00-fondations/01-python/16-concevoir-avec-des-objets/` : `heritage`, `composition`, `property`, `classes-abstraites`, `polymorphisme`, `concevoir-classes` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/16-concevoir-avec-des-objets.mdx` (6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 4 gênants corrigés, 12/12 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 16` **0 bloquant, 0 alerte**.
- **4 exercices (`0.1-ex70` à `0.1-ex73`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`70-vehicules-livraison-heritage` à `73-station-solaire-composition`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/16-concevoir-avec-des-objets.yaml` (12 questions `0.1-q215` à `q226`, tirage 6, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 22 termes ajoutés dans `docs/glossaire.md` (`ABC`, `classe abstraite`, `classe parente`, `composition`, `délégation`, `duck typing`, `EAFP`, `entrées/sorties`, `getter`, `héritage`, `issubclass`, `LBYL`, `logique métier`, `méthode abstraite`, `polymorphisme`, `property`, `Protocol`, `RecursionError`, `redéfinition`, `responsabilité unique`, `setter`, `super`).

## Module 0.1, chapitre 17 (« Modules et paquets ») : complet (17 décembre 2026)

- **5 leçons** dans `00-fondations/01-python/17-modules-et-paquets/` : `plusieurs-fichiers`, `paquets`, `chemin-import`, `main`, `installer-paquet-local` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/17-modules-et-paquets.mdx` (5 SVG copiés dans `assets/`), relecture Awa (1 bloquant et 4 gênants corrigés, 10/10 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 17` **0 bloquant, 0 alerte**.
- **3 exercices (`0.1-ex74` à `0.1-ex76`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`74-decouper-en-paquet` à `76-paquet-editable-pyproject`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/17-modules-et-paquets.yaml` (10 questions `0.1-q227` à `q236`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 18 termes ajoutés dans `docs/glossaire.md` (`__all__`, `__init__.py`, `__main__`, `__name__`, `editable install`, `import absolu`, `import circulaire`, `import relatif`, `masquage`, `ModuleNotFoundError`, `namespace package`, `package régulier`, `point d'entrée`, `pyproject.toml`, `PYTHONPATH`, `sous-package`, `src layout`, `sys.path`).

## Module 0.1, chapitre 18 (« La bibliothèque standard ») : complet (18 décembre 2026)

- **6 leçons** dans `00-fondations/01-python/18-la-bibliotheque-standard/` : `bibliotheque-standard`, `statistics`, `dates-heures`, `decimal`, `regex`, `os-sys` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/18-la-bibliotheque-standard.mdx` (6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 7 gênants corrigés, 12/12 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte**, `visuel.py --chapitre 18` **0 bloquant, 0 alerte**.
- **4 exercices (`0.1-ex77` à `0.1-ex80`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`77-math-random-statistics` à `80-cli-os-sys`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 92–100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/18-la-bibliotheque-standard.yaml` (12 questions `0.1-q237` à `q248`, tirage 6, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 21 termes ajoutés dans `docs/glossaire.md` (`ancre`, `aware`, `code de sortie`, `Decimal`, `écart-type`, `groupe de capture`, `InvalidOperation`, `médiane`, `métacaractère`, `motif`, `naïf`, `pseudo-aléatoire`, `quantile`, `quantificateur`, `quantize`, `regex`, `seed`, `stderr`, `UTC`, `variable d'environnement`, `virgule fixe`).

## Module 0.1, chapitre 19 (« Un vrai projet Python ») : complet (18 décembre 2026)

- **6 leçons** dans `00-fondations/01-python/19-un-vrai-projet-python/` : `argparse`, `venv-pip`, `requirements`, `pep8-ruff`, `structure-projet`, `ruff-format` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/01-python/cours/19-un-vrai-projet-python.mdx` (6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 7 gênants corrigés, 12/12 mini-exercices), `contenu.py --executer` **0 bloquant, 0 alerte** (`visuel.py --chapitre 19` bloqué hors ligne par Google Fonts dans `next build`).
- **4 exercices (`0.1-ex81` à `0.1-ex84`, difficulté 2–3)** dans `ai-engineer/00-fondations/01-python/exercices/` (`81-cli-argparse` à `84-pep8-et-ruff`) : tous validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 95–100 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/01-python/qcm/19-un-vrai-projet-python.yaml` (12 questions `0.1-q249` à `q260`, tirage 6, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 17 termes ajoutés dans `docs/glossaire.md` (`.gitignore`, `analyse statique`, `argparse`, `constante`, `dépendance transitive`, `diff`, `flat layout`, `formatter`, `Namespace`, `noqa`, `option`, `pinning`, `pre-commit`, `PyPI`, `racine`, `requirements.txt`, `site-packages`).

## Module 0.2, chapitre 1 (« Le terminal ») : complet (18 décembre 2026)

- **7 leçons** dans `00-fondations/02-outils/01-le-terminal/` : `se-reperer`, `gerer-fichiers`, `jokers`, `trouver-fichiers`, `lire-chercher`, `redirections`, `pipes` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/01-le-terminal.mdx` (14 572 mots, 7 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 3 gênants/8 confort traités, 14/14 mini-exercices), `contenu.py --executer` **0 bloquant, 1 alerte**.
- **5 exercices (`0.2-ex01` à `0.2-ex05`, difficulté 1)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`01-se-reperer-et-chemins` à `05-redirections-et-pipes`) : validés par `check.py --production --details` (**0 bloquant, 0 alerte**).
- **QCM** : `ai-engineer/00-fondations/02-outils/qcm/01-le-terminal.yaml` (14 questions `0.2-q001` à `0.2-q014`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 11 termes ajoutés dans `docs/glossaire.md` (`caractère d'échappement`, `dotfile`, `expansion des noms de fichiers`, `globbing`, `grep`, `joker`, `pipe`, `récursif`, `redirection`, `stdin`, `stdout`).

## Module 0.2, chapitre 2 (« Traiter du texte au terminal ») : complet (23 décembre 2026)

- **6 leçons** dans `00-fondations/02-outils/02-traiter-du-texte-au-terminal/` : `compter-trier`, `couper-colonnes`, `sed`, `awk`, `tr-head-tail`, `jq` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/02-traiter-du-texte-au-terminal.mdx` (13 249 mots, 6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 2 gênants/4 confort corrigés, 10/12 mini-exercices du premier coup puis clarifications ajoutées), `contenu.py --executer` **0 bloquant, 0 alerte**.
- **4 exercices (`0.2-ex06` à `0.2-ex09`, difficulté 1)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`06-compter-trier-et-cut` à `09-jq-json-et-pipeline`) : validés par `check.py --production --details` (**0 bloquant, 0 alerte**).
- **QCM** : `ai-engineer/00-fondations/02-outils/qcm/02-traiter-du-texte-au-terminal.yaml` (12 questions `0.2-q015` à `0.2-q026`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 12 termes ajoutés dans `docs/glossaire.md` (`ASCII`, `délimiteur`, `enregistrement`, `JSON`, `locale`, `null`, `pattern space`, `plage`, `pretty-print`, `séparateur de champs`, `stream editor`, `TSV`) + complément sur `champ`.

## Module 0.2, chapitre 3 (« Le système Linux ») : complet (23 décembre 2026)

- **7 leçons** dans `00-fondations/02-outils/03-le-systeme-linux/` : `droits`, `sudo-apt`, `path`, `alias-config`, `processus`, `nano`, `archives` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/03-le-systeme-linux.mdx` (16 604 mots, 7 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 5 gênants/4 confort corrigés, 14/14 mini-exercices réussis), `contenu.py --executer` **0 bloquant, 1 alerte**.
- **5 exercices (`0.2-ex10` à `0.2-ex14`, difficulté 1)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`10-droits-et-chmod` à `14-archives-tar-et-zip`) : validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 80–92 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/02-outils/qcm/03-le-systeme-linux.yaml` (14 questions `0.2-q027` à `0.2-q040`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 17 termes ajoutés dans `docs/glossaire.md` (`archive`, `buffer`, `builtin`, `chmod`, `chown`, `curl`, `droits`, `gestionnaire de paquets`, `nano`, `PID`, `processus`, `shell de connexion`, `signal`, `tar`, `variable shell`, `Vim`, `zsh`).

## Module 0.2, chapitre 4 (« Scripts shell ») : complet (23 décembre 2026)

- **6 leçons** dans `00-fondations/02-outils/04-scripts-shell/` : `script-shell`, `variables-shell`, `conditions-shell`, `ssh-distant`, `fonctions-shell`, `planifier-cron` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/04-scripts-shell.mdx` (6 SVG copiés dans `assets/`), relecture Awa (0 bloquant, 4 gênants/8 confort corrigés, 12/12 mini-exercices réussis), `contenu.py --executer` **0 bloquant, 1 alerte**.
- **4 exercices (`0.2-ex15` à `0.2-ex18`, difficulté 2)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`15-premier-script-et-variables` à `18-cron-planification`) : validés par `check.py --production` (**0 bloquant, 0 alerte**).
- **QCM** : `ai-engineer/00-fondations/02-outils/qcm/04-scripts-shell.yaml` (`qcm.py --valider` **0 bloquant, 0 alerte**).

## Module 0.2, chapitre 5 (« VS Code et Markdown ») : complet (23 décembre 2026)

- **5 leçons** dans `00-fondations/02-outils/05-vscode-et-markdown/` : `vscode`, `vscode-extensions`, `vscode-git`, `markdown`, `markdown-avance` — toutes relues par un expert indépendant, corrigées, contrôles à 0 bloquant.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/05-vscode-et-markdown.mdx` (12 143 mots, 6 SVG copiés dans `assets/` dont `logo-kara.svg`), relecture Awa (0 bloquant, 4 gênants/4 confort corrigés, 10/10 mini-exercices réussis), `contenu.py --executer` **0 bloquant, 1 alerte**.
- **3 exercices (`0.2-ex19` à `0.2-ex21`, difficulté 2)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`19-vscode-reglages-et-workspace` à `21-markdown-readme-kara`) : validés par `check.py --production --details` (**0 bloquant, 0 alerte**, 82–90 % mutants détectés).
- **QCM** : `ai-engineer/00-fondations/02-outils/qcm/05-vscode-et-markdown.yaml` (15 questions `0.2-q055` à `0.2-q069`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Glossaire** : 15 entrées ajoutées dans `docs/glossaire.md` (`backtick`, `badge`, `Command Palette`, `espace de travail`, `Explorer`, `GFM`, `HTML`, `Markdown`, `Quick Open`, `réglages`, `Source Control`, `staging area`, `terminal intégré`, `texte alternatif`, `untracked`).

## Module 0.2, chapitre 6 (« Git sur ton PC ») : complet (24 décembre 2026, commit `9fed77d`)

Section reconstituée le 25 décembre 2026 à partir des traces (`fabrication/00-fondations/02-outils/06-git-sur-ton-pc/`) et du commit, la session du 24 décembre ne l'ayant pas écrite.

- **8 leçons** dans `00-fondations/02-outils/06-git-sur-ton-pc/` : `pourquoi-git`, `config-git`, `premier-commit`, `historique`, `annuler`, `reset`, `gitignore`, `tags` — chacune relue par un expert indépendant (`audits/relecture-1-expert.md`) ; bloquant de `config-git` (nom d'utilisateur et nom de machine réels dans les sorties) corrigé (`C:/Users/Public`). `premier-commit` n'a pas de `journal.md`.
- **Assemblage et relecture Awa** : `ai-engineer/00-fondations/02-outils/cours/06-git-sur-ton-pc.mdx` (≈ 17 200 mots, 8 SVG copiés dans `assets/`), relecture Awa du 24 décembre (`relecture-eleve-chapitre-6.md` : 0 bloquant, 1 gênant et 4 confort corrigés, 1 confort signalé — chemins Windows dans `config-git` —, 16/16 mini-exercices réussis).
- **5 exercices (`0.2-ex22` à `0.2-ex26`)** dans `ai-engineer/00-fondations/02-outils/exercices/` (`22-init-config-premier-commit` à `26-tags-de-version`). `check.py --production --details --chapitre 6` relancé le 25 décembre 2026 : solutions au vert (3,4 à 12,3 s, 40 à 47 Mo) ; mutants détectés 80 %, 90 %, **75 %**, 88 %, **78 %** (alertes `tests-faibles` sur `ex24` et `ex26` : surtout des `raise` supprimés et des `Or → And` non détectés, à renforcer). Le premier passage signalait 41 à 47 Go : erreur de mesure de `check.py` sur macOS (`ru_maxrss` en octets), corrigée le même jour.
- **Contrôles du cours** (25 décembre 2026) : `contenu.py --executer` 0 bloquant, 1 alerte (phrases longues) ; **QCM** `ai-engineer/00-fondations/02-outils/qcm/06-git-sur-ton-pc.yaml` (16 questions `0.2-q070` à `0.2-q085`, tirage 5, seuil 0.8), `qcm.py --valider` **0 bloquant, 0 alerte**.
- **Verbe « commiter »** remplacé le 25 décembre 2026 dans les chapitres 5 et 6 (cours, QCM, exercices 22, 24 et 25, glossaire, leçons sources de `fabrication/`) : 44 remplacements, contrôles relancés à 0 bloquant.
- **Glossaire** : 13 termes ajoutés dans `docs/glossaire.md` (`DVCS`, `fichier suivi`, `hash`, `HEAD`, `instantané`, `release`, `revert`, `secret`, `somme de contrôle`, `tag`, `tag annoté`, `tag léger`, `working tree`).

## Module 0.2, chapitre 7 (« Les branches ») : complet (26 décembre 2026, commits `31e31a1`, `3454f23`, `e0fc82d`)

Premier chapitre produit **en parallèle** (8 rédacteurs, puis 8 experts, puis 5 rédacteurs d'exercices). Traces : `fabrication/00-fondations/02-outils/07-les-branches/` (`journal.md` du chapitre, `regles-communes.md`, `consignes-exercices.md`, `journal-ex27.md` à `journal-ex31.md`, `relecture-eleve-chapitre-7.md`, `audits/relecture-qcm-expert.md`).

- **Fiche 0.2 validée** par le mainteneur le 25 décembre 2026 (case 1 cochée). Vocabulaire corrigé : « branche (branch) » en B, « merge conflict (conflit) » en A.
- **8 leçons** : `branches`, `fusionner`, `conflits`, `rebase`, `cherry-pick`, `stash`, `messages-commit`, `workflows-branches` (≈ 1 820 à 1 990 mots chacune), chacune relue par un expert indépendant (`audits/relecture-1-expert.md`), corrigée, `contenu.py --lecon … --executer` à 0 bloquant, 0 alerte. Relevés faits avec Git 2.54 (macOS) ; le cadre prévient que l'apprenante a Git 2.53 (Ubuntu 26.04 sous WSL).
- **Cadre et assemblage** : `cadre.mdx` (5 encadrés `Erreur` avec « À relire : leçon 7.x », Résumé, un seul `Vocabulaire` de 19 termes) ; `00-fondations/02-outils/cours/07-les-branches.mdx` (≈ 19 400 mots hors code, **au-dessus des 16 000**), 8 SVG dans `assets/`. `contenu.py --executer` 0/0 ; `visuel.py 0.2 --chapitre 7` 0/0.
- **Relecture Awa** du chapitre : 0 bloquant, 3 gênants, 12 mineurs, 14/14 mini-exercices ; 14 points appliqués, le 15e refusé en partie (3 à 6 encadrés `Erreur` exigés par `consignes/chapitre.md`).
- **5 exercices** `0.2-ex27` à `ex31` (`27-branches-et-fusion`, `28-resoudre-un-conflit`, `29-rebase-et-cherry-pick`, `30-mettre-de-cote-avec-stash`, `31-messages-et-workflow`). `check.py --production` le 26 décembre 2026, charge ≈ 2 : 0 bloquant, 0 alerte partout ; solutions 10,3 / 12,1 / 25,0 / 15,1 / 1,6 s, 39 à 43 Mo ; mutants détectés 80 % (+1 tué depuis), 88 %, 95 %, 94 %, 100 %. Survivants restants jugés équivalents (`text=True` avec `encoding=`, `raise` suivis d'un refus de Git, numéro de ligne dans un message) et notés dans les journaux. **ex29 est à 25 s** : ses scènes sont construites une fois par session puis copiées ; si la limite est dépassée un jour, faire de même pour ses 3 tests qui bâtissent leur propre dépôt.
- **QCM** `00-fondations/02-outils/qcm/07-les-branches.yaml` : 20 questions `0.2-q086` à `0.2-q105`, tirage 5, seuil 0.8, relu par un expert (3 importants, 7 mineurs, tout appliqué), `qcm.py --valider` 0/0.
- **Glossaire** : 12 termes ajoutés (`cherry-pick`, `Conventional Commits`, `fast-forward`, `feature branch`, `marqueur de conflit`, `merge commit`, `merge conflict`, `message de commit`, `rebase`, `stash`, `trunk`, `trunk-based development`) ; définitions de `branche`, `untracked`, `workflow` revues.
- **Outils modifiés** :
  - `outils/production/produire.py` : `assembler()` retire le `<Vocabulaire>` de chaque leçon, seul celui du cadre reste.
  - `outils/production/visuel.py` : compare les titres en traitant les espaces insécables comme des espaces.
  - **Plateforme** (demande du mainteneur) : espaces insécables avant `: ; ! ? »` et après `«` (`plateforme/src/lib/typo.ts`, plugin remark `remarkTypo` dans `mdx.tsx`, titres et sommaire dans `content.ts`). Le code n'est pas touché.
- **Chapitre 6 retouché** : la leçon 6.1 débordait en largeur sur téléphone (empreinte de 40 caractères en code dans une phrase). Phrase corrigée, `visuel.py 0.2 --chapitre 6` 0/0.
- **Coût du pilote** : rédacteurs ≈ 200 à 320 k tokens chacun (reprises comprises), experts ≈ 90 à 125 k ; ≈ 25 minutes par vague. Une limite d'usage a coupé les 5 agents d'exercices une fois : reprise par SendMessage sans perte.

## Module 0.2, chapitre 8 (« Enquêter avec Git ») : complet (26 décembre 2026, commits `4ac075e`, `c6c081e`)

Produit en parallèle comme le chapitre 7 (5 rédacteurs, 5 experts, puis 3 rédacteurs d'exercices et un rédacteur de QCM). Traces : `fabrication/00-fondations/02-outils/08-enqueter-avec-git/` (`journal.md` du chapitre, `regles-communes.md`, `consignes-exercices.md`, `journal-ex32.md` à `journal-ex34.md`, `relecture-eleve-chapitre-8.md`, `audits/relecture-qcm-expert.md`).

- **5 leçons** : `blame`, `bisect`, `reflog`, `git-log-avance`, `git-grep` (≈ 1 895 à 1 990 mots chacune). Chacune est relue par un expert indépendant, corrigée, et passe `contenu.py --lecon … --executer` à 0/0 et `sources.py` à 0 bloquant. Historique daté du fil rouge (Koffi Mensah, Aïcha Diallo, coopérative de karité de Kara) avec `GIT_AUTHOR_DATE` et `GIT_COMMITTER_DATE`, du 1er au 20 décembre 2026.
- **Relectures expert** : 1 bloquant (blame : hash de 8 caractères pris dans la doc de Git 2.98, la dernière version) et 17 importants. D'où la **règle 17** (`regles-communes.md`) : les pages générales de git-scm.com décrivent la dernière version de Git ; il faut citer les pages versionnées (`/docs/<cmd>/2.53.0`, ou la plus proche, par exemple `git-grep/2.45.0`, valable de 2.45.1 à 2.54.1). Les 5 leçons sont harmonisées sur ces pages, et chaque citation est revérifiée mot à mot.
- **Cadre et assemblage** : `cadre.mdx` (4 encadrés `Erreur`, Résumé de 10 points, un seul `Vocabulaire` de 14 termes) ; `00-fondations/02-outils/cours/08-enqueter-avec-git.mdx` (≈ 12 800 mots hors code), 5 SVG dans `assets/`. `contenu.py --executer` 0/0 ; `visuel.py 0.2 --chapitre 8` 0/0.
- **Relecture Awa** : 0 bloquant, 1 gênant (hash du cours dans des blocs à taper), 11 mineurs, 10/10 mini-exercices ; tout appliqué.
- **3 exercices** : `0.2-ex32` (`32-enqueter-dans-l-historique` : blame, `log -S`, `show commit:chemin`), `ex33` (`33-trouver-le-commit-fautif` : `bisect run`, toujours suivi de `reset`), `ex34` (`34-retrouver-et-chercher` : reflog et `git grep` dans une version passée). `check.py --production`, lancé un par un, charge de 2 à 3,4 : 0 bloquant ; solutions 5,3 / 12,7 / 8,3 s, 39 à 40 Mo ; mutants détectés 97 %, **76 %** (alerte `tests-faibles` sur ex33), 93 %. Tous les survivants sont équivalents (`text=True` avec `encoding=`, `raise` doublés par un refus de Git) et notés dans les journaux. Les scènes de test sont construites une fois par session (`git fast-import` pour ex33), puis copiées.
- **QCM** `00-fondations/02-outils/qcm/08-enqueter-avec-git.yaml` : 18 questions `0.2-q106` à `0.2-q123`, tirage 5, seuil 0.8. Il est relu par un expert (4 importants, dont 5 scénarios trop proches des leçons, réécrits, et 5 mineurs), et tout est appliqué. `qcm.py --valider` 0/0.
- **Glossaire** : 9 termes ajoutés (`bisect`, `blame`, `committer`, `detached HEAD`, `pathspec`, `pickaxe`, `premier mauvais commit`, `recherche dichotomique`, `reflog`). Définitions revues : `code de sortie`, `fichier suivi`, `hash` (8 caractères dans `git blame` jusqu'à Git 2.55), `motif`.
- **Chapitre 6 retouché** (signalé par l'expert du QCM) : la leçon 6.3 `premier-commit` dit maintenant que le hash d'un commit dépend aussi de l'auteur, de la date et du message, donc qu'il sera différent chez l'apprenante (Pro Git, « Les objets de Git », fait f19). Modifiés : `premier-commit/lecon.mdx`, `sources.yaml` et `cours/06-git-sur-ton-pc.mdx`. Comme `premier-commit` n'a pas de `journal.md`, la trace est dans le journal du chapitre 8.
- **Pièges notés** : Pro Git en français traduit mal la combinaison `--author` + `--grep` (l'original anglais dit « and ») ; `--follow=merges`, `--since today`, `--max-count-oldest` et `--reset-when-found` n'existent pas dans Git 2.53. Sur ce Mac, chaque appel à Git coûte environ 0,1 s : on compte les appels dans les tests.

## Module 0.2, chapitre 9 (« GitHub ») : complet (26 décembre 2026, commit `d978bd3`)

Produit en parallèle comme les chapitres 7 et 8 : 8 rédacteurs, 8 experts, puis 5 rédacteurs d'exercices et un rédacteur de QCM. Traces dans `fabrication/00-fondations/02-outils/09-github/` :
- `journal.md` du chapitre ;
- `regles-communes.md` (règles 18 à 26 propres à GitHub) ;
- `consignes-exercices.md` ;
- `journal-ex35.md` à `journal-ex39.md` ;
- `relecture-eleve-chapitre-9.md` ;
- `audits/relecture-qcm-expert.md` et `audits/releves-qcm/`.

**Règles propres au chapitre :**
- **Aucune action réelle sur GitHub** (règle 19) : ni compte, ni push vers github.com, ni `gh`, ni ssh vers github.com, et on ne touche jamais `~/.ssh` ni `~/.gitconfig`.
- **Sorties relevées sur des dépôts nus locaux** (règle 20). Un faux `ssh` passé par `GIT_SSH_COMMAND` lance `git-upload-pack` ou `git-receive-pack` en local : Git affiche ainsi lui-même `To github.com:…`.
- **Libellés de l'interface** en anglais, entre « », sans gras (règle 21). L'interface est datée une fois par leçon.
- **Comptes fictifs** vérifiés absents de GitHub (règle 22) : `koffi-kara-exemple`, `aicha-kara-exemple`, `cooperative-kara-exemple`.
- **Clé `ecdsa -b 384`** (règle 23), comme dans la doc de GitHub au 26 décembre 2026. La règle disait d'abord ed25519, écrit de mémoire, puis a été corrigée.
- **`git pull` sur des historiques divergents** : il s'arrête par défaut, et les leçons emploient `--no-rebase` ou `pull.rebase false`.

**Contenu et contrôles :**
- **8 leçons** : `compte-github`, `cle-ssh`, `github`, `branches-distantes`, `fork-pr`, `revue-pr`, `upstream`, `issues`. Chacune fait de 1 971 à 1 999 mots, est relue par un expert (0 bloquant, 33 majeurs en tout), puis corrigée. Toutes passent `contenu.py --executer` à 0/0 et `sources.py` à 0 bloquant.
- **Cadre et assemblage** : `cadre.mdx` (un seul `Vocabulaire`) et `cours/09-github.mdx` (≈ 17 800 mots, 19 `<Erreur>`), avec 8 SVG dans `assets/`. `contenu.py --executer` donne 0/0, et `visuel.py 0.2 --chapitre 9` aussi.
- **Relecture Awa** : 0 bloquant, 10 gênants, 10 mineurs, tout appliqué. Cela a ajouté la voie TOTP sans smartphone (FreeOTP, KeePassXC pas à pas), la fusion et la suppression de branche pas à pas, et des exemples qui ne règlent plus rien chez l'apprenante.
- **5 exercices**, contrôlés avec `check.py --production`, un par un, sous une charge de 2 à 4 :

  | Exercice | Dossier | Contenu | Durée | Mutants détectés |
  | --- | --- | --- | --- | --- |
  | `ex35` | `35-publier-son-depot` | URL HTTPS → SSH, premier push avec `-u` | 8,9 s | 97 % |
  | `ex36` | `36-branches-distantes` | avance et retard après `fetch`, branche d'un collègue avec suivi | 13,6 s | 71 % (alerte gardée, survivants équivalents) |
  | `ex37` | `37-contribuer-par-fork` | branche, commit, push vers le fork | 16,0 s | 88 %, après un test ajouté où Git refuse le push |
  | `ex38` | `38-garder-son-fork-a-jour` | `upstream`, `--ff-only`, push | 14,6 s | 89 % |
  | `ex39` | `39-issues-et-pull-requests` | pur Python : mots-clés de fermeture, rubriques d'un rapport de bug | 0,6 s | 92 %, puis 100 % après correction de `check.py` |

- **QCM** `qcm/09-github.yaml` : 20 questions, de `0.2-q124` à `0.2-q143`. Relecture expert : 1 bloquant (q128, le code 255 seul ne prouve pas un refus de GitHub), 4 majeurs (dont une sortie retouchée à la main en q134), 8 mineurs. Tout est appliqué et les relevés sont neufs. `qcm.py --valider` donne 0/0.
- **Leçon 9.3 retouchée** sur une remarque de l'expert du QCM. Si le README a été coché à la création, `git pull --no-rebase` échoue (`refusing to merge unrelated histories`). La leçon a maintenant un `<Erreur>` relevé, avec `--allow-unrelated-histories`.
- **Glossaire** : 15 termes ajoutés (adresse noreply, branche amont, branche de suivi à distance, clé SSH, codes de récupération, dépôt nu, draft pull request, fetch, mot-clé de fermeture, passphrase, personal access token, remote, squash, TOTP, upstream). `fork`, `pull request` et `label` sont mis à jour.
- **Défaut d'outil corrigé** : dans `outils/check.py`, `visit_Return` créait un faux mutant `return None` → `return None`, d'où 3 faux survivants dans ex39. Corrigé le 26 décembre 2026 avec l'accord du mainteneur : ex39 passe maintenant à 36/36.

## Module 0.2, chapitre 10 (« Automatiser avec GitHub ») : complet (26 décembre 2026), commité et poussé

Même méthode en parallèle. Traces dans `fabrication/00-fondations/02-outils/10-automatiser-avec-github/` : `journal.md`, `regles-communes.md` (règles 27 à 38), `consignes-exercices.md`, `journal-ex40.md` à `journal-ex43.md`, `relecture-eleve-chapitre-10.md`, `audits/`.

- **Aucune action réelle sur GitHub** (règle 19) : les exécutions, le badge et l'interface sont décrits d'après la documentation.
- **5 leçons** : `github-actions`, `github-pages`, `proteger-depot`, `workflow-tests`, `dependabot`. Experts : 1 bloquant, 22 majeurs, 47 mineurs. Awa : 0 bloquant, 4 gênants, 9 mineurs. Tout est appliqué, sauf un refus partiel en 10.4 (nom d'un step).
- **Chapitre assemblé** (≈ 16 500 mots avec `wc`) : `contenu.py --executer` et `visuel.py` à 0 bloquant, 0 alerte ; `sources.py` à 0 bloquant.
- **Faits fixés** (décembre 2026) : `actions/checkout@v7`, `actions/setup-python@v7`, `ubuntu-latest` = Ubuntu 26.04, `python-version: "3.14"` entre guillemets. `verifier-site.yml` et `tests.yml` coexistent.
- **4 exercices**, contrôlés un par un :

  | Exercice | Dossier | Durée | Mutants détectés |
  | --- | --- | --- | --- |
  | `ex40` | `40-lire-un-workflow-et-son-badge` | 1,1 s | 100 % |
  | `ex41` | `41-publier-et-proteger` | 1,3 s | 100 % |
  | `ex42` | `42-tester-a-chaque-push` | 1,0 s | 97 % (survivant équivalent) |
  | `ex43` (exercice clé) | `43-ton-premier-badge-vert` | 11,2 s | 95 % (survivants équivalents) |

- **Exercice clé** : trois fonctions vérifiées hors ligne, puis un parcours guidé sur le vrai fork, sur la branche `mes-exercices`. `mon_badge.py` relie les deux. La couleur du badge ne se vérifie pas hors ligne : l'énoncé le dit.
- **QCM** `qcm/10-automatiser-avec-github.yaml` : `0.2-q144` à `0.2-q163`, relu par l'expert (0 bloquant, 4 majeurs, 6 mineurs), corrigé, 0/0. La limite d'un test vert n'a pas de question.
- **Glossaire** : 16 termes ajoutés, dont « CI ».
- **Outil** : `outils/contenu.py` ignore les images montrées dans du code (accord du mainteneur), avec un test.
- **Consignes** : défauts 25 à 28 de `redaction.md`, ajouts dans `exercice.md` et `qcm.md`.

## Les 17 fiches manquantes : écrites et relues (26 décembre 2026), à valider par le mainteneur

Demande du mainteneur : créer toutes les fiches manquantes pour que chaque titre de `/commencer` soit cliquable. Tous les modules du programme ont maintenant une fiche.

- **Fiches** : 2.6, 3.12, 3.13, 5.4, 5.5, 5.6, 6.1, 6.4, T.1 à T.4 (`10-transversaux/`), tracks A à E (`11-specialisations/`). Chacune a été relue par un `relecteur-expert` indépendant, puis corrigée par son auteur. Liens vérifiés ; `contenu.py` 0 bloquant.
- **État** : `statut: brouillon`, case 1 du circuit non cochée. Aucune production (exercices, leçons) ne commence avant la validation du mainteneur.
- **Rien n'a été exécuté** : mémoire, durées et tailles sont des valeurs visées ou lues sur des pages, à mesurer à l'étape 2.
- **Plateforme** : `fiches.ts` lit `10-transversaux` et `11-specialisations` ; T et A à E ont un lien ; 6.1, T et A à E n'ont pas de QCM de module. Contrôlé sur un build complet : 108 modules cliquables, aucun lien mort, rien ne déborde sur téléphone. Le serveur `npm run dev` garde les fiches en mémoire : le relancer après l'ajout d'une fiche.

Décisions à prendre par le mainteneur (le détail est dans « Points à vérifier » de chaque fiche) :

1. **Track B** : le SLO « P95 < 500 ms » vise-t-il la réponse entière (lecture retenue) ou le premier token ?
2. **Track C** : il demande 5.1, 5.4 et 5.5, alors que le programme ouvre les tracks après l'étape 4.
3. **T.1** : la contribution majeure de la consolidation 2 compte-t-elle pour l'étape 4 ? Le correctif du projet 5 compte-t-il pour l'étape 5 ?
4. **T.2** : le programme utilise `reviews/` pour les relectures écrites par l'apprenant et pour les revues humaines reçues.
5. **T.3** : nombre de synthèses et de présentations demandées (minimum proposé dans la fiche).
6. **5.4 et 5.5** : le mini-projet qui permet de sauter ces modules n'est pas décrit dans le programme.
7. **6.1** : si l'utilisateur réel abandonne, refaire deux semaines d'usage (règle ajoutée). Le README de l'étape 6 place le capstone dans `projet/`, la fiche dans `01-projet-capstone/`.
8. **5.6** : sens de « moins de 5 % de perte » et de la quantification dans le TP.
9. **3.12** : environ 2,1 Go de téléchargements pour l'exercice clé, sur deux semaines.
10. **Recoupements** : 2.6 et 2.7 ; D et 5.6 ; C avec 5.4 et 5.5. Fiches 3.6 et 9.2 à relire avec la version 2026-07-28 de MCP ; 5.1 avec l'édition 2026 de l'OWASP LLM Top 10.
11. **Glossaire** : ajouter les termes des 17 fiches avant d'écrire les cours ; trancher « modèle vision-langage » (A ou B).

## Module 0.2 : étape 8 terminée (27 décembre 2026)

- QCM des chapitres 1 à 6 relus par trois `relecteur-expert`, puis corrigés par d'autres agents. 4 bloquants : q030, q054, q067, q082. Rapports : `audits/relecture-qcm-expert.md` de chaque chapitre.
- Erreurs corrigées aussi dans les leçons 1 (`find`), 4 (`cron`, `scp`), 5 (tableaux Markdown, réglages, touches Mac) et 6 (tag), et dans l'exercice 21.
- Leçon pour la suite : un QCM se relit avec le chapitre. Beaucoup de questions reprenaient les exemples du cours, ce que `consignes/qcm.md` interdit.
- Jamais essayé sous Ubuntu : les commandes ont été rejouées sur un Mac ou vérifiées dans la documentation et le code source.

## Module 0.3, chapitre 1 (« Tester avec pytest ») : complet (27 décembre 2026), en attente du mainteneur

- 8 leçons (1.1 à 1.8, ≈ 14 500 mots), cadre, 8 schémas, 5 exercices, QCM de 18 questions. Traces, journaux et relectures : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/`.
- Expert : 0 bloquant sur les 8 leçons et sur le QCM. Awa : 0 bloquant, 3 gênants, 7 points de confort ; corrigés, sauf un point refusé (journal du chapitre).
- Exercices : l'apprenante écrit des tests, jugés sur un code juste et sur des versions fausses. Outil commun `lancer_tests.py`, copié dans `tests/` de chaque exercice : toute correction se recopie dans les cinq.
- Contrôle de production, avec un lanceur de session qui joue les mêmes cas trois à la fois et compte les dépassements de temps à part (aucun) :

| Exercice | Durée de la solution | Versions fausses détectées | Réponses bidon acceptées |
| --- | --- | --- | --- |
| ex01 | 13,2 s | 24 / 24 | 0 / 45 |
| ex02 | 10,1 s | 30 / 33 (3 équivalentes) | 0 / 89 |
| ex03 | 10,0 s | 24 / 28 (4 équivalentes) | 0 / 56 |
| ex04 | 6,2 s | 20 / 20 | 0 / 83 |
| ex05 | 3,4 s | 35 / 37 (2 équivalentes) | 0 / 36 |

- Rien n'a été essayé sous Ubuntu : relevés faits sur un Mac, Python 3.14 et pytest 9.0.3.
- Pour le chapitre 2 : reprendre `regles-communes.md` (fil rouge, version B de `fees.py`), et la préparation courte des leçons 1.3 à 1.8.

## Module 0.3, chapitre 2 (« Des tests utiles ») : complet (27 décembre 2026), en attente du mainteneur

- 8 leçons (2.1 à 2.8), cadre, 8 schémas, 5 exercices, QCM de 18 questions (q19 à q36). Traces, journaux et relectures : `fabrication/00-fondations/03-qualite/02-des-tests-utiles/`.
- Expert : 0 bloquant sur les 8 leçons et sur le QCM (6 questions réécrites). Awa : 0 bloquant, 3 gênants, 6 mineurs ; corrigés, sauf la préparation répétée, gardée.
- `pytest-cov` 7.1.0 est installé par l'apprenante en leçon 2.1 (≈ 290 Ko). Aucun test d'exercice ne s'en sert. L'ajouter ou non à `outils/requirements.txt` : décision du mainteneur, utile pour l'exercice clé ex33.
- Contrôle de production (lanceur de session, aucun dépassement de temps) :

| Exercice | Durée de la solution | Versions fausses détectées | Réponses bidon acceptées |
| --- | --- | --- | --- |
| ex06 | 6,9 s | 37 / 44 (7 équivalentes) | 0 / 67 |
| ex07 | 4,4 s | 22 / 22 | 0 / 96 |
| ex08 | 3,5 s | 37 / 43 (6 équivalentes) | 0 / 71 |
| ex09 | 4,2 s | 18 / 18 | 0 / 68 |
| ex10 | 3,2 s | 45 / 58 (13 équivalentes) | 0 / 36 |

- Awa n'a pas fait les exercices 06 à 10 : ils étaient encore en écriture.
- Rien n'a été essayé à la main sous WSL : relevés faits sur un Mac.

## Module 0.3, chapitre 3 (« Déboguer ») : complet (27 décembre 2026), en attente du mainteneur

- 5 leçons (3.1 à 3.5), cadre, 5 schémas, 3 exercices (ex11 à ex13), QCM de 15 questions (q37 à q51). Traces, journaux et relectures : `fabrication/00-fondations/03-qualite/03-deboguer/`.
- Expert : 0 bloquant sur les 5 leçons et sur le QCM. Awa : 0 bloquant, 1 important, 8 mineurs, tous corrigés ; exercices 11 à 13 réussis.
- Contrôle de production : ex11 24 / 24, ex12 21 / 21, ex13 32 / 32 versions fausses détectées ; 0 réponse bidon acceptée sur 212.
- Sorties rejouées en Python 3.14 et 3.12 (la version d'Ubuntu 24.04).
- **L'interface de VS Code n'a pas été essayée** : 15 gestes à faire par le mainteneur, liste dans `debogueur/audits/relecture-1-expert.md` (section « Gestes à essayer »). Rien n'a été essayé sous WSL.
- Leçons 3.2 et 3.5 : presque aucune marge sous 1 900 mots ; tout ajout demande une coupe.

## Module 0.3, chapitre 4 (« Mesurer les performances ») : complet (27 décembre 2026), en attente du mainteneur

- 5 leçons (4.1 à 4.5), cadre, 5 schémas, 3 exercices (ex14 à ex16), QCM de 15 questions (q52 à q66). Traces, journaux et relectures : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/`.
- Expert : 1 bloquant de format en 4.2, corrigé ; 0 bloquant sur le QCM. Awa : 0 bloquant, 1 important, 9 mineurs ; exercices 14 à 16 réussis.
- Aucun exercice ne juge une durée : ils comptent des lectures et des opérations, donc ne dépendent pas du PC.
- **Durées** : ce PC se bride après 40 s de calcul. Pour relever une durée, arrêter les agents, attendre une vitesse de 97 % ou plus (`pmset -g therm`), et faire des pauses (modèle : `profiler-code/audits/scripts/releves.py`).
- Leçons 4.3 et 4.4 : presque aucune marge sous 1 900 mots.

## Tâche suivante

1. **Mainteneur** : relire les chapitres 1 à 4 du module 0.3 sur la plateforme, et essayer les 15 gestes VS Code de la leçon 3.2.
2. **Chapitre 5 du module 0.3** (« Un code lisible ») : à lancer dans une conversation neuve, sur demande du mainteneur. Reprendre `regles-communes.md` du chapitre 4.
3. **Mainteneur** : relire et valider le module 0.2 (étape finale du circuit). Sa fiche reste en brouillon tant que son vocabulaire n'est pas complété.
4. **Essayer `0.2-ex43` en vrai** : fork, activation d'Actions, push, badge. Personne ne l'a fait.
5. **`outils/check.py`, avec l'accord du mainteneur** : compter les dépassements de temps à part (aujourd'hui, ils passent pour des versions fausses détectées), et jouer les versions fausses trois à la fois. Pour les exercices du 0.3, cela ramène le contrôle de plus de 18 minutes à 3 à 8 minutes. Sans cela, le workflow sera long pour ces cinq exercices.
6. Validation des modules 0.0 et 0.1 par le mainteneur (inchangé).
7. Validation des 17 nouvelles fiches par le mainteneur (section ci-dessus).

## Aperçu sur la plateforme

- `plateforme/demo/zz-familles/` (id « familles », un chapitre par leçon) et `zz-apercu/` (0.0), non commités, construits par le script `apercu.py` du dossier temporaire de la session (à recréer si perdu : il copie chaque `lecon.mdx` et son `assets/` dans un module de démonstration).
- `cd plateforme && npm run dev -- -p 3000` puis http://localhost:3000/cours/familles
- Tests visuels : `python outils/production/visuel.py plateforme/demo/zz-familles`

## Points ouverts pour le mainteneur

- Glossaire : catégories de « modèle » (B) et « injection de prompt » (B) à confirmer.
- Fiche 0.2 : validée le 25 décembre 2026 ; le journal des relectures ne contient que les chapitres 7 à 10 (chapitres 1 à 6 à y consigner).
- Fiche 0.1 : les cases 2 à 8 du circuit ne sont pas cochées, bien que le journal montre les étapes faites. Fiche 0.2 : toutes les cases sont cochées (27 décembre 2026).
- Longueur : les chapitres 3 (≈ 16 600 mots), 6 (≈ 17 200 mots), 7 (≈ 19 400 mots), 9 (≈ 17 800 mots) et 10 (≈ 16 500 mots) de 0.2 (le chapitre 8 est à ≈ 12 800) dépassent la limite de 16 000 mots par chapitre. À trancher : accepter, ou limiter à 6–7 notions par chapitre.
- Licence des textes complets des pages lues dans `fabrication/pages/` : à décider avant de commiter les nouvelles pages (notamment `a39ff069eb51af11.*`, blog GitHub, tous droits réservés, et `c14759effe5f70c9.*`, page d'interface GitHub inutile).
- Langue des messages de commit écrits par l'apprenant : ajouter une règle à AGENTS.md § 7 ?
- Glossaire : la phrase ajoutée à la définition de `workflow` (module passé de 4.6 à 0.2) est gardée par défaut.
- Chapitre 8 de 0.2 : sur téléphone, le titre « l'option -L » se coupe entre « - » et « L » (cosmétique, non corrigé).
- Chapitre 6 de 0.2 : décorations `(HEAD -> main)` absentes de certaines sorties, domaine d'apparence réelle `kara-karite.tg` dans les exemples et dans l'e-mail de `ex26` (les chapitres suivants utilisent `@example.com`).
- Module 0.1 : les sorties du cours sont celles de Python 3.14 (corrigées le 26 décembre 2026) ; sous une autre version, `contenu.py --executer` signale encore des différences. Contrôler avec Python 3.14, sans environnement virtuel pour le chapitre 19.
- Workflow « Vérifier le contenu » (26 décembre 2026) : Python 3.14, actions en `@v7`, exercices répartis sur 8 machines en parallèle ; une étape rouge n'arrête plus les suivantes. `0.2-ex33` accepte la sortie de `git bisect` d'avant et d'après Git 2.55 (commit `21d4c8a`).
- **Non commité** (26 décembre 2026) : les nouvelles pages de `fabrication/pages/`, qui attendent la décision de licence, et `package-lock.json` à la racine.
- **Chapitre 10 de 0.2, points signalés et non traités :**
  - module 0.1, chapitre 19, vers la ligne 905 : « Par défaut, Ruff vérifie surtout `E` et `F` » est faux avec Ruff 0.17.6 ;
  - PyYAML 6.0.2 se compile à l'installation sous Python 3.14 sur Linux ; une version 6.0.3 ou plus l'éviterait ;
  - le texte du bouton qui active Actions dans un fork n'est dans aucune page lue.
- **Chapitre 9 de 0.2, décisions à prendre :**
  - fiche, ligne du point de contrôle sécurité : `check.py` et les secrets → `git log --stat` et la révocation d'un secret ?
  - vocabulaire de la fiche : 2FA → « double authentification » (B) ; « clé SSH » de A vers B ; « GitHub Actions, CI » à placer sous `fork-pr` ?
  - style des messages de commit (impératif ou non) ;
  - longueur du chapitre (≈ 17 800 mots) ;
  - ligne 777 de 0.0 sur la 2FA, jugée fidèle et non modifiée ;
  - 5 pages de GitHub citées sous deux identifiants ;
  - continuité du fil rouge : l'histoire repart à chaque leçon, et le cadre le dit ;
  - rubrique « Versions » d'ex39, tirée du tableau de la leçon et non de la doc de GitHub.
- Fiche 0.0 : 7 `TODO(vérifier)` restent dans le chapitre 1 (voir le tableau ci-dessus) ; 5 dans la fiche.
