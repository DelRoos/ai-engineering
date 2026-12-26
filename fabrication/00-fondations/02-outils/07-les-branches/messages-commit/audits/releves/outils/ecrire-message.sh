#!/bin/sh
# Simule la saisie dans nano : garde une copie du modele, puis ecrit le message.
[ -n "$MODELE_COPIE" ] && cp "$1" "$MODELE_COPIE"
cat "$MESSAGE" > "$1"
