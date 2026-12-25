# Relecture 4 de la leçon pc-pret — 25 novembre 2026

Rapport fusionné : Awa, relecteur expert, analyse du raisonnement. Version relue : brouillons/v4.mdx. **Verdict : corrections locales seulement.** Ne refais ni le plan ni la structure : corrige les points ci-dessous, ligne par ligne, et garde tout le reste. La leçon fait 746 mots : chaque ajout doit être compensé (800 au plus).

## Libellés vérifiés par le pilote sur Windows 10 22H2 en français

Le relecteur expert a lu les textes de l'interface dans les fichiers de Windows 10 22H2 fr-FR (build 19045), le 25 novembre 2026. Ce sont des faits vérifiés : tu peux les écrire **sans renvoi** et lever les `TODO(vérifier)` correspondants, en notant au journal « libellé vérifié par le pilote sur Windows 10 22H2 fr-FR ». Ils ne valent **que pour Windows 10** : pour Windows 11, n'affirme pas qu'ils sont identiques.

- Gestionnaire des tâches : « Plus de détails », onglet **« Performance »** (au singulier, pas « Performances »), « Processeur », « Cœurs : », « Processeurs logiques : », « Virtualisation : » avec les valeurs « Activé », « Désactivé », « Non capable ».
- Paramètres → Système → À propos : « Spécifications de l’appareil », « Mémoire RAM installée », « Type du système », « Spécifications Windows », « Build du système d’exploitation ».
- Valeurs de « Type du système » : « Système d’exploitation 64 bits, processeur x64 », « Système d’exploitation 32 bits, processeur x64 », « Système d’exploitation 32 bits, processeur x86 » (apostrophe typographique).
- Explorateur : « Ce PC », « Périphériques et lecteurs ».

## Corrections obligatoires

1. **« Performances » → « Performance »** (Windows 10). Lever les TODO des libellés de Windows 10 (lignes 25 et 29).
2. **Virtualisation : toutes les valeurs.** « Activé » : bon. « Désactivé » : renvoyer à la leçon « Sous Windows : installer WSL et Ubuntu » (titre exact de la fiche, chapitre 2). « Non capable » : le processeur ne sait pas faire de virtualisation (cas d'un très vieux Core 2 Duo) : PC pas prêt, leçon suivante. Le renvoi de la phrase « la virtualisation permet à WSL de lancer Linux » doit être `microsoft-activer-virtualisation` (fait f29), pas `microsoft-wsl-install`.
3. **Type du système, ligne 27** : supprime « Cette ligne sépare le système du processeur ». Écris : « Cette ligne donne deux informations : ton système (il doit dire 64 bits) et ton processeur (x64 veut dire 64 bits). » Dis que « Système d’exploitation 32 bits, processeur x64 » veut dire : le processeur suffit, mais le système bloque (leçon suivante). La phrase « presque tous les processeurs depuis la 1re génération d'Intel Core, ou un AMD équivalent ; pas un très vieux Core 2 Duo » doit porter le renvoi `[^microsoft-wsl-troubleshooting]` (fait f1).
4. **Règle des 2 cœurs** (AGENTS.md § 4.2 : 2 cœurs acceptés pour **toute** la formation). Ligne 54 : « Ses 2 cœurs sont acceptés : après l'étape 1, les entraînements seront plus lents (Colab ou Kaggle en option). » Tableau : deux lignes séparées : « 2 cœurs → prêt (plus lent après l'étape 1) » et « 4 Go de RAM → prêt aux étapes 0 et 1, 8 Go ensuite ».
5. **macOS, ligne 37** : la liste « macOS 27, Tahoe 26, Sequoia 15 » n'est pas prouvée par la page Apple citée (elle liste aussi Sonoma 14, sans parler des correctifs de sécurité) ; ta citation f53 était coupée juste avant Sonoma. Une nouvelle page a été lue par le pilote : Eclectic Light (14 septembre 2026), qui dit qu'Apple a publié macOS Golden Gate avec des mises à jour de sécurité pour Tahoe 26.7 et Sequoia 15.8. Utilise-la (ajoute le fait à sources.yaml avec sa citation exacte), ne coupe plus une citation pour cacher une partie de la source, et écris « relevé en novembre 2026 » au lieu de « En septembre 2026 ».
6. **Mac d'avant Ventura** : remplace le paragraphe et la parenthèse « (« Préférences Système », TODO…) » par un verdict : « Si ton menu Apple n'a pas « Réglages Système », ton macOS est antérieur à Ventura 13 : il n'est plus suivi, ton Mac n'est pas prêt (leçon suivante). »
7. **Linux** : remplace « VS Code liste Ubuntu Desktop 20.04 et Debian 10 » par un verdict : « Ubuntu 20.04 ou Debian 10, ou plus récent, convient (versions prises en charge par VS Code). » Pour les cœurs et le 64 bits sur Mac et Linux, aucune source : une phrase avec `TODO(vérifier)` plutôt qu'un silence.
8. **Termes** : une demi-phrase chacun, à leur première apparition : build (« le numéro précis de ta version de Windows : plus il est grand, plus Windows est récent »), 64 bits, VS Code (le logiciel où tu écriras ton code), Colab et Kaggle (des sites qui prêtent gratuitement un ordinateur plus puissant ; présentés plus tard), GNOME, distribution. La RAM « stocke les programmes ouverts » (plus clair que « mémoire active »).
9. **Build** : dire de comparer les 5 premiers chiffres à 19041, et de ne pas les confondre avec « 22H2 ». C'est une règle de la formation : **sans renvoi**.

## Corrections de forme

10. Ligne 3 : « avant de dépenser son forfait, pour ne pas télécharger 1,5 Go sur un PC qui ne pourra pas s'en servir » ; préciser que rien ne se télécharge dans cette leçon.
11. « Tout au vert » → « Tous les points sont bons ». « Windows 10 … est prêt » → « est accepté », avec un seul « conseillé » par phrase.
12. Placer le renvoi vers la leçon suivante aussi à la fin de la partie Windows (une lectrice Windows peut sauter Mac et Linux).
13. Retire de `sources.yaml` les 4 sources inutilisées (microsoft-windows-update, microsoft-fin-support-windows10, microsoft-windows10-esu, apple-compatibilite-macos27) : elles servent à pc-pas-pret.
14. Journal : ajoute la table des affirmations (consigne de rédaction). N'écris aucun chiffre ni aucune conformité que tu n'as pas mesurés.
