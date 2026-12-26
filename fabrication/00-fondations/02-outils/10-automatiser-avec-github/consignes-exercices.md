# Consignes communes aux exercices 0.2-ex40 à ex43 (chapitre 10, « Automatiser avec GitHub »)

Décidées par l'intégrateur le 26 décembre 2026. **Lis d'abord**
`../08-enqueter-avec-git/consignes-exercices.md`, puis `../09-github/consignes-exercices.md` : elles
s'appliquent toutes (ordre, isolation de Git, tests solides, mutants, contrôles), avec ces changements.
Suis aussi `outils/production/consignes/exercice.md` et `regles-communes.md` de ce chapitre.

- **Objectif** : `objectifs: [O6]`. Trace : `10-automatiser-avec-github/journal-exNN.md`.
- **Aucun réseau, aucun GitHub.** Les tests lisent des fichiers YAML et Markdown et, pour ex43, des
  dépôts nus locaux. Aucune action réelle sur GitHub.
- **YAML** : PyYAML (`yaml.safe_load`, jamais `yaml.load`) est installé avec les outils de la
  formation (`outils/requirements.txt`). Awa ne l'a pas étudié : l'énoncé l'explique en deux phrases,
  et le starter fournit déjà la fonction de lecture. Elle règle le piège `on:` → `True` (YAML 1.1) ;
  l'énoncé dit pourquoi.
- Jamais un faux secret au format d'une vraie clé.

| Exercice | Dossier | Notions | Idée |
| --- | --- | --- | --- |
| 0.2-ex40 | `40-lire-un-workflow-et-son-badge` | `github-actions` | Une fonction qui résume un workflow (events, jobs, actions utilisées avec leur version) ; une fonction qui construit le Markdown du badge à partir du compte, du dépôt, du nom de fichier et, en option, de la branche. |
| 0.2-ex41 | `41-publier-et-proteger` | `github-pages`, `proteger-depot` | Une fonction qui donne l'adresse du site Pages (cas `<compte>.github.io`, minuscules) ; une fonction qui dit si le dossier source a une page d'entrée au bon niveau ; une fonction qui liste les étapes d'un workflow où une valeur sensible est écrite en clair au lieu de `${{ secrets.NOM }}` (règle précise donnée par l'énoncé). |
| 0.2-ex42 | `42-tester-a-chaque-push` | `workflow-tests`, `dependabot` | Une fonction qui liste les défauts d'un workflow de tests (`checkout` absent ou après l'installation, version de Python non écrite comme un texte, tests absents, `pull_request` absent) ; une fonction qui liste les défauts d'un `dependabot.yml` (`version` différente de 2, écosystème manquant, intervalle absent). |
| 0.2-ex43 | `43-ton-premier-badge-vert` | tout le chapitre et `fork-pr`, `upstream` | **Exercice clé.** Voir ci-dessous. |

## Exercice clé ex43

Partie automatique, sans réseau, que `check.py` valide :
1. une fonction qui produit le texte du workflow `mes-exercices.yml` : à chaque push sur la branche
   `mes-exercices`, il lance `python outils/check.py` sur la liste d'exercices donnée ;
2. une fonction qui produit le Markdown du badge de ce workflow pour cette branche ;
3. une fonction qui vérifie, sans réseau, un clone local prêt : `origin` est le fork de l'apprenante
   (pas `DelRoos`), `upstream` est le dépôt d'origine, la branche `mes-exercices` est poussée
   (`origin/mes-exercices` au même commit que la branche locale), le fichier de workflow est suivi
   par Git ; elle renvoie la liste des points qui manquent.

Partie réelle, guidée pas à pas dans l'énoncé : fork, activation d'Actions, push, badge vert. Le
badge ne peut pas être vérifié hors ligne : l'énoncé le dit, donne la liste à cocher, et explique
quoi faire si le badge est rouge ou absent. **Attention** : `.github/workflows/verifier.yml` du dépôt
de la formation (lis-le) se lance sur un push vers `main` et sur les PR. L'apprenante travaille donc
sur `mes-exercices`, ne pousse pas ses exercices sur `main` et n'ouvre pas de PR vers le dépôt
d'origine. L'énoncé dit aussi que le travail des exercices vit dans `starter/`, et que le fork est public.

## Précisions après les relectures expert — 2026-12-26

- Noms fixés par les leçons : `verifier-site.yml` (job `verifier`, 10.1), `tests.yml` (job `tests`, 10.4), qui coexistent.
- La leçon 10.4 ne donne plus le workflow de `mes-exercices` : l'énoncé d'ex43 dit lui-même que les packages sont dans `outils/requirements.txt`, et que `check.py` renvoie 0 (réussi), 1 (échec) ou 2 (mauvais chemin).
- `check.py` a été essayé dans un clone neuf avec Python 3.14.8 : l'installation et les codes de sortie sont corrects.
- Employer « step », pas « étape », pour un élément d'un job.
