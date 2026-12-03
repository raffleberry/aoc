import sys

def solve():
    mp = []
    for line in sys.stdin:
        l = line.strip()
        if len(l):
            mp.append(l)
    ans = 0
    n, m = len(mp), len(mp[0])
    for i in range(n):
        for j in range(m):
            for p in range(j+1, m):
                d = p - j
                if i+d >= n or j+d >= m:
                    continue
                for s in range(d):
                    if mp[i][s+j] == "#" and mp[i+d][j+d-s] == "#" and mp[s+i][j+d] == "#" and mp[i+d-s][j] == "#":
                        ans += 1
    print(ans)

solve()