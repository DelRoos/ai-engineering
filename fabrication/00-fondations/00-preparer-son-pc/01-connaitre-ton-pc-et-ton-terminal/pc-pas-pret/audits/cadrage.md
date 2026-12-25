# Cadrage de la leçon pc-pas-pret — 25 novembre 2026

Cette leçon est née de la coupe en deux de la leçon précédente, `pc-pret`, décidée par le mainteneur après trois relectures. `pc-pret` apprend à relever les quatre points du PC (processeur et cœurs, RAM, système, disque) et à les comparer aux exigences de la formation. **Cette leçon-ci dit quoi faire quand un point bloque**, sans risque et sans gaspiller le forfait. Lis la version actuelle de `pc-pret` (dossier voisin `../pc-pret/lecon.mdx`) pour ne rien répéter et garder le même vocabulaire.

## Règles de la formation (sans renvoi)

- Windows 10 64 bits, build 19041 ou plus : prêt pour la formation. Pour la sécurité, Windows 10 22H2 (build 19045) à jour est conseillé. Passer à Windows 11 est conseillé, jamais exigé ; une option payante n'est jamais présentée comme nécessaire.
- Cœurs : 4 conseillés, 2 acceptés (ensuite, entraînements plus lents, Colab ou Kaggle **en option**). RAM : 8 Go pour la formation ; 4 Go suffisent pour les étapes 0 et 1 sur tout système, en fermant les autres programmes. 40 Go libres.
- Chaque téléchargement lourd est annoncé avec sa taille (ou « plusieurs Go » avec `TODO(vérifier)`) et conseillé en wifi.

## Ce que la leçon doit couvrir, par ordre d'importance

1. **Windows 10 sous le build 19041** : mettre à jour avec Windows Update (libellés Windows 10, pas Windows 11), en wifi, plusieurs Go.
2. **Sécurité de Windows 10** : seul Windows 10 22H2 reçoit encore des correctifs, par le programme de mises à jour de sécurité étendues (ESU), jusqu'au 12 octobre 2027 (pages ESU fr-fr et en-us). Expliquer le sigle. **Attention** : la page fr-fr ne décrit que les règles de l'Espace économique européen. Hors EEE (Cameroun, Mali…), d'après la page en-us, l'inscription est gratuite en synchronisant les paramètres du PC (sauvegarde Windows vers OneDrive, ce qui envoie des données sur le forfait et sur un compte en ligne) ou avec 1 000 points Microsoft Rewards ; sinon elle est payante (ne jamais la présenter comme nécessaire). Conditions : Windows 10 22H2, dernières mises à jour, compte administrateur, compte Microsoft. L'ESU peut ne pas être proposé dans toutes les régions (FAQ Microsoft). Pour VS Code sous Windows 10 avec ESU : aucune déclaration officielle, `TODO(vérifier)`.
3. **Windows 11** : gratuit pour un PC Windows 10 éligible (22H2 et configuration minimale de Windows 11 ; un Core i3 ancien ne l'est souvent pas). Plusieurs Go, en wifi. Conseillé, jamais exigé.
4. **Windows 32 bits sur processeur 64 bits** : la formation, WSL et VS Code exigent un Windows 64 bits. Windows Update ne convertit pas ; Windows 11 n'existe qu'en 64 bits. Il faut réinstaller Windows en 64 bits : cela **reformate le disque**, donc sauvegarder d'abord (FAQ Microsoft 32/64 bits, fr-fr). Il faut une clé USB vierge d'au moins 8 Go et un téléchargement de plusieurs Go, en wifi (page Microsoft de téléchargement de Windows 10, fr-fr). Ne pas détailler la procédure : renvoyer à la page officielle. Une installation neuve a un build récent ; elle ne règle pas l'espace disque (ne pas l'affirmer). Avec un Windows 32 bits, une partie de la RAM n'est pas utilisée : seulement si une source primaire le dit.
5. **Disque plein (moins de 40 Go libres)** : déplacer Vidéos, Musique, Images, Téléchargements sur clé USB, carte SD ou disque externe ; supprimer l'inutile ; vider la Corbeille (Windows, Mac, Linux). **Ne pas compresser `C:`** même si l'aide de Windows 10 le propose : les fichiers de disque virtuel de WSL 2 ne doivent pas être compressés (page de dépannage WSL : cases « Compresser » et « Chiffrer le contenu » du dossier de la distribution).
6. **Virtualisation désactivée** : elle est souvent déjà activée ; si elle ne l'est pas, son activation dans l'UEFI/BIOS est enseignée dans la leçon « Installer WSL » (chapitre 2). Ici, seulement l'annoncer et renvoyer.
7. **Mac trop ancien** : VS Code prend en charge en général les trois dernières versions de macOS (en novembre 2026 : 27, 26, 15). macOS 27 demande une puce Apple. Seuls quelques Mac Intel reçoivent macOS Tahoe 26 (page Apple de compatibilité de Tahoe) ; beaucoup de Mac Intel restent sur une version plus ancienne. Dire quoi faire si macOS est trop ancien (mise à jour si le Mac est compatible, sinon `TODO(vérifier)` sur l'alternative).
8. **Ubuntu trop ancien** : VS Code est pris en charge sur Ubuntu Desktop 20.04 et Debian 10 (page des exigences de VS Code) ; la formation exige Python 3.11 ou plus : renvoyer à la leçon « Installer Python ».
9. **2 cœurs, 4 Go de RAM** : rappeler que c'est accepté (règles ci-dessus) et ce que cela change ; aucun achat n'est nécessaire.

## Exigences de forme

- 300 à 800 mots, phrases complètes au niveau B1, 20 mots au plus. Pas de style télégraphique.
- Exemple du fil rouge : un PC d'occasion d'un proche de Moussa (ou d'Awa) avec un ou deux points bloquants, et l'ordre des actions.
- Mini-exercice : décider l'ordre des actions pour un PC donné, et repérer le geste dangereux (réinstaller sans sauvegarder, compresser `C:`, payer une option inutile).
- Les mêmes règles de sources que pour `pc-pret` : libellés d'interface tirés de pages fr-fr non abîmées, sinon `TODO(vérifier)`.
