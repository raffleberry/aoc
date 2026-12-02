from collections import defaultdict
import sys

def solve():
    a = defaultdict(int)
    for line in sys.stdin:
        d = line.strip()
        if len(d) != 0:
            i = int(d)
            a[i] += 1
    k1,k2,k3 = 0,0,0
    v1,v2,v3 = 1e9,1e9,1e9
    for k, v in a.items():
        if v < v3:
            k3, v3 = k, v
        if v3 < v2:
            k2, k3 = k3, k2
            v2, v3 = v3, v2
        if v2 < v1:
            k2, k1 = k1, k2
            v2, v1 = v1, v2
    print(k1,k2,k3, k1*k2*k3)
    print(v1,v2,v3)
solve()