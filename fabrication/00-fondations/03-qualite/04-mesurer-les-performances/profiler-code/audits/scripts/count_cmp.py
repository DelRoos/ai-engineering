from day_stats import read_transfers
seen=[];n=0
for t in read_transfers("transfers.csv"):
    c=t["client"]
    if c in seen: n+=seen.index(c)+1
    else: n+=len(seen); seen.append(c)
print(n)
