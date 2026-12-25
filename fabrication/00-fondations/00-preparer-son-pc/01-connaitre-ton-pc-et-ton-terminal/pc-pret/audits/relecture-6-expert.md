# Relecture 6 (expert, sous-agent) de la leçon pc-pret v6 — 30 novembre 2026

0 bloquant, 8 majeurs, 11 mineurs. Rapport complet rendu dans la session ; résumé et suite donnée.

| Gravité | Défaut | Suite |
| --- | --- | --- |
| majeur | Ordre de l'arbre : un Core 2 Duo en 32 bits serait envoyé reformater le disque avant de voir que WSL 2 est impossible | Appliqué : arbre processeur → RAM → système → disque ; « note tout avant d'agir » ; PC C du mini-exercice 2 montre le piège |
| majeur | « Pour ta sécurité, vise 22H2 » sans dire que le support a pris fin | Appliqué : fin du support le 14 octobre 2025 (f72), renvoi à la leçon suivante |
| majeur | « C'est là que WSL s'installe, et nulle part ailleurs » plus fort que f6 (`wsl --install --location` existe) | Appliqué : « WSL s'exécute sur ce lecteur : la formation compte donc l'espace libre de C: » |
| majeur | Définition du BIOS sourcée par ASUS, qui ne la donne pas | Appliqué : définition sans renvoi, « programme qui démarre le PC avant Windows » |
| majeur | Cas « 32 bits, processeur non x64 » sans verdict | Appliqué : « ce PC ne passera pas en 64 bits, utilise un autre ordinateur » (règle) |
| majeur | « Core 2 : ce PC ne fera pas tourner les outils » plus fort que f1 | Appliqué : « pas de WSL 2 : pas prêt pour la formation » |
| majeur | Mac non suivi classé « pas prêt » contre AGENTS § 4 ; Linux sans seuil | Appliqué : « essaie quand même les étapes 0 et 1 » ; seuil Linux Ubuntu 20.04 / Debian 10 (règle) |
| majeur | Noms récents (Core Ultra, Intel N…) sans verdict ; déduction de génération mal fondée | Appliqué : règle tirée de f1 (tous les Core i sont des Intel Core) ; tout autre nom → l'installation de WSL tranchera |
| mineur | Pourquoi le 64 bits | Appliqué : VS Code ne prend en charge Windows qu'en 64 bits (f12) |
| mineur | « au moins un AMD Opteron » | Appliqué : « chez AMD, avec les Opteron » |
| mineur | SVG « suis la leçon indiquée » ≠ liste ; texte trop petit à 328 px | Appliqué : « suis la liste sous l'arbre » ; viewBox 400, textes 18 à 21 px |
| mineur | SVG : WSL 2 hors Windows | Appliqué dans la liste (« ne concerne que Windows ») |
| mineur | RAM installée / utilisable ; build avant le point | Appliqué |
| mineur | « Plus de détails » sous Windows 11 | Appliqué : « sous Windows 10 surtout » |
| mineur | Ancien chemin Mac pour « Informations » | Appliqué : « À propos de ce Mac » (Apple 116943, f73) |
| mineur | Anciens GNOME | Appliqué : TODO élargi |
| mineur | Fatou : conclusion qui ne sort pas des relevés | Appliqué : « si ses autres points sont bons » |
| mineur | Processeur logique jamais défini | Non appliqué : aucune page lue ne le définit, et la leçon est à 2 000 mots ; signalé au mainteneur |

Point pour le mainteneur : AGENTS.md § 4 (« Windows 10 22H2… seule version qui reçoit encore des correctifs ») n'est vrai qu'avec l'inscription à l'ESU ; à dater.
