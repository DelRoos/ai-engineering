# Relecture 1 de la leçon pc-pret — 25 novembre 2026

Rapport fusionné : relectrice débutante (Awa), relecteur expert, analyse du raisonnement. Version relue : brouillons/v1.mdx.

## Bloquant

1. **L'objectif O1 n'est pas atteint.** La leçon annonce qu'on vérifie la RAM et le processeur, mais ne dit jamais où les lire (Windows, Mac), ni où lire l'espace disque sous Ubuntu. Le mini-exercice ne fait relever ni la RAM ni le processeur. Cause : la page Microsoft sur les caractéristiques de l'appareil a répondu 404, et la question est restée sans source, sans `TODO(vérifier)` dans le texte.
2. **Les exigences de la formation manquent et sont contredites.** « Un PC modeste suffit » et « 1 Go de RAM » (minimum de VS Code) laissent croire que 1 Go suffit. La formation exige un processeur 64 bits 4 cœurs, 8 Go de RAM (4 Go suffisent pour les étapes 0 et 1), 40 Go de disque libre ; la fiche conseille 8 Go sous Windows avec WSL et VS Code ouverts, et environ 1,5 Go de téléchargements. Ajouter un encadré « Ce que demande la formation », avec ces seuils présentés comme règles du parcours (sans renvoi), et distinguer clairement « minimum de VS Code » et « minimum de la formation ». L'exemple de Moussa et le mini-exercice doivent utiliser ces seuils (combien d'espace libre il faut sur `C:`).

## Majeur

3. **Seuil WSL déformé.** La page « Installer WSL » dit que Windows 10 version 2004 (build 19041) ou Windows 11 est requis **pour utiliser la commande d'installation simplifiée** ; pour les versions antérieures, elle renvoie à l'installation manuelle. La page de dépannage donne build 18362 pour WSL 2. Écrire ce que disent vraiment les sources, ou présenter 19041 comme le choix de la formation. Ne citer `vscode-requirements` que pour le 64 bits, jamais pour un build.
4. **« WSL s'exécute uniquement sur `C:` » est faux tel quel** : la source dit « votre lecteur système (en général, il s'agit de votre lecteur C:) », dans le contexte d'une erreur précise. Garder le « en général ».
5. **Compression de `C:` : le renvoi contredit sa source.** La page Microsoft sur l'espace disque *propose* de compresser le lecteur système. Écrire : Microsoft propose de compresser `C:` pour gagner de la place ; ne le fais pas, car les disques virtuels de WSL 2, rangés sur `C:`, doivent rester décompressés (page de dépannage WSL). En mots simples pour Awa.
6. **Chemins de menus faux ou périmés** : « Paramètres → Mises à jour → Rechercher les mises à jour » n'existe sous ce nom ni sous Windows 10 ni sous Windows 11 (Windows 10 : Mise à jour et sécurité → Windows Update ; Windows 11 : Windows Update — à sourcer). Le chemin Ubuntu vient d'une page sur Ubuntu 14.04 (Unity) : trouver une source GNOME/Ubuntu récente (« À propos ») ou écrire `TODO(vérifier)`. Sur Mac, donner le chemin complet de « Mise à jour de logiciels ».
7. **Cas d'échec majeur absent : la virtualisation désactivée dans le BIOS/UEFI** (première cause d'échec de WSL 2 sur un PC d'occasion, erreur 0x80370102). Montrer comment la vérifier sans terminal (Gestionnaire des tâches → Performances → Processeur → « Virtualisation »), à sourcer.
8. **Termes non définis** à leur première apparition : numéro de build, architecture 32/64 bits, SLAT, WSL et WSL 2, Linux, double démarrage, terminal, VS Code. « Build » a déjà un autre sens dans `docs/glossaire.md` (module 0.2) : préférer « numéro de version (build) » et l'expliquer. SLAT : dire simplement quels processeurs conviennent (« la plupart des processeurs récents ; pas les Core 2 Duo »), et `TODO(vérifier)` pour une date.
9. **Dire comment ouvrir** Paramètres (Windows + I, ou menu Démarrer puis roue dentée) et l'Explorateur de fichiers (Windows + E).
10. **Le mini-exercice demande « quoi corriger » mais la solution du PC 2 dit seulement « non prêt ».** Dire ce qui se corrige par une mise à jour gratuite (le numéro de version) et ce qui demande une réinstallation (Windows 32 bits → 64 bits, seulement si le processeur est 64 bits).
11. **Windows 10 n'est plus pris en charge par Microsoft depuis le 14 octobre 2025** (hors mises à jour de sécurité prolongées). VS Code demande « une version de Windows prise en charge, 64 bits ». Ne pas réduire ce critère à « 64 bits ». Vérifier sur une source primaire la situation au 25 novembre 2026 ; sinon `TODO(vérifier)`.
12. **macOS** : VS Code dit « en général » les trois dernières versions : garder ce « en général ». La liste d'Apple n'indique pas le support de sécurité. Vérifier sur une source primaire si macOS 27 est réservé aux Mac Apple Silicon.
13. **Linux** : « Ubuntu 20.04, Debian 10… conviennent » ne vaut que pour VS Code, pas pour toute la formation (la formation exige Python 3.11 ou plus). Écrire « VS Code fonctionne dès… ».

## Mineur

14. Garder la prudence des sources : « peut ralentir Windows et gêner les mises à jour » (pas « bloque ») ; « Microsoft conseille » (pas « demande ») ; « moins de 500 Mo ».
15. Trop de renvois : presque chaque phrase en porte un ou deux. Un renvoi par fait, à la fin de la phrase ou du paragraphe, sans répéter le même dans un paragraphe ; aucun renvoi sur l'exemple du fil rouge.
16. Phrase d'ouverture confuse (« S'il télécharge trop vite… ») : dire « sans vérifier son PC avant ». « Mémoire active » et « puce de calcul » : préférer « mémoire vive ».
17. ubuntu-fr est sous CC BY-NC-SA : seulement reformuler, ne jamais recopier.
