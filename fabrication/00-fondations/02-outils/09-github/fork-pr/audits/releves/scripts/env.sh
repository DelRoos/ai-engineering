D="$(cd "$(dirname "$0")/.." && pwd)"
export HOME="$D/home"
export GIT_CONFIG_GLOBAL="$D/gitconfig"
export GIT_CONFIG_NOSYSTEM=1
export LANG=C LC_ALL=C TZ=Africa/Lome
export GIT_TERMINAL_PROMPT=0
export GIT_SSH_COMMAND="$D/scripts/fakessh" GIT_SSH_VARIANT=simple
r() { echo "$ $*"; eval "$@"; }
koffi() { git config user.name "Koffi Mensah"; git config user.email koffi@example.com; }
aicha() { git config user.name "Aïcha Diallo"; git config user.email aicha@example.com; }
