# Fabrication de la formation AI Engineer

Ce dossier garde **la trace de fabrication** du contenu de la formation : ce que Gemini a cherché, lu, pensé, décidé et
écrit, version après version, et ce que les contrôles en ont dit.

Seuls les fichiers utiles sont publiés : sources, pages lues, plans, leçons et leurs versions,
journaux, audits et relectures. Les fichiers lourds ou bruts (captures `visuel/`, sessions
`traces/`, `logs/`, transcriptions, `*.db`, `*.jsonl`, `*.log`) restent sur le PC de l'auteur :
ils sont ignorés par `.gitignore` et se régénèrent avec les outils de `outils/production/`.
Les chemins absolus et le nom de la machine ont été remplacés par des chemins relatifs
et des marqueurs neutres.

## Organisation

```
pages/                         # texte exact de chaque page lue (lire_page.py), .txt + .json
<etape>/<module>/
├── etat.yaml                  # où en est chaque leçon : étape, essais, résultat
└── <NN-chapitre>/<id-lecon>/
    ├── sources.yaml           # sources et faits, chaque fait avec sa citation exacte
    ├── plan.yaml              # plan de la leçon, décidé avant d'écrire
    ├── journal.md             # décisions, alternatives écartées, doutes (écrit par Gemini)
    ├── lecon.mdx              # version courante de la leçon
    ├── brouillons/vN.mdx      # chaque version, avant correction
    ├── traces/                # <etape>-<essai>.stream.jsonl et .session.jsonl (réflexions, outils)
    └── audits/                # <etape>-<essai>.yaml : contrôles automatiques et analyse des traces
```

Les outils qui écrivent ici sont dans `outils/production/` du dépôt principal.
