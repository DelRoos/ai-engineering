# Cadrage de la leçon passer-64-bits — 26 novembre 2026

Cette leçon vient d'être créée par le mainteneur : elle reprend la partie « Windows 32 bits » de la leçon précédente (`pc-pas-pret`), trop longue. Lectrice : Awa, ou l'amie d'Awa, dont le PC a un processeur 64 bits (x64) mais un Windows 10 en 32 bits. Passer en 64 bits demande de **réinstaller Windows, ce qui efface tout le disque**. C'est l'opération la plus risquée du module : la leçon doit être une procédure sûre, pas à pas.

## Ce que la leçon doit couvrir (demandé par les relecteurs de pc-pas-pret)

1. **Pourquoi** : la formation exige Windows 64 bits (règle de la formation, sans renvoi) ; en 64 bits, Windows peut en général utiliser toute la RAM (la source dit « If the memory is remapped » : garder la condition).
2. **Avant tout, vérifier l'activation** de Windows : où la lire (Paramètres → Mise à jour et sécurité → Activation : libellés à prouver par une page fr-fr, sinon `TODO(vérifier)`), et que faire si Windows n'est pas activé, **sans payer** (sinon : ne pas réinstaller, demander de l'aide sur GitHub Discussions, ou utiliser un autre PC). Si Windows était activé (licence numérique), il se réactive seul après la réinstallation (garder la condition de la source).
3. **Sauvegarder sur un support différent de la clé d'installation** : deux supports (la clé d'au moins 8 Go pour Windows, effacée ; un disque externe ou une autre clé pour les fichiers). Sans achat : emprunter, mais une clé empruntée sera effacée, son propriétaire doit la vider d'abord. Copier, **vérifier que les copies s'ouvrent**, puis seulement continuer. Noter les programmes à réinstaller.
4. **Créer la clé d'installation** avec l'outil de création de support de Microsoft : taille annoncée (sinon `TODO(vérifier)`), avec une connexion qui n'utilise pas ton forfait (école, université, cybercafé, box d'un proche ; le partage de connexion du téléphone utilise le forfait). Choisir la **même édition** que celle installée (Famille ou Professionnel ; la source dit « Vous devez également sélectionner la même édition de Windows ») et l'**architecture 64 bits (x64)** (« Sélectionnez la langue, l'édition et l'architecture (64 bits ou 32 bits) »).
5. **Débrancher le disque de sauvegarde** avant de lancer l'installation (règle de sécurité de la formation, sans renvoi : pendant l'installation on choisit le disque à effacer).
6. **Démarrer sur la clé** et installer : ce que la page Microsoft décrit, sans inventer les écrans ; les étapes non décrites par une page lue restent en `TODO(vérifier)`.
7. **Après** : vérifier « Type du système » (doit dire « Système d’exploitation 64 bits, processeur x64 », libellé vérifié par le pilote sur Windows 10 22H2 fr-FR), l'activation, remettre les fichiers, réinstaller les programmes ; ne remettre sur `C:` que l'essentiel pour garder 40 Go libres. Puis refaire les vérifications de la leçon « Vérifier que ton PC est prêt ».

## Sources déjà lues par le pilote (leçon pc-pas-pret) à réutiliser en priorité

- Microsoft, « Télécharger Windows 10 » : https://www.microsoft.com/fr-fr/software-download/windows10 (outil de création, choix de l'édition et de l'architecture, sauvegarde, clé d'au moins 8 Go effacée).
- Microsoft, « Windows 32 bits et 64 bits : Forum Aux Questions » : https://support.microsoft.com/fr-fr/windows/windows-32-bits-et-64-bits-forum-aux-questions-c6ca9541-8dce-4d48-0415-94a3faa2e13d
- Microsoft Learn, « Memory Limits for Windows and Windows Server Releases » : https://learn.microsoft.com/en-us/windows/win32/memory/memory-limits-for-windows-releases
- Microsoft, « Sauvegarder et restaurer avec Sauvegarde Windows » : https://support.microsoft.com/fr-fr/windows/sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338

Cherche aussi une page Microsoft fr-fr sur l'**activation** de Windows 10 et sur le **démarrage depuis une clé USB**.

## Limites

800 mots au plus (bloquant). Si tout ne tient pas, écris-le au journal : ne compresse pas en style télégraphique.
