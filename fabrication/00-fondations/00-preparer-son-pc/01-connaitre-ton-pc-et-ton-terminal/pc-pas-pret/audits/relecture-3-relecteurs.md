# Relecture 3 de la leçon pc-pas-pret — 26 novembre 2026

Vérification par le pilote de la version corrigée (v4), sans nouveau tour de relecteurs. Les points de la relecture 2 sont appliqués (ordre sauvegarde → disque → mise à jour, « si Windows Update propose 22H2 », ESU par pays, Linux ancien, exemple adapté). Mais pour tenir 800 mots, le texte est devenu **télégraphique** : ce n'est pas du niveau B1, Awa ne peut pas le suivre seule.

## Décision du mainteneur (26 novembre 2026) : la leçon ne traite plus que Windows

- La partie « Autres cas » (Mac, Linux, RAM, cœurs ; l.39-49) **sort de cette leçon** : elle devient la leçon suivante `autres-cas` « Sur Mac, sous Linux, ou avec peu de RAM ou de cœurs : que faire ». Ici, il reste une seule phrase de renvoi : « Tu es sur Mac ou sous Linux, ou ton PC a peu de RAM ou de cœurs ? Vois la leçon « Sur Mac, sous Linux, ou avec peu de RAM ou de cœurs : que faire ». » Le paragraphe sur la virtualisation (l.41) reste, en une phrase. Le nettoyage du disque sur Mac et sous Linux (l.15) part aussi dans `autres-cas`.
- Retire de `sources.yaml` les faits qui ne servent plus ici, mais **garde-les au journal** (liste des faits retirés) : la leçon suivante s'en servira.
- Avec la place gagnée, **réécris en phrases complètes**, niveau B1, 20 mots au plus par phrase, sans abréviations ni raccourcis. Exemples à réécrire : « Hors forfait, ouvre… » (dis « avec une connexion qui n'utilise pas ton forfait »), « compte Microsoft en ligne, non enfant », « refuse-le sur partage de connexion », « Sinon, utilise l'Assistant… » (sinon quoi ?), « Synchronise seulement tes paramètres… » (sans lien avec ce qui précède), « N'achète rien pour les 2 cœurs » (l'exemple ne parle plus de cœurs).
- Longueur : 800 mots au plus, bloquant.

## Points à corriger aussi

1. **l.5** : le renvoi `[^microsoft-fin-support-w10]` sur « le partage de connexion utilise ton forfait (frais possibles, plusieurs Go) » ne prouve pas la phrase : c'est une règle de la formation, sans renvoi. Retire « (frais possibles, plusieurs Go, TODO(vérifier)) ».
2. **l.3** : l'introduction annonce Aminata en une phrase sans dire le problème que règle la leçon. Pars du problème concret (le pourquoi avant le comment).
3. **l.9** : « sous Windows, Mac ou Linux » : la leçon ne traite plus que Windows.
4. **l.27** : « 22H2 (conseillé) garde normalement tes fichiers (TODO(vérifier): KB5015684) » : aucune page lue ne le dit ; garde le TODO, mais en phrase claire.
5. **l.31** : l'ordre est confus : dis d'abord ce qui arrive si Windows Update ne propose pas 22H2 (Assistant Mise à jour sur la page « Télécharger Windows 10 »), puis, à part, la fin du support et l'ESU.
6. **Mini-exercice** : Kofi a 4 Go et la virtualisation désactivée : la réponse sur les 4 Go et la virtualisation renvoie maintenant aux leçons concernées, ou retire ces données de l'énoncé.
