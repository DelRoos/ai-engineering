"""Nettoie une transcription de `script` : ce que le terminal affiche vraiment."""
import re
import sys

t = open(sys.argv[1], encoding="utf-8", errors="replace", newline="").read()
t = t.replace("^D\x08\x08", "")          # echo du Ctrl+D de fin de saisie de script
t = re.sub(r"[^\n]*\r\x1b\[K", "", t)   # ligne effacee par le terminal (hint de l'editeur)
t = t.replace("\r", "")
open(sys.argv[2], "w", encoding="utf-8", newline="").write(t)
