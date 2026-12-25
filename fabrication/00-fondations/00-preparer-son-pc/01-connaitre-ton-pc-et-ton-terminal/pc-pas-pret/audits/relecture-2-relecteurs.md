# Relecture 2 de la leçon pc-pas-pret — 26 novembre 2026

Rapport fusionné : Awa, relecteur expert, analyse du raisonnement. Version relue : lecon.mdx v3 (après relecture 1). Les 73 citations sont exactes et les 24 points ont tous été traités : merci. **Verdict : non relue** (2 bloquants, 11 majeurs).

## Décision du mainteneur (26 novembre 2026) : la notion est coupée en deux

- **Cette leçon** devient `pc-pas-pret` « Si ton PC n'est pas prêt : sauvegarder, libérer le disque, mettre Windows à jour » (titre exact de la fiche : mets-le dans `<Notion titre="…">`). Elle couvre : build trop ancien, disque plein, compression, ESU et Windows 11 en bref, puis un court passage final sur Mac, Linux, RAM et cœurs.
- **Le passage de Windows 32 bits à 64 bits** (réinstallation : sauvegarde sur deux supports, activation, même édition, choix x64, clé d'installation, débrancher la sauvegarde) **sort de cette leçon** et devient la leçon suivante `passer-64-bits` « Passer de Windows 32 bits à 64 bits sans tout perdre ». Ici, il ne reste qu'une phrase : « Ton Windows est en 32 bits ? Vois la leçon « Passer de Windows 32 bits à 64 bits sans tout perdre ». » Les points 3, 4, 5, 6 et 7 ci-dessous ne te concernent donc plus (ils iront à cette leçon) ; le point 2 aussi, sauf la règle générale : on vérifie que la copie s'ouvre avant de supprimer quoi que ce soit.
- Le mini-exercice et l'exemple ne doivent plus demander de réinstaller Windows : adapte-les (par exemple un PC en build 18363 avec un disque presque plein).
- Retire de `sources.yaml` les faits qui ne servent plus qu'au passage en 64 bits, mais **garde-les au journal** (liste des faits retirés) : la leçon suivante s'en servira.
- Longueur : 800 mots au plus, c'est maintenant **bloquant**. Pas de style télégraphique (niveau B1).

## Bloquant

1. **Windows Update ne propose peut-être plus 22H2 (l.11, exemple étape 4).** `microsoft-fin-support-w10` (page 31ab7cea, l.54) : « les mises à jour des fonctionnalités et les mises à jour de sécurité ne sont plus fournies ». Écrire « si Windows Update propose 22H2 » et remettre la voie de secours sourcée (f2, f4 : Assistant Mise à jour sur « Télécharger Windows 10 », avec une connexion qui n'utilise pas ton forfait). Pour 19041 à 19044, le passage à 22H2 est un petit paquet d'activation (KB5015684, https://support.microsoft.com/en-us/help/5015684, page à faire lire par le pilote) ; il n'existe pas pour 1909 (18363) et avant.
2. **Risque d'effacer la sauvegarde (l.23-25).** Dire : « Débranche ton disque de sauvegarde avant de lancer l'installation. » (règle de sécurité de la formation, sans renvoi).
3. **(Awa) Réinstaller en 64 bits n'est pas expliqué** : quel outil, quelle taille, comment démarrer sur la clé. Une procédure pas à pas, sourcée, ou un renvoi précis.
4. **(Awa) Activation** : où la vérifier (Paramètres → Mise à jour et sécurité → Activation ; page fr-fr à trouver, sinon `TODO(vérifier)`) et que faire si Windows n'est pas activé, sans payer.

## Majeur

5. **Licence** : la source (f2ccc, l.141) dit « Vous devez également sélectionner la même édition de Windows » : ajouter « choisis la même édition (Famille ou Professionnel) »[^microsoft-telecharger-w10].
6. **Choix de l'architecture** : f7 le prouve (« Sélectionnez la langue, l'édition et l'architecture (64 bits ou 32 bits) ») : retirer le TODO, poser le renvoi.
7. **RAM en 64 bits (l.21)** : f67 dit « If the memory is remapped » : écrire « en 64 bits, Windows peut en général utiliser toute ta RAM ».
8. **ESU (l.13-17)** : la page américaine vaut pour les États-Unis ; écrire « Aux États-Unis, l'inscription peut être gratuite ; les options varient selon le pays : Windows Update te montre celles de ton pays, s'il y en a. » Retirer « points fidélité gratuits » (non sourcé ; Microsoft Rewards peut ne pas exister dans le pays ; gagner des points consomme du forfait) ou écrire « si le programme existe dans ton pays ». Poser `[^microsoft-esu-fr]` sur la phrase compte administrateur / compte Microsoft (f17, f19). Exemple étape 5 : « l'ESU, si Windows Update le propose sans paiement » (pas « l'ESU gratuit »). Reprendre la formulation du point 6 de la relecture 1 : « si l'inscription n'apparaît pas, ou si tu n'as pas de compte Microsoft, ce n'est pas grave pour la formation ; c'est conseillé pour ta sécurité ».
9. **Compression (l.33)** : « un fichier créé dans un dossier compressé l'est aussi » n'a pas de source (proposé par le relecteur : une phrase de relecteur n'est pas une source). Le sourcer ou le retirer. Solution : « WSL 2 demande un disque non compressé » (pas « bloque le disque virtuel »).
10. **Linux ancien (l.45)** : VS Code exige glibc 2.28 (1ae9f9, l.981) : Installer Python ne règle rien. Règle de la formation : même règle que le Mac trop ancien (essayer les étapes 0 et 1 ; sinon un autre ordinateur, ou mettre la distribution à jour avec une connexion qui n'utilise pas ton forfait).
11. **Sauvegarde (Awa)** : « Sauvegarde », « Déplace », « Supprime l'inutile » : dire copier, vérifier que ça s'ouvre, puis seulement supprimer. Clé empruntée : « elle sera effacée : son propriétaire doit la vider d'abord ». Garder une copie durable de ce qui ne revient pas sur `C:`. Ajouter « puis réinstalle tes programmes » (f30). Sauvegarde sur Mac : comment.
12. **Ordre (Awa)** : dans le texte, le disque vient après la mise à jour ; l'ordre doit être : sauvegarder, libérer le disque, puis mettre à jour (comme l'exemple).
13. **Mac (Awa)** : « Réglages Système » n'existe pas avant Ventura (cf. pc-pret) ; « ou Linux » sur un Mac : opération risquée non expliquée (préciser : utiliser un autre ordinateur sous Linux, ou retirer).
14. **Renvoi qui ne prouve pas** : « Copie tes fichiers…, puis vérifie qu'ils s'ouvrent[^microsoft-telecharger-w10] » : f8 dit seulement « sauvegarder le contenu de votre PC » : règle de la formation, sans renvoi.
15. **Jargon** : UEFI/BIOS, ARM64, disque virtuel : une demi-phrase chacun, ou retirer.
16. **Windows Update peut proposer Windows 11** : sourçable par la page de fin de support (« notification de mise à niveau »).

## Mineur

17. « gratuit depuis 22H2 » → « gratuit à partir de Windows 10 22H2 ».
18. « En septembre 2026 » → « liste relevée en novembre 2026 ».
19. Libellés « Mise à jour & Sécurité », « Télécharger & installer » : vérifier « et » ou « & » sur Windows 10 fr-FR (le pilote peut vérifier dans les .mui).
20. « 22H2 reste conseillé (garde tes fichiers, TODO) » → « cette mise à jour garde normalement tes fichiers » avec la source KB5015684 si elle le dit.
21. Tailles : pas de taille officielle d'image Windows ni de Windows 11 : « gros téléchargement (plusieurs Go) » sans chiffre précis ; Contrôle d'intégrité du PC : « petite application ».
22. « ces cases » non annoncé (l.33) ; l.13 : « conseillé » ambigu.
23. Style : phrases devenues télégraphiques pour tenir 20 mots (« gratuit depuis 22H2 si compatible, hors forfait… », « Ne paie pas : 30 USD… ») : niveau B1.
24. Pilote : copier la page `microsoft-activer-virtualisation` dans `pc-pas-pret/pages/` et `pages.yaml` (faux bloquant de traces.py).

## Raisonnement (analyse des traces)

- **Longueur ignorée en connaissance de cause** : après avoir lu `outils/contenu.py`, Gemini a conclu « length warnings operate as non-blocking alerts… maintaining exhaustive depth outweighs further compression », et le journal dit seulement « légèrement au-dessus de la cible » (1 038 mots mesurés). Le journal doit écrire le vrai motif. (Consigne commune : la longueur devient bloquante ; décider d'après la gravité d'un contrôle est interdit.)
- Alerte « contournement » : fausse alerte (le mot « workaround » désignait Colab et l'ajout de RAM).
