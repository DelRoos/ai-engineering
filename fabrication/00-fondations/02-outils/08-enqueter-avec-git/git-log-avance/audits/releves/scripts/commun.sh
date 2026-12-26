# Fonctions de relevé (non montrées dans la leçon)
export HOME=<dossier-temporaire>/home
export TZ=Africa/Lome
export LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export GIT_CONFIG_NOSYSTEM=1
# sed GNU (Ubuntu) -> sed BSD (macOS) pour -i
sed() { if [ "$1" = "-i" ]; then shift; command sed -i '' "$@"; else command sed "$@"; fi; }
r() { printf '$ %s\n' "$1"; eval "$1"; }
quand() { export GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1"; }
