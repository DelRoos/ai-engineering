# Relecture 2 de la leçon pc-pret — 25 novembre 2026

Rapport fusionné : relectrice débutante (Awa), relecteur expert, analyse du raisonnement, et décisions du mainteneur. Version relue : brouillons/v2.mdx. Les défauts de la relecture 1 sont réglés ou en partie ; voici ce qui reste.

## Décisions du mainteneur (règles de la formation, sans renvoi)

- **Windows 10 64 bits, build 19041 ou plus, est accepté**, comme Windows 11, macOS et Linux. Passer à Windows 11 est conseillé, jamais exigé. La leçon ne doit jamais faire croire à Awa (Windows 10) que son PC n'est pas prêt pour cette seule raison.
- **Cœurs : 4 conseillés, 2 acceptés.** Avec 2 cœurs, les étapes 0 et 1 se suivent sans problème ; ensuite les entraînements sont plus lents (Colab ou Kaggle en option).
- **RAM : 8 Go pour la formation ; 4 Go suffisent pour les étapes 0 et 1.** Sous Windows, compter 8 Go dès maintenant car WSL et VS Code tournent ensemble. Ne jamais écrire que 4 Go suffisent « sous Linux » pour la formation.
- **Virtualisation : ici, seulement la vérifier.** L'activer dans l'UEFI/BIOS est enseigné dans la leçon `wsl` du chapitre 2 : y renvoyer, sans donner la procédure ici.
- **Alléger la leçon** (environ 940 mots, cible 300 à 800 ; 3 termes nouveaux au plus) : retirer le sigle SLAT, ne garder qu'un seuil de version Windows (build 19041), retirer le détail de l'installation manuelle de WSL.

## Bloquant

1. **Réinstaller Windows en 64 bits efface tout le disque** (« nécessite de reformater son disque dur », FAQ Microsoft 32/64 bits, fr-fr). Le dire, et demander de sauvegarder d'abord ses fichiers. Remettre les corrections du PC 2 dans l'ordre : la réinstallation en 64 bits d'abord (elle règle aussi la version), pas « libérer 22 Go » avant de tout effacer.
2. **« Corrige par mise à jour gratuite ou Windows 11 » est faux pour un PC en 32 bits** : Windows 11 n'existe qu'en 64 bits (même FAQ). Windows Update ne fait pas passer de 32 à 64 bits.
3. **Le nombre de cœurs ne se lit pas dans Paramètres → Système → À propos** (nom et fréquence du processeur, RAM, type du système seulement). Ne pas faire lire « 4 cœurs » à Moussa à cet endroit. Pour le lieu où lire les cœurs (Gestionnaire des tâches → Performances → Processeur), aucune source primaire n'a été trouvée : `TODO(vérifier)`, ou une source primaire si tu en trouves une.
4. **Seuils de RAM** : voir les décisions ci-dessus.

## Majeur

5. **Windows 10 en novembre 2026** : Microsoft prolonge les mises à jour de sécurité (ESU) jusqu'au 12 octobre 2027, pour Windows 10 version 22H2, avec inscription dans Paramètres → Mise à jour et sécurité → Windows Update (page ESU fr-fr). L'option payante ne doit jamais être présentée comme nécessaire. Si tu parles de l'inscription, signaler qu'elle demande un compte Microsoft. Pour VS Code sous Windows 10 sous ESU, aucune déclaration officielle : garder un `TODO(vérifier)` court.
6. **32 et 64 bits** : expliquer la différence entre système 32 bits et processeur 64 bits, et où la lire : la ligne « Type du système » affiche par exemple « Système d'exploitation 32 bits, processeur x64 » (FAQ Microsoft). WSL et VS Code exigent un Windows 64 bits.
7. **Comparer sa version au seuil** : dire de regarder le numéro de build (les 5 premiers chiffres : 19041 ou plus, c'est bon), pas la version « 22H2 ».
8. **« Déchiffrés »** (compression de `C:`) : la source parle des cases « Compresser » et « Chiffrer le contenu » d'un dossier de WSL, pas du chiffrement du disque. Retirer ce mot ; garder « ne compresse pas `C:` ».
9. **Processeurs compatibles** : « Intel Core ou AMD Opteron conviennent » sonne comme une liste fermée (Ryzen, Athlon ?). Dire que presque tous les processeurs depuis la 1re génération d'Intel Core conviennent, et qu'un très vieux Core 2 Duo ne convient pas.
10. **Mise à jour lourde sur un forfait mobile** : ne conseiller la mise à jour que si le build est sous 19041, et dire qu'elle peut peser plusieurs Go (attendre un wifi). Taille exacte inconnue : `TODO(vérifier)`.
11. **Aide pour juger son propre PC** : la solution du mini-exercice doit aussi aider Awa à juger SON PC : un petit tableau « si… alors… » (2 cœurs, 4 Go, Windows 10, moins de 40 Go libres).

## Mineur

12. **Libellés d'interface en français** : citer les pages d'aide fr-fr, pas des traductions. Exemples relevés : « Type du système » (et non « Type de système ») ; « Spécifications Windows » ; « Rechercher des mises à jour Windows » (et non « Rechercher les… »).
13. Termes encore flous : WSL (développer le sigle une fois), machine virtuelle, BIOS/UEFI (une demi-phrase), cœurs, GHz. « Sans carte graphique » : écrire « aucune carte graphique nécessaire ». « Recommande seul » : « à lui seul ».
14. Paragraphe Windows trop dense (deux chemins, quatre renvois) : une liste numérotée.
15. « Linux (gratuit) » : fait sans source, à sourcer ou retirer. « En septembre 2026, Apple liste… » : remplacer par la conclusion utile (un Mac Intel s'arrête à macOS Tahoe 26), sourcée.
16. Ubuntu trop ancien pour Python 3.11 : renvoyer à la leçon `installer-python`.

## Réponses trouvées par le relecteur expert (pages ajoutées aux candidats par le pilote)

- FAQ Microsoft 32/64 bits (fr-fr) : réinstallation qui reformate le disque ; Windows 11 seulement en 64 bits ; « Type du système ».
- Page ESU Microsoft (fr-fr) et page de fin de prise en charge de Windows 10 (fr-fr) : ESU jusqu'au 12 octobre 2027, Windows 10 22H2.
- Apple « Afficher les réglages À propos sur Mac » (fr-fr) : Réglages Système → Général → Informations : « Puce » ou « Processeur », « Mémoire », « macOS ».
- Apple 127255 (fr-fr) : macOS 27 seulement sur Mac avec puce Apple.
- Aide GNOME « Informations sur le matériel de votre système » (fr) : Paramètres → Système → À propos : « Processeur », « Mémoire ».
- Microsoft « Activer la virtualisation sur Windows » (fr-fr) : souvent déjà activée ; activation dans l'UEFI (pour la leçon `wsl`).
- Toujours sans source primaire : le chemin du Gestionnaire des tâches (Virtualisation, Cœurs), les tailles exactes des téléchargements, la position de VS Code sur Windows 10 sous ESU.
