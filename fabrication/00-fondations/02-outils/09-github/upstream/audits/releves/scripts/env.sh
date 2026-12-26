S=<dossier-temporaire>
export HOME=$S/home
export GIT_CONFIG_GLOBAL=$S/gitconfig
export GIT_CONFIG_NOSYSTEM=1
export LANG=C LC_ALL=C TZ=Africa/Lome
export GIT_EDITOR=true
GH=$S/github
KOFFI_DIR=$GH/koffi-kara-exemple/site-karite.git
AICHA_DIR=$GH/aicha-kara-exemple/site-karite.git
KOFFI_URL=git@github.com:koffi-kara-exemple/site-karite.git
AICHA_URL=git@github.com:aicha-kara-exemple/site-karite.git
export GIT_SSH_COMMAND=$S/scripts/faux-ssh.sh GIT_SSH_VARIANT=simple
r() { echo "$ $*"; eval "$@"; }
koffi() { git config user.name "Koffi Mensah"; git config user.email koffi@example.com; }
aicha() { git config user.name "Aïcha Diallo"; git config user.email aicha@example.com; }
