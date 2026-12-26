source <dossier-temporaire>/outils/commun.sh
cd ~/kara-git-log-avance
echo "=== REGEX DE BASE (relecture 1)"
r 'git log --oneline --author="Koffi|Aïcha"'
r 'git log --oneline -E --author="Koffi|Aïcha"'
r 'git log --oneline --author="Ko+ffi"'
r 'git log --oneline -E --author="Ko+ffi"'
