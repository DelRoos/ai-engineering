#!/bin/bash
# Usage: run.sh fichier-de-commandes ; affiche "$ cmd" puis la sortie
export HOME=/home/awa/releves/home
export LANG=C LC_ALL=C TZ=Africa/Lome
export PATH=/usr/local/bin:/usr/bin:/bin
cd "$HOME"
while IFS= read -r line; do
  case "$line" in
    "#="*) echo "=== ${line#\#=}"; continue;;
    "#!"*) eval "${line#\#!}"; continue;;   # commande cachée (dates)
  esac
  echo "\$ $line"
  eval "$line"
done < "$1"
