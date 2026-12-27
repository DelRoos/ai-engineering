import cProfile
from time import perf_counter
import day_stats as d
t=d.read_transfers("transfers.csv")
def m(f):
    r=[]
    for _ in range(3):
        s=perf_counter(); f(t); r.append(perf_counter()-s)
    return min(r)
for f in (d.count_bad_ids,d.total_fees,d.count_clients):
    a=m(f)
    p=cProfile.Profile(); p.enable(); b=m(f); p.disable()
    print(f.__name__, f"{a:.4f} {b:.4f}")
