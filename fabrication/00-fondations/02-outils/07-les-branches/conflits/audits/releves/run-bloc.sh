#!/usr/bin/env bash
# Exécute le bloc de départ tel quel ; sed BSD (macOS) : -i devient -i ''
set -e
export HOME="$1" LC_ALL=C LANG=C
printf '[user]\n\tname = Aïcha Diallo\n\temail = aicha@example.com\n' > "$HOME/.gitconfig"
unset GIT_CONFIG_GLOBAL
sed() { if [ "$1" = "-i" ]; then shift; command sed -i '' "$@"; else command sed "$@"; fi; }
source "$2"
