export HOME=<dossier-temporaire>/home
export GIT_CONFIG_GLOBAL=<dossier-temporaire>/gitconfig
export GIT_CONFIG_NOSYSTEM=1
export LANG=C.UTF-8 LC_ALL=C.UTF-8 TZ=Africa/Lome
export PYTHONDONTWRITEBYTECODE=1
r() { echo "$ $*"; eval "$@"; }
koffi() { git config user.name "Koffi Mensah"; git config user.email koffi@example.com; }
aicha() { git config user.name "Aïcha Diallo"; git config user.email aicha@example.com; }
export PYTHON_COLORS=0
tape() { echo "$ python3 total.py   # saisie : $1"; expect -c "spawn -noecho python3 total.py; expect \"(kg) : \"; send \"$1\r\"; expect eof" | tr -d '\r'; }
