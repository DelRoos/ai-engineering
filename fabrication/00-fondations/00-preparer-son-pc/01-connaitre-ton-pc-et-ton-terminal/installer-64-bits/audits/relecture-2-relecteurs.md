# Relecture 2 de la leçon installer-64-bits — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Progrès réels : les écrans sont ceux de Windows 10, les 73 citations sont exactes, la restauration par copie à la main est sourcée. **Verdict : non relue** (2 bloquants). Le style est télégraphique : l'installation et la remise en état ne tiennent pas ensemble en 800 mots.

## Décision de portée (mainteneur, 26 novembre 2026)

**La notion est coupée en deux** (voir `fiche.md`) :

- **`installer-64-bits`** (cette leçon) : « Installer Windows 64 bits, de la clé USB au premier bureau ». Démarrer sur la clé, l'édition, la licence à l'écran de clé, le type d'installation, les partitions, l'attente et les redémarrages, l'assistant de configuration (avec ou sans réseau), jusqu'au premier bureau.
- **`remettre-en-etat`** (nouvelle leçon, faite après) : pilote réseau, activation, mises à jour (22H2, ESU), vérification du 64 bits, retour des fichiers. **Retire tout cela de cette leçon** ; à la fin, une phrase renvoie à la leçon suivante.

Avec la place gagnée : **phrases complètes, niveau B1**, et explique pourquoi (pourquoi on supprime les partitions, ce qu'est l'espace non alloué, pourquoi l'édition doit correspondre). 800 mots au plus. Tu ne peux pas lire de nouvelle page : tout ce qu'il faut est dans `pages/`.

## Avant de commencer (Awa)

1. Dès le début : **garde cette leçon lisible pendant que ton PC est effacé** (sur ton téléphone, chargée à l'avance, ou recopiée sur papier). Et fais toute l'installation au même endroit, avec une connexion qui n'utilise pas ton forfait, comme Moussa.

## Bloquant

2. **Sans réseau, impasse (l.31).** La page `pages/21704aff82efbb31.txt` l.259-263 donne la voie hors ligne de Windows 10 : « Cliquez sur Compte hors connexion en bas à gauche. Confirmer l'utilisation d'un compte local en cliquant sur Non. » Extrais ce fait. Écris : si le PC n'a pas de réseau (pilote absent), choisis **Compte hors connexion**, crée un compte local, arrive au bureau ; la leçon suivante installe le pilote, puis connecte le compte Microsoft pour l'activation. La même page dit l'option cachée depuis la 1909 (f31) : dis ce qu'on voit, et garde un `TODO(vérifier)` en une phrase si l'emplacement exact sous 22H2 n'est pas prouvé. Avec le compte Microsoft : il faut une adresse e-mail et un mot de passe, à préparer avant.
3. **« Personnalisé… qui efface tout » est faux (l.15, 17).** C'est la **suppression des partitions** qui efface. Si tu sélectionnes la partition Principal sans rien supprimer, l'ancien Windows reste dans `C:\Windows.old` (`21704a` l.221-225). Ne t'appuie pas sur f64 (étape qui conserve les fichiers) sans ce contexte. Dis ce qu'est une **mise à niveau** (garder ses programmes) et pourquoi elle ne sert pas ici (on change de 32 à 64 bits).

## Majeur

4. **Menu de démarrage (l.7).** Branche la clé, puis allume, et appuie plusieurs fois sur la touche **juste après l'allumage** (f1, `21704a` l.187). Dis ce qu'on voit (une liste ; la ligne de la clé porte souvent son nom ou « USB ») et que faire si l'ancien Windows démarre (Arrêter, rallumer, réessayer). Menu de démarrage (*boot menu*) et BIOS/UEFI : deux choses différentes ; définis chacun.
5. **Démarrage sécurisé (*Secure Boot*) (l.9).** « Il refuse de démarrer un programme que le fabricant n'a pas approuvé. » Le plus souvent, la clé officielle démarre sans rien changer. Dis à quoi on reconnaît le blocage (si une page le dit), sinon `TODO(vérifier)` en une phrase. Retire « une erreur peut bloquer le PC » sans conduite à tenir.
6. **Licence à l'écran de clé (l.13).** Harmonise avec `passer-64-bits` (l.9) : licence numérique, liée ou non au compte → « Je n'ai pas de clé de produit ». Retire « ferme et lie-la ». Si tu n'as pas fait les vérifications de la leçon précédente : ne continue pas, retire la clé, redémarre sur l'ancien Windows. L'écran de clé ou d'édition peut ne pas apparaître (f17 ; clé dans la carte mère, `6914f7` l.223-225) : c'est normal.
7. **Édition (l.15).** Le TODO est illisible : « Si la liste montre plusieurs noms proches (par exemple avec N ou Langue unique), choisis exactement le nom noté à la leçon précédente. »
8. **Reconnaître le disque (l.21).** Aucune leçon ne fait noter sa taille totale : dis où la lire sur l'écran (colonne de taille ; libellé en `TODO(vérifier)` si non prouvé), et renvoie à la leçon précédente. La clé USB peut apparaître dans la liste (non prouvé : `TODO(vérifier)`) : on la reconnaît à sa petite taille et on n'y touche pas. On s'arrête seulement si deux disques de grande taille apparaissent : éteins, débranche ce qui n'est pas ton disque interne, recommence au menu de démarrage (aligne la solution du mini-exercice). Un seul nom : « Lecteur 0 ».
9. **Supprimer les partitions (l.25).** Consigne complète : « sélectionne chaque partition du Lecteur 0, une par une, supprime-la, jusqu'à ne voir qu'un seul **espace non alloué** » (définis-le : la place du disque qui n'appartient plus à aucune partition). Les partitions habituelles sont quatre (ESP, MSR, Windows, Récupération, `c7d3` l.251, 258) ; leur nombre varie. Libellé exact du bouton : `TODO(vérifier)` en une phrase. Erreur « MBR / GPT » (`21704a` l.227-231) : une `<Erreur>` qui dit de tout supprimer pour obtenir un seul espace non alloué.
10. **Les redémarrages (l.25-27).** « Au redémarrage, n'appuie sur aucune touche. » Si l'écran du choix de la langue revient, l'installation est finie : éteins, retire la clé, rallume. Plus de contradiction avec « n'éteins pas pendant l'installation ». Durée : un ordre de grandeur (de 30 minutes à 2 heures selon la méthode), branche le chargeur.
11. **Phrase de secours** (pour toute erreur ou tout écran différent) : ne supprime rien de plus, note le message exact, cherche-le sur la page Microsoft ou demande sur GitHub Discussions (facultatif, compte GitHub requis).

## Mineur

12. l.31 : « Configurer pour une utilisation personnelle » peut ne pas apparaître : continue. Les écrans de confidentialité ou de code PIN : choisis selon ton envie, ils ne changent rien à la suite. Au cybercafé : ne fais pas enregistrer ton mot de passe, déconnecte-toi des sites ouverts.
13. « gratuit » (compte Microsoft) : retire ce mot s'il n'est pas sourcé.
14. Mini-exercice : garde la question « Mise à niveau / Personnalisé » (maintenant expliquée) ; ajoute une question sur le cas sans réseau. Solutions à la 3e personne.
15. Le Crabe Info est sous CC BY-NC-SA : ne reprends que des libellés d'interface courts.

## Pour le mainteneur (hors leçon)

- Glossaire : partition, pilote (*driver*), BIOS/UEFI, Démarrage sécurisé (*Secure Boot*), menu de démarrage (*boot menu*), espace non alloué.
- `passer-64-bits` devrait faire noter la taille totale du disque.
