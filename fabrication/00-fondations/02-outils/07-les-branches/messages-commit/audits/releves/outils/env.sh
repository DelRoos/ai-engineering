export HOME=<dossier-temporaire>/releves/messages-commit/v2/home GIT_CONFIG_GLOBAL=<dossier-temporaire>/releves/messages-commit/v2/home/.gitconfig TZ=Africa/Lome LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
export TERM=xterm-256color
export GIT_CONFIG_PARAMETERS="'color.ui'='never'" GIT_PAGER=cat
R=<dossier-temporaire>/releves/messages-commit/v2
# p : affiche la commande tapee, puis l'execute dans un pseudo-terminal
p() { printf '$ %s\n' "$1"; script -q /dev/null bash -c "stty cols 80 rows 24 2>/dev/null; $1" < /dev/null; }
