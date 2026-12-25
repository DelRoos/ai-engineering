# premier-programme réécrite par Claude Code, puis relecture 2 — 28 novembre 2026

Réécriture « fournie » : mécanisme de print en 6 étapes, schéma, 3 exemples (tableau de Fatou ; texte ou nombre ; sep et end), 3 erreurs, 2 mini-exercices, À retenir. Versions : `versions/v1/` (Gemini), `versions/v2/` (première réécriture Claude).

## Awa : aucun blocage, mini-exercices réussis, « assez fournie, pas trop lourde »
Corrigé : numérotation du schéma alignée (2 à 6), légende ␣/↵ et texte/nombre ; guillemets français refusés ; encadré SyntaxError en puces, message de la parenthèse oubliée ; « dans un script » pour print seul ; sep à retenir pour le mini-exercice 2 ; lignes en plus du message d'erreur annoncées ; « une espace » ; « par défaut » défini ; guillemet qui ferme le texte reformulé ; sep/end expliqués ; guillemets simples comme solution ; « fictif » retiré ; « tu taperas tout cela à la leçon suivante » dès l'introduction.

## Expert : 0 bloquant, 4 majeurs, 7 mineurs
Corrigé : l'interpréteur vérifie d'abord l'écriture, puis exécute (une SyntaxError arrête tout, une NameError arrive après les lignes faites) ; print seul « dans un script » ; « print écrit du texte » au lieu de « un écran n'affiche que du texte » ; messages des guillemets courbes et de `Print` (« Did you mean ») ; « sur la même touche » retiré ; phrase des arguments nommés coupée ; schéma.
Pour le mainteneur : glossaire (argument, argument nommé, syntaxe, SyntaxError, NameError, saut de ligne) ; colonne « argument » de la fiche ; licence CS50 à renseigner.

## Contrôles
contenu.py --lecon --executer : 0 bloquant, 0 alerte (≈ 1 570 mots). sources.py : 0 bloquant, 0 alerte. visuel.py sur l'aperçu des 5 leçons : 0 bloquant, 0 alerte.
