# Journal — 0.0/terminal-bases (Claude, 30 novembre 2026)

## Recherche et extraction — 2026-11-30

### Décisions
- Ubuntu : documentation actuelle (Ctrl-C, Ctrl-Shift-C/V, historique, édition de la ligne). GNOME Terminal (fr) : copier-coller. Apple (fr) : raccourcis de Terminal (copier, coller, Tab, Commande+K).
- PowerShell 5.1 : about_PSReadLine (v2.0.0 fourni dans Windows PowerShell 5.1, console Windows), about_PSReadLine_Functions (Copier/CopyOrCancelLine, Coller, PreviousHistory, TabCompleteNext, mode Windows), about_Tab_Expansion, Clear-Host (alias clear, cls), ping (`-t`, Ctrl+C). Console de Windows 10 : page archive Microsoft (Édition rapide par défaut, Ctrl+C/Ctrl+V).
- bash et clear : pages de manuel sur man7.org (gnu.org injoignable depuis le PC de rédaction le 30 novembre 2026).
- Relevés du 30 novembre 2026 (Windows 10, PowerShell 5.1) : PSReadLine 2.0.0 en mode Windows ; complétion de `cd ~\Doc` en `C:\Users\<nom>\Documents` (TabExpansion2).

### Écarté
- Clic droit pour coller dans la console Windows : seules des pages non officielles ou des forums le décrivent.
- Faire lancer `ping -t 127.0.0.1` à l'apprenante : aucune page lue ne dit que 127.0.0.1 ne consomme pas de données ; la leçon cite `ping -t` comme exemple de Microsoft sans le faire lancer.

### Doutes
- Flèche Haut et Ctrl+C dans le Terminal du Mac : non documentés dans la page Apple lue → `TODO(vérifier)` dans la leçon.
- La page sur la console de Windows 10 parle de l'Invite de commandes ; PowerShell 5.1 tourne dans la même console de Windows (f15) : rapprochement présenté sans affirmer davantage.

## Plan et rédaction — 2026-11-30

### Décisions
- Mécanisme central : pourquoi `Ctrl+C` a deux sens (plus ancien que le copier-coller), puis les solutions de chaque système ; schéma de ce double sens.
- Tableau récapitulatif par système (utile pour réviser).
- Règle de la formation rappelée : ne coller que des commandes sûres, lues avant `Entrée`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Avant que Ctrl+C veuille dire copier… C'est aussi le cas de Ctrl+V » | f2 |
| « Ctrl+C sert d'abord à arrêter… ^C » | f1 |
| « Windows PowerShell 5.1 est fourni avec… PSReadLine, 2.0.0 » ; « console habituelle » | f14, f15 |
| « Édition rapide, activé par défaut » ; « puis Ctrl+C » | f12, f13 |
| « Ctrl+C copie le texte sélectionné… sinon annule la ligne » | f16 |
| « Ctrl+V, ou Maj+Inser » | f17 |
| « Dans le Terminal d'Ubuntu, Ctrl+C ne sert pas à copier » | f9 |
| « Ctrl+Maj+C, ou clic droit Copier » ; « Ctrl+Maj+V… Coller » | f7, f8 |
| « Dans une application normale, Ctrl+V sans Maj » | f3 |
| « Mac : Commande+C, Commande+V » | f10, f11 |
| « Tu apprends davantage en tapant » | f4 |
| « Ne colle que des commandes de la formation… » | règle de la formation |
| « flèche Haut… flèche Bas » | f5 |
| « PowerShell fait la même chose avec la flèche Haut » | f18 |
| « Dans bash… la flèche Haut… sur la plupart des claviers » | f25 (« on some keyboards » → « peut aussi être liée » ; voir relecture) |
| « Déplace le curseur… Retour arrière… Suppr » | f6 |
| « Dans PowerShell, noms de commandes et paths se complètent » | f20 |
| « Dans bash, Tab tente de compléter » | f26 |
| « Mac : Tab » ; « Commande+K » | f28, f29 |
| « ping -t… Ctrl+C l'arrête et quitte » | f24 |
| « clear ou cls… alias de Clear-Host » ; « efface tout… remontre l'invite » ; « seul l'affichage » | f23, f21, f22 |
| « Sous Linux, clear efface l'écran et, si possible… » | f27 |
| Complétion de `cd ~\Doc` | relevé du 30 novembre 2026 |

## Corrections après la relecture 1 (expert) — 2026-11-30

2 bloquants, 5 majeurs, 11 mineurs (`audits/relecture-1-expert.md`). Leçon réécrite.

- Bloquants appliqués : `Ctrl+C` sans sélection laisse la ligne à l'écran et ouvre une nouvelle invite (f30), plus « ligne qui disparaît » (leçon et cadre) ; Ubuntu Desktop (GNOME) distingué d'Ubuntu dans WSL : dans la console Windows, `Ctrl+Maj+C/V` est une option à activer (blog Microsoft, f33), renvoyée à la leçon `wsl`.
- Majeurs appliqués : console (souris, condition *Enable Ctrl key shortcuts*, f32 ; cochée sur le PC de rédaction, relevé `CtrlKeyShortcutsDisabled = 0`) distinguée de PSReadLine (ligne) ; danger du collage au clic droit (f31) → `Ctrl+V` puis relire ; complétion à plusieurs noms (PowerShell : nom suivant à chaque `Tab`, relevé `Desktop`, `Documents`, `Downloads` ; Mac : deux `Tab`, f34) ; `clear`/`cls` : l'affichage effacé ne se relit plus ; phrase sur l'ancienneté des raccourcis alignée sur la source.
- Mineurs appliqués : `^C` attribué au Terminal d'Ubuntu ; « programme qui attend ta saisie » (f35) ; phrase sur bash et la flèche Haut retirée ; justification du mini-exercice 1 ; guillemets possibles autour d'un path avec espace ; schéma (en haut, « ne copie pas », Ubuntu Desktop) ; `Commande+K` pour le Mac dans le tableau.
- Reste : 2 `TODO(vérifier)` : libellé français et réglage par défaut de l'option *Enable Ctrl key shortcuts* ; flèche Haut et `Ctrl+C` sur Mac.
