# Relecture expert (étape 8) — 0.2/fusionner — 25 décembre 2026

Relecteur : sous-agent relecteur-expert sans le contexte de la rédaction.

Relecture expert (étape 8) de `fusionner`, 25 décembre 2026 (macOS, Git 2.54.0). 0 bloquant, 4 majeurs, 12 mineurs. Fond juste, sorties vraies.

Lancé : contenu.py sans --lecon : 16 bloquants front matter attendus ; 1 873 mots, aucune phrase de plus de 20 mots. sources.py : 0 bloquant, 8 alertes fait-sans-renvoi. Rejoué dans un dépôt neuf (exemples 1–3, erreurs, mini-exercice 2) : même structure, seuls identifiants et heure changent ; vérifiés `Fast-forward (no commit created; -m option ignored)`, `Merge branch 'page-equipe'`, `Already up to date.`, refus `not fully merged` avec deux lignes hint ; `git branch --merged` affiche `* main`. Schéma lisible (14,4 px à 360 px). Citations f11, f12, f14, f15, f23, f24, f25 et PRE-MERGE CHECKS contrôlées (pages/478a532531ca935b.txt).

Points tranchés : les 8 alertes fait-sans-renvoi sont acceptées (sorties reproduites à l'identique ; la preuve est le relevé, à garder) ; garder `ort` mais « son ancien nom » est faux ; la simplification de -d est acceptable à l'étape 0, verdict pour la suite à ajouter.

- [majeur] lecon.mdx:169 — « d'anciens tutoriels affichent recursive, son ancien nom » est faux : ort est une autre stratégie qui a remplacé recursive par défaut ; le nom recursive ne désigne ort que depuis Git 2.50. Preuve f12 : « The previous recursive strategy was the default strategy for resolving two heads from Git v0.99.9k until v2.33.0 » et « was redirected to mean ort in v2.50.0 ». Correction : « D'anciens tutoriels, comme Pro Git, affichent recursive : c'était la stratégie par défaut avant ort. Depuis Git 2.50, ce nom désigne ort[^git-merge-doc]. »
- [majeur] lecon.mdx:48 — La limite de l'analogie dit « il relie des instantanés déjà enregistrés » : faux pour le merge commit (nouvel instantané), contredit la ligne 40. Preuve f8 : « Git crée un nouvel instantané qui résulte de la fusion à trois sources ». Correction : « Git ne recopie rien à la main : soit il déplace une étiquette, soit il enregistre un nouvel instantané relié aux deux branches. »
- [majeur] lecon.mdx:66 — Condition perdue : Pro Git ne dit « sans risque » que pour les branches sans le préfixe * ; git branch --merged liste aussi la branche courante (Awa verra `* main`). Preuve f21. Correction : « …celles qui n'ont pas l'étoile *. L'étoile marque ta branche courante, qui apparaît toujours dans la liste. »
- [majeur] lecon.mdx:75-76 — `mkdir site-kara` peut échouer (le chapitre 6, 06-git-sur-ton-pc.mdx:641, fait créer `site-kara`) ; ensuite cd et git init -q la mettent dans l'ancien dépôt sans message ; le dossier de départ n'est pas dit (dépôt dans un dépôt possible). Correction : `cd ~` et un nom propre à la leçon, ou dire quoi faire si le dossier existe.
- [mineur] lecon.mdx:20 — « La documentation de Git le demande » : la source dit « you should ». Écrire « le conseille », puis « Sinon, fais d'abord un commit (ou mets ton travail de côté, leçon stash). »
- [mineur] lecon.mdx:56 — « Sans -m, Git ouvre ton éditeur » : préciser « quand Git crée un merge commit » (rien ne s'ouvre en fast-forward) ; utile : les lignes en # sont ignorées.
- [mineur] lecon.mdx:64 et 250 — Condition de -d « pour l'instant » sans la suite. Ajouter : « Quand ta branche suivra une branche en ligne (chapitre GitHub), Git vérifiera plutôt qu'elle est fusionnée dans cette branche-là[^git-branch-doc]. »
- [mineur] lecon.mdx:244-248 et 252 — Lignes hint (`git config set …`, sous-commande récente) absentes ou différentes avec un Git plus ancien. Préciser qu'elles peuvent manquer et qu'Awa n'a pas à lancer la commande proposée.
- [mineur] lecon.mdx:226 — « (sortie relevée le 25 décembre 2026) » sans bloc de sortie. Montrer un petit bloc text (`Already up to date.`, puis ls sur main) ou retirer la parenthèse.
- [mineur] lecon.mdx:72 et 112 — Supposer aussi init.defaultBranch = main (sinon `fatal: invalid reference: main`) ; sous l'exemple 2, dire que ses identifiants, nom et date seront différents.
- [mineur] lecon.mdx:218 — page-contact n'a qu'un commit : « son commit est fondu dans la ligne droite ».
- [mineur] lecon.mdx:268 — Mini-exercice 1 ambigu (cas 1 : les commits de page-equipe apparaissent dans l'historique de main). Écrire « combien de commits Git crée pendant la fusion ».
- [mineur] lecon.mdx:38 — Le pourquoi de l'ancêtre commun reste descriptif : un cas concret (une ligne présente dans C4, absente de C3 : ajoutée sur main ou supprimée par Aïcha ? seul C2 tranche). Suggestion.
- [mineur] assets/fusionner-schema.svg — Code visuel différent entre les deux cas (« main avant » encadré en pointillés en haut, simple texte en bas) ; couleurs sans légende ; environ 16 éléments pour 8 au plus. Même cadre dans les deux cas, légende, nom prix-2027 aussi dans le texte du cas 2 (ligne 36).
- [mineur] lecon.mdx:327 et glossaire proposé — « il a deux parents » trop absolu pour le glossaire : « au moins deux parents (deux quand on fusionne une seule branche) » ; fast-forward : « étiquette » dans la leçon, « pointeur » dans le journal : un seul mot. Catégories A justes.
- [mineur] journal.md, relevés — Les relevés ne sont que dans le scratchpad : copier les transcriptions (sortie.txt, sortie-ff-m.txt, sortie-mini2.txt) dans le dossier de la leçon (règle commune 2 : audits/releves/).

Rien à signaler : sécurité (-D signalé), licences (courtes citations), interdits, renvois justes, mini-exercice 2 juste.
Non vérifié : version de Git introduisant advice.forceDeleteBranch et la forme minuscule « not fully merged » ; version d'apparition de `git config set` ; Ubuntu installé par défaut par wsl --install ; la leçon config-git (core.editor nano, init.defaultBranch main).
