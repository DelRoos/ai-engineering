# Relecture 1 de la leçon installer-64-bits — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Les renvois sont fidèles (f1 à f51), la sécurité de base est là (Disque 0 seulement, ne pas couper le PC). **Verdict : non relue.** Défaut de fond : **les écrans décrits sont ceux de Windows 11** (page « Réinstaller Windows avec le support d'installation »). Sous Windows 10, il manque au moins « Installer maintenant » et le choix de l'installation personnalisée ; les libellés de l'écran des partitions diffèrent peut-être. C'est l'étape la plus dangereuse : Awa ne peut pas la faire seule.

**La leçon est refaite depuis la recherche** (pas une simple correction) : tu peux lire de nouvelles pages.

## Recherche à faire en premier

1. Une page Microsoft **propre à Windows 10**, en français, qui décrit l'installation propre depuis une clé USB, écran par écran. Piste du relecteur (repérée, jamais lue) : « Réinstaller Windows 10 », `https://support.microsoft.com/fr-fr/help/4000735/windows-10-reinstall` (vérifie l'URL fr-fr). Cherche aussi la page Microsoft fr-fr sur l'installation propre (« clean install ») de Windows 10.
2. Pour chaque écran : son libellé exact sous Windows 10 (« Installer maintenant », type d'installation « Personnalisé… », « Où voulez-vous installer Windows ? », options des lecteurs, case de licence). Ce qu'aucune page lue ne prouve reste en `TODO(vérifier)`, en **une** phrase claire, et le journal le dit.
3. L'Historique des fichiers sur un Windows neuf : comment le rebrancher au disque de sauvegarde pour restaurer. Pas de page ? Retire cette voie et garde la copie à la main.

## Bloquant

1. **Suite des écrans de Windows 10** (l.17-21) : Installer maintenant → clé de produit ou « Je n'ai pas de clé de produit » → édition → licence → **installation personnalisée** (celle qui efface tout ; l'autre est la mise à niveau) → écran des lecteurs. Pour l'édition : **exactement** le nom noté à la leçon précédente, pas une variante « N » ou « Langue unique » (si la liste en montre, d'après une page lue).
2. **Écran des partitions** (l.23-31) : libellés de Windows 10. Définis « partition » (une zone séparée du disque ; leur nombre varie). Dans l'encadré `<Attention>` : vérifie que ta sauvegarde est bien débranchée ; reconnais ton disque interne **à sa taille** (règle de la formation : si tu vois plusieurs disques et que tu hésites, arrête-toi et demande sur GitHub Discussions, facultatif) ; une fenêtre de confirmation annonce la perte des données, si une page le dit.
3. **Plus de `TODO(vérifier)` qui laisse Awa sans issue** à une étape dangereuse. Un TODO qui reste dit quoi faire en attendant.
4. **Restauration** (l.51) : la voie « Restaurer les versions précédentes » mène à une impasse sur un Windows neuf. Voir la recherche, point 3.

## Majeur

5. **Assistant Configuration et forfait** (l.33, 41) : il demande Internet (compte Microsoft). Dès cette étape : une connexion qui n'utilise pas ton forfait, ou continuer sans Internet si une page lue dit comment ; sinon `TODO(vérifier)`. Sans compte Microsoft : que faire. L'activation consomme peu de données : seuls Windows Update et les pilotes sont lourds (règle de la formation).
6. **Ordre pilote / sauvegarde** (l.39, 49) : le pilote réseau est sur la sauvegarde, débranchée : rebranche la sauvegarde avant d'installer le pilote. Dis comment ouvrir le Gestionnaire de périphériques et lancer le pilote (si une page lue le dit), ou simplement « double-clique sur le fichier du pilote téléchargé chez le fabricant » avec `TODO(vérifier)`.
7. **Menu de démarrage** (l.9-11) : sépare le menu de démarrage (une touche au démarrage, choisir la clé dans la liste) et le BIOS/UEFI (réglages). Dis d'appuyer plusieurs fois sur la touche dès l'allumage (si une page le dit), à quoi ressemble la ligne de la clé, et après « Arrêter » : rallume et appuie sur la touche.
8. **Démarrage sécurisé** (l.13) : le réactiver **une fois Windows installé et démarré, si possible** (condition de la page b50d8c, l.89) ; ne promets pas que ça réussit toujours (f8). « Microprogramme » : retire ou définis.
9. **Pendant l'installation** (l.31) : la durée est un ordre de grandeur (« de 30 minutes à 2 heures selon la méthode », eff93a l.357) ; « n'éteins pas, même si c'est long ». Si l'écran « Installer Windows » revient après un redémarrage : retire la clé (si une page le dit, sinon `TODO(vérifier)`).
10. **Après l'installation** (l.53) : la clé est déjà en 22H2 ; vérifie la build 19045 et l'inscription à l'ESU dans Windows Update (voir pc-pas-pret), avec une connexion hors forfait.
11. **Écran différent ou erreur** : une phrase de secours (ne supprime rien, arrête-toi, cherche le message exact sur la page Microsoft ou demande sur GitHub Discussions, facultatif).

## Mineur

12. « Modifier la clé de produit » : seulement si tu as une clé que tu n'as pas saisie (condition de la source). « Dépanner » demande Internet : hors forfait.
13. `0x8007267C` : la source donne une cause, pas une correction : « réessaie plus tard » est une déduction, écris-la comme telle. Windows non activé du tout : la source propose d'acheter, exclu par la formation : `TODO(vérifier)`, et « ne paie rien ».
14. « Réinstaller la bonne édition » : dis franchement que c'est refaire toute l'installation.
15. Exemple : Moussa connecte le compte et active Windows hors forfait. Solution du mini-exercice : 3e personne (Salif).
16. Le mini-exercice vérifie des principes : ajoute une question sur la reconnaissance d'un écran (par exemple choisir entre « Mise à niveau » et « Personnalisé »).
17. Phrases complètes, niveau B1, sans parenthèses en série (l.9, 13, 39). 800 mots au plus, bloquant : coupe dans les répétitions ; si la procédure ne tient pas, écris au journal ce qu'il faudrait couper.
