import sys, re
S = "<dossier-temporaire>"
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
out = []
for line in raw.split("\n"):
    segs = [s for s in line.split("\r") if s.strip()]
    line = segs[-1] if segs else ""
    out.append(line.rstrip())
out = [l for l in out if not re.match(r"^(remote: )?(Counting|Compressing|Writing|Unpacking) objects: +\d+% \(\d+/\d+\)$", l)]
out = [l.replace("^D", "") for l in out]
t = "\n".join(out)
t = t.replace(S + "/github/koffi-kara-exemple/site-karite.git", "git@github.com:koffi-kara-exemple/site-karite.git")
t = t.replace(S + "/github/aicha-kara-exemple/site-karite.git", "git@github.com:aicha-kara-exemple/site-karite.git")
t = t.replace(S + "/github/koffi-kara-exemple/site-karite", "github.com:koffi-kara-exemple/site-karite")
t = t.replace(S + "/github/aicha-kara-exemple/site-karite", "github.com:aicha-kara-exemple/site-karite")
t = t.replace(S + "/home", "/home/awa")
t = t.replace(S + "/pc-koffi", "/home/koffi")
t = t.replace(S, "<dossier-temporaire>")
open(sys.argv[2], "w", encoding="utf-8").write(t)
