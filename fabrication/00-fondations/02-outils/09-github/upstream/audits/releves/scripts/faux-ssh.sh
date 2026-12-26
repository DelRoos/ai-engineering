#!/bin/bash
# Faux ssh : aucun réseau. Exécute la commande git demandée sur les dépôts nus locaux.
GH=<dossier-temporaire>/github
cmd="${@: -1}"
cd "$GH" && eval "$cmd"
