#!/usr/bin/env bash
# usage: setup_conflits.sh <dir>
set -e
export LC_ALL=C LANG=C GIT_CONFIG_GLOBAL=/dev/null
rm -rf "$1"; mkdir -p "$1"; cd "$1"
git init -q -b main
git config user.name "Aïcha Diallo"; git config user.email "aicha@example.com"; git config init.defaultBranch main
printf '# Catalogue de la coopérative de Kara\n\nBeurre de karité brut : 2 500 FCFA le kilo\nSavon au karité : 500 FCFA le pain\n' > catalogue.md
printf '# Contact\n\nCoopérative de karité, Kara (Togo)\n' > contact.md
git add . && git commit -q -m "Catalogue et page contact"
git switch -q -c ajout-pot
git config user.name "Koffi Mensah"; git config user.email "koffi@example.com"
sed -i '' 's/^Beurre de karité brut : 2 500 FCFA le kilo$/Beurre de karité brut : 2 500 FCFA le pot de 1 kg/' catalogue.md
printf 'Horaires : du lundi au samedi, 8 h - 17 h\n' >> contact.md
git commit -q -am "Vendre le beurre en pot de 1 kg, ajouter les horaires"
git switch -q main
git config user.name "Aïcha Diallo"; git config user.email "aicha@example.com"
sed -i '' 's/^Beurre de karité brut : 2 500 FCFA le kilo$/Beurre de karité brut : 2 750 FCFA le kilo/' catalogue.md
git commit -q -am "Nouveau prix du beurre brut : 2 750 FCFA"
