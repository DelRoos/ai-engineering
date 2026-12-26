D=<dossier-temporaire>
export HOME=$D/home
export GIT_CONFIG_GLOBAL=$D/gitconfig
export GIT_CONFIG_NOSYSTEM=1
export LANG=C LC_ALL=C TZ=Africa/Lome
r() { echo "$ $*"; eval "$@"; }
koffi() { git config user.name "Koffi Mensah"; git config user.email koffi@example.com; }
aicha() { git config user.name "Aïcha Diallo"; git config user.email aicha@example.com; }
export GIT_SSH_COMMAND=$D/scripts/fakessh
export GIT_SSH_VARIANT=simple
