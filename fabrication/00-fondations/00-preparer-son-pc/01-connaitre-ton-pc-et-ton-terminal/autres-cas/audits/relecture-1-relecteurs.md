# Relecture 1 de la leçon autres-cas — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Les renvois sont fidèles pour la plupart des faits, et le format MDX est conforme. Le cas Windows avec 4 Go et 2 cœurs est clair pour Awa. **Verdict : non relue** (5 bloquants, 10 majeurs). Une seule correction est prévue : traite tout. Tu ne peux pas lire de nouvelle page dans cette correction.

## Décision de portée (pilote, 26 novembre 2026)

La leçon dépasse encore 800 mots (environ 870) et le style télégraphique revient. Cause : elle essaie d'écrire des procédures complètes pour Mac et pour Linux. **Change de portée** : la leçon aide à **décider** et à éviter les risques ; pour le pas-à-pas, elle renvoie à la page officielle déjà lue (lien Markdown).

- Pour chaque système : comment savoir si tu es prête (seuil clair), le verdict, et les précautions qui évitent une perte (fichiers, forfait, mise à jour interrompue). Les clics détaillés de Time Machine et de la mise à niveau d'Ubuntu restent sur les pages Apple et Ubuntu : « suis les étapes de la page … ».
- Phrases complètes, niveau B1. 800 mots au plus, bloquant.

## Bloquant

1. **Seule copie sur un support emprunté (l.17, 29, 51, 68).** Quand Awa rend le disque, ses fichiers partent avec. Règle de la formation : « Si le disque est emprunté, garde une deuxième copie de tes fichiers importants avant de le rendre (un autre support, ou un proche). » Aligne l'exemple et la solution.
2. **Time Machine : condition perdue (l.9).** f8 : un disque d'« au moins deux fois la capacité de stockage de votre Mac ». Rétablis-la ; une clé USB ne suffit presque jamais. Time Machine peut effacer tout le disque (f12) : son propriétaire doit d'abord récupérer ses fichiers. Pour une simple sauvegarde, une copie à la main sur un disque (comme sous Windows) suffit : propose-la aussi.
3. **Linux « trop ancien » non défini (l.27, 33).** Seuil : plus ancien qu'Ubuntu 20.04 ou Debian 10 (ou glibc plus ancienne que 2.28, f27) ; écris « 20.04 **ou plus récent** ». Ordre : d'abord la mise à niveau ; si elle échoue, la règle du Mac trop ancien (essayer les étapes 0 et 1 ; sinon un autre ordinateur, proche ou école). Retire « sans installer Linux dessus » côté Linux. Retire la glibc (Awa ne sait pas la lire) ou dis comment la lire, si une page lue le dit. Fedora et RHEL (f27) : une phrase.
4. **Mise à niveau d'Ubuntu : version cible et répétition (l.31, 53, 68).** Rétablis la condition de la page lue : « From a very outdated release, you might have to repeat the upgrade process several times ». Définis « mise à niveau » (passer à une nouvelle version) face à « mise à jour ». Ubuntu 20.04 n'est plus en support standard depuis le 31 mai 2025 (relevé par le relecteur le 26 novembre 2026, sources non lues) : n'écris pas « prêt » sans réserve en 20.04 ; écris `TODO(vérifier): fin du support standard d'Ubuntu 20.04` si tu n'as pas de page. Brice continue de version LTS en version LTS si la page lue le permet. Le nom français de « Software Updater » : le relecteur pense « Gestionnaire de mises à jour », sans preuve : garde `TODO(vérifier): libellé français`.
5. **Vieux Mac avant Ventura (l.9, 19).** C'est le cas que la leçon doit traiter. Pour la mise à jour avant Ventura, le chemin reste `TODO(vérifier)` (la page 102662 a bien été lue, voir `pages.yaml`, mais ne contient pas « Préférences Système » : corrige ton journal, qui la dit non lue). Pour la sauvegarde, la copie à la main sur un disque marche sur toutes les versions.

## Majeur

6. **Cœurs (l.39, 46), contraire à AGENTS.md § 4.2.** Avec 2 cœurs, on suit tout le parcours, plus lentement ensuite (Colab ou Kaggle en option). Avec 4 Go de RAM, les étapes 0 et 1 ; ensuite 8 Go sont nécessaires : faire les parties lourdes sur Colab ou Kaggle (gratuits, en ligne, compte requis), ou ajouter de la RAM si le PC le permet, aucune voie imposée, l'achat jamais obligatoire. Sépare les deux verdicts. « Entraînements » : explique en une demi-phrase ou dis « les calculs lourds ».
7. **Verdict « pas prête » absent (l.45-47, cadrage § 5).** Moins de 40 Go libres après le ménage, Linux non mis à niveau, Mac bloqué sur une version non suivie : pour chacun, quoi conclure et quoi faire.
8. **Versions de macOS suivies (l.21-23).** Nomme-les : « en novembre 2026, VS Code suit en général macOS 27, Tahoe 26 et Sequoia 15 » (VS Code : « typically the latest release and the two previous » ; Apple 127255 et 108382). Remplace « il n'est plus compatible » par « ton Mac ne peut pas aller plus loin » (f6), et rétablis « vérifie de nouveau avec Rechercher les mises à jour ».
9. **Exemple Kadiatou (l.51)** : avec Ventura 13, son Mac n'est pas suivi par VS Code. Dis vers quelle version elle va (et que son Mac l'accepte), sinon applique la règle du Mac trop ancien.
10. **Mise à jour de macOS (l.19)** : le mot de passe administrateur est demandé (108382) ; l'écran peut rester vide plusieurs fois et le Mac redémarrer (f5) : « n'éteins pas le Mac ». Branche-le sur secteur (comme pour Ubuntu). Cite « Mise à jour de logiciels » (fonction) et « Mise à jour logicielle » (panneau).
11. **40 Go (l.17, 29, 51)** : « jusqu'à avoir 40 Go libres en tout ».
12. **Tailles des mises à jour macOS et Ubuntu** : pas de taille lue. Règle de la formation, sans renvoi : « elles font souvent plusieurs Go : fais-les seulement avec une connexion qui n'utilise pas ton forfait ». Retire ces TODO de taille.
13. **Autres distributions et bureaux (l.27, 29)** : une phrase claire : « Sur une autre distribution ou un autre bureau, les menus changent : cherche la page d'aide officielle de ta distribution », sans TODO visible.
14. **Colab ou Kaggle (l.37)** : « les parties lourdes », « aucune voie n'est imposée », et le compte demandé (Google pour Colab) seulement si une page lue le dit, sinon « un compte gratuit ».
15. **Recouvrement** avec la leçon `mettre-a-jour-systeme` du chapitre 2 : ici, seulement ce qui décide si le PC est prêt ; renvoie à cette leçon pour les mises à jour courantes.

## Mineur

16. « Vide Téléchargements » (l.17) : trie d'abord, puis supprime ce qui est inutile.
17. GNOME (l.29) : Maj+Suppr efface sans passer par la Corbeille (page 983c3eb…) : préviens.
18. « Interactive », « intermédiaire », « LTS (suivie longtemps) » (l.31) : explique ou retire.
19. Deux sources listées mais jamais citées (`apple-compat-macos-26`, `apple-time-machine-guide`) : cite-les ou retire-les de `sources.yaml`.
20. « Ajoute de la RAM si possible » : comment savoir si c'est possible (`TODO(vérifier)` ou « demande au vendeur ou au fabricant, sans t'engager à acheter »).
