# Journal de fabrication — 0.1 / mode-interactif

## Plan

- **Décisions** :
  - Respect strict de l'ordre des notions : `variables` est la leçon 4 (après `mode-interactif`), et `nombres`/`operateurs` sont au chapitre 2. On ne présente donc pas l'affectation générale de variables (`=`), ni `//`, `%`, `**`. On se concentre sur le REPL, `+`, `-`, `*`, `/`, `()`, le retour décimal de `/`, et le raccourci `_` en lecture seule.
  - Fil rouge : Fatou à Sandaga (Dakar), complété par Moussa à Abidjan et Aïcha à Cotonou.
  - Analogie ardoise de brouillon vs cahier de comptes (avec sa limite sur l'historique).
- **Écarté** :
  - `//`, `%`, `**` (traités en profondeur dans `0.1/operateurs`).
  - Affectation de variables `x = ...` (traitée dans `0.1/variables`, leçon suivante).
- **Doutes** : aucun.

## Rédaction

- **Structure** : problème (calculs rapides à Sandaga), mécanisme du mode interactif / REPL en 4 temps + schéma SVG, calculatrice (`+`, `-`, `*`, `/`, `()`, point décimal), raccourci `_`, navigation et sortie (`quit()`, `Ctrl+D`, `Ctrl+Z`, `Ctrl+C`), 3 exemples progressifs, 3 erreurs fréquentes, 2 mini-exercices, À retenir.
- **Schéma SVG** : `assets/mode-interactif-schema.svg` en `viewBox="0 0 360 390"`, boucle REPL visible avec flèche de retour et sortie `quit() / Ctrl+D`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Hors environnement virtuel sous Ubuntu (WSL) ou Linux, la commande s'appelle souvent python3. » | f6 |
| « Sous Windows natif, tu peux aussi taper py si le lanceur py.exe est installé. » | f7 |
| « Lorsque l'interpréteur lit tes commandes directement depuis un terminal, il passe en mode interactif. » | f1 |
| « Il affiche d'abord un message de bienvenue qui indique son numéro de version. » | f3 |
| « C'est l'invite principale du mode interactif. » | f2 |
| « Le mode interactif Python, lui, garde l'historique de ta session tant que tu ne le fermes pas. » | f5 |
| « Lire (Read) : Python affiche >>> et attend que tu tapes une expression puis Entrée. » | f2 |
| « Évaluer (Eval) : dès que tu valides, Python calcule la valeur de ton expression. » | f8 |
| « Afficher (Print) : Python affiche aussitôt le résultat sur la ligne suivante… » | f8 |
| « Dans les exemples de ce cours, les lignes sans >>> représentent toujours la sortie de Python. » | f13 |
| « Il affiche l'invite secondaire ... (trois points) pour te montrer qu'il attend la suite. » | f2 |
| « En mode interactif, Python fonctionne comme une calculatrice de bureau. » | f8 |
| « Quatre signes couvrent les calculs de base : +, -, *, / » | f9 |
| « Les parenthèses () servent à grouper les calculs… » | f9 |
| « En Python, la division classique / renvoie toujours un nombre avec un point décimal… » | f10 |
| « En mode interactif, Python te facilite la tâche : il range automatiquement le dernier résultat affiché dans un nom spécial, le tiret bas _. » | f11 |
| « Ensuite, utilise _ uniquement en lecture : ne lui attribue jamais toi-même une valeur avec =… » | f12 |
| « Sur la plupart des systèmes, le mode interactif permet de modifier une ligne et de rappeler l'historique. » | f5 |
| « Deux méthodes fonctionnent : quit(), Ctrl+D (Unix), Ctrl+Z (Windows). » | f4 |
| « Cela déclenche une interruption utilisateur (KeyboardInterrupt), annule la saisie en cours et te ramène à >>>. » | f14 |
