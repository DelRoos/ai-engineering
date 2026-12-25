# Relecture 2 de la leçon passer-64-bits — 26 novembre 2026

Vérification par le pilote de la version corrigée. Les 20 points de la relecture 1 sont traités sur le fond (édition choisie à l'installation, Disque 0, deux cas d'activation, pilote réseau, hors forfait, encadrés `<Erreur>`). Mais pour tenir 800 mots, le texte est **télégraphique** (« Licence 32 bits valide en 64 bits ? TODO(vérifier). », « Hors forfait (mises à jour lourdes), vérifie… », « Sinon, ne réinstalle pas et ne paie rien : autre PC ou GitHub Discussions »). Awa ne peut pas suivre seule une procédure écrite ainsi.

## Décision du mainteneur (26 novembre 2026) : la notion est coupée en deux

- **Cette leçon** devient `passer-64-bits` « Préparer le passage de Windows 32 bits à 64 bits sans rien perdre » (titre exact dans `<Notion titre="…">`). Elle couvre les étapes 1 à 4 actuelles : pourquoi passer en 64 bits et ce que ça efface ; activation et édition (les deux cas, et que faire si aucun) ; sauvegarde sur un support séparé, Historique des fichiers, pilote réseau, liste des logiciels ; créer la clé USB hors forfait ; débrancher la sauvegarde. Elle se termine par une phrase de renvoi : « Ta clé est prête et ta sauvegarde débranchée ? Passe à la leçon « Installer Windows 64 bits et tout remettre en place ». »
- **Les étapes 5 et 6** (démarrer sur la clé, installer, Disque 0, vérifier, restaurer) et les deux encadrés `<Erreur>` **sortent** dans la leçon suivante `installer-64-bits`. Retire de `sources.yaml` les faits qui ne servent plus qu'à elle, mais **garde-les au journal** (liste des faits retirés).
- Adapte l'exemple (Moussa prépare le PC de Mariam, jusqu'à la clé prête) et le mini-exercice (erreurs de préparation seulement : activation ignorée, même clé USB pour la sauvegarde et pour Windows, forfait mobile, disque de sauvegarde branché ; ordre des étapes de préparation). « Windows 10 Professionnel 32 bits (x64) » est ambigu : écris « Windows 10 Professionnel 32 bits, sur un processeur x64 ».
- Avec la place gagnée, **réécris en phrases complètes**, niveau B1, 20 mots au plus par phrase, sans points d'interrogation elliptiques ni parenthèses empilées. Chaque `TODO(vérifier)` est dans une phrase claire qui dit ce qui reste à vérifier.
- Le titre de la leçon a changé : là où une autre leçon y renvoie, le pilote mettra le renvoi à jour.
- Longueur : 800 mots au plus, bloquant.
