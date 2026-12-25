# Relecture 3 de la leçon pc-pret — 25 novembre 2026

Rapport fusionné : Awa, relecteur expert, analyse du raisonnement, décisions du mainteneur. Version relue : brouillons/v3.mdx. Verdict : version 4 nécessaire.

## Décision du mainteneur : la leçon est coupée en deux

- **pc-pret (cette leçon)** : relever les quatre points (processeur et cœurs, RAM, système, disque) sur Windows, Mac et Linux, et les **comparer aux exigences de la formation**. Verdict : prêt ou pas prêt. Rien de plus.
- **pc-pas-pret (leçon suivante)** : tout ce qu'il faut faire si un point bloque : mises à jour de Windows et sécurité de Windows 10 (ESU), Windows 11, Windows 32 bits et réinstallation, disque plein et compression, vieux Mac, Ubuntu trop ancien, activation de la virtualisation. **Retire tout cela de pc-pret** et termine par une phrase qui y renvoie (« Un point bloque ? La leçon suivante, « Si ton PC n'est pas prêt », te dit quoi faire. »).

## Règles de la formation (sans renvoi)

- Windows 10 64 bits, build 19041 ou plus : **prêt**. Pour la sécurité, Windows 10 22H2 (build 19045) à jour est conseillé (détails dans pc-pas-pret).
- Cœurs : 4 conseillés, 2 acceptés. RAM : 8 Go pour la formation ; avec 4 Go, les étapes 0 et 1 se suivent sur tout système, Windows compris (en fermant les autres programmes). Aucune carte graphique nécessaire. 40 Go libres.
- Colab et Kaggle sont **toujours** une option, jamais une obligation (AGENTS.md § 4.2) : « ensuite, les entraînements seront plus lents (Colab ou Kaggle en option) ».

## À corriger dans ce qui reste

1. **Longueur et lisibilité** : 904 mots en v3 (cible 300 à 800) et des phrases télégraphiques illisibles au niveau B1 (« Cette ligne sépare système… », « mets à jour seulement ici »). Écris des phrases complètes et simples ; la coupe en deux libère la place.
2. **Cœurs et virtualisation** : dire où les lire et **quelle valeur** est bonne. Dans le Gestionnaire des tâches (`Ctrl + Maj + Échap`), si la fenêtre est petite, cliquer d'abord sur « Plus de détails » ; puis Performances → Processeur : lire la ligne « Cœurs » (pas « Processeurs logiques ») et « Virtualisation : Activé ». Aucune source primaire Microsoft trouvée : la FAQ ASUS en français (https://www.asus.com/fr/support/faq/1043921/) a été ajoutée aux candidats ; si elle confirme les libellés, cite-la, sinon garde `TODO(vérifier)`. Expliquer la virtualisation en une demi-phrase (ce qui permet à WSL de faire tourner Linux). Si elle est désactivée : renvoyer à la leçon « Installer WSL » (chapitre 2).
3. **Type du système** : donner l'exemple de ligne affichée, « Système d'exploitation 64 bits, processeur x64 », et dire que x64 veut dire 64 bits.
4. **Régression** : « (en général `C:`, seul lecteur WSL) » est faux tel quel (relecture 1, point 4). Écrire « le lecteur système (en général `C:`), où WSL s'installe par défaut ».
5. **AMD** : « presque tous les processeurs depuis la 1re génération d'Intel Core, ou un AMD équivalent ; pas un très vieux Core 2 Duo ».
6. **Téléchargements** : 1,5 Go (Windows) et 400 Mo (Linux, macOS) sont les chiffres **du module 0.0**, pas de la formation complète. Écrire « Pour ce module… », avec le `TODO(vérifier)` sur les tailles exactes.
7. **Libellés d'interface** : utilise ceux des pages fr-fr. Attention, plusieurs pages fr-fr sont des traductions automatiques abîmées (« case activée », « Mise à jour & Sécurité ») : elles ne prouvent pas un libellé, garde alors `TODO(vérifier): libellé exact`. Sous Windows 10 et 11, les libellés diffèrent parfois : ne mélange pas.
8. **Mac** : chemin « Réglages Système → Général → Informations » depuis macOS Ventura 13 ; avant Ventura, menu Apple → « À propos de ce Mac » (et « Préférences Système »). Lire Puce ou Processeur, Mémoire, version de macOS.
9. **Linux (GNOME)** : Paramètres → Système → À propos (ou directement « À propos » sur les versions plus anciennes de GNOME, `TODO(vérifier)` si aucune source).
10. **Exemple de Moussa** : donner les vraies valeurs lues : « Cœurs : 2 », « Virtualisation : Activé », « Système d'exploitation 64 bits, processeur x64 », build 19045 (22H2), espace libre. Séparer « Type du système » et le build (ils sont dans deux rubriques).
11. **Termes** : redéfinis « terminal » (défini en v2, retiré en v3 : régression). Définis « cœur ». Au plus 3 termes nouveaux importants en gras ; les autres en mots simples.
12. **Mini-exercice** : garder « relève ton PC et compare » ; les deux PC à diagnostiquer doivent seulement dire prêt / pas prêt et quel point bloque (la correction détaillée est dans pc-pas-pret). Garder le tableau « si ton PC a… alors… » mais sans action longue : verdict et renvoi.
13. **Ton journal doit dire vrai** : le journal de la v3 annonçait 760 mots (904 réels), une définition de « cœurs » (absente) et des libellés « exclusivement fr-fr » (faux). Avant de rendre la main, vérifie phrase par phrase chaque affirmation de la leçon contre les citations de `sources.yaml`, et compte réellement les mots.
