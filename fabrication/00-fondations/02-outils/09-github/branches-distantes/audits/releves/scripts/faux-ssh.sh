#!/bin/sh
# Faux ssh : ne se connecte a rien, lance la commande Git dans un dossier local.
shift
cd <dossier-temporaire>/ssh-essai/github && exec sh -c "$*"
