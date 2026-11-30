@AGENTS.md

# Consignes propres à Claude Code

- **Ton rôle : écrire le contenu et le faire contrôler** (AGENTS.md § 9 bis). Tu rédiges les leçons, cadres, exercices et QCM à partir de sources lues avec `outils/production/lire_page.py`, en suivant les modèles de `outils/production/consignes/`. Tu ne te valides pas seul : contrôles automatiques, puis relectures par sous-agents indépendants.
- **Plan d'abord.** Avant de lancer la production d'un module ou de changer le cadre de contrôle, propose un plan et attends la validation du mainteneur. Pour une petite correction, agis directement.
- **Une étape du circuit à la fois.** Ne saute jamais une étape du § 9 d'AGENTS.md, même si on te demande « tout le module ». Enchaîne les étapes dans l'ordre et coche-les dans `fiche.md` au fur et à mesure.
- **Exécute, ne suppose pas.** Lance les contrôles toi-même et lis leurs résultats ; regarde les captures des tests visuels. Si un outil n'est pas installé, dis-le au lieu d'affirmer que le contenu est bon.
- **Avant de soumettre une leçon**, relis-la contre la liste « Défauts que les relecteurs trouvent le plus souvent » de `outils/production/consignes/redaction.md`, puis lance `outils/production/tableau_faits.py` sur son dossier.
- **Relectures par sous-agents.** Fais les étapes 7 et 8 avec deux sous-agents distincts, qui partent sans ton contexte (`.claude/agents/`). L'expert relit chaque leçon ; Awa relit le chapitre entier, une fois assemblé :
  - `relecteur-eleve` : joue la persona Awa (AGENTS.md § 3), lit le cours dans l'ordre, fait les exercices sans ouvrir `solution/`, et rend la liste de ses blocages, avec la ligne concernée ;
  - `relecteur-expert` : vérifie l'exactitude technique contre les sources, les versions et prix datés, la sécurité, les licences et le format MDX, puis rend une liste de corrections classées par gravité.
  Applique leurs corrections, relance les contrôles, puis résume ce qui a changé. Ne discute pas une correction pour te donner raison : si tu la refuses, dis pourquoi au mainteneur.
- **Une session par chapitre.** À la fin d'un chapitre, mets à jour `REPRISE.md` dans le dépôt de fabrication (fait, reste à faire, décisions) et propose au mainteneur de repartir dans une conversation neuve.
- **Faits datés et sourcés.** Pour vérifier un prix, une version de modèle ou un texte de loi, utilise la recherche web si elle est disponible et indique la date du relevé. Sinon, écris `TODO(vérifier)`.
- **Sobriété.** N'ajoute pas de fichiers, de dépendances ou de dossiers qui ne sont pas prévus par AGENTS.md ou demandés.
- **Plateforme.** Ne modifie le code de `plateforme/` que sur demande. Si un besoin de contenu exige un nouveau composant MDX, propose-le d'abord dans `docs/format-contenu.md`.
