import sys


def solve(s: str):
    for n in range(1, 1 + len(s)):
        grp = n * ['?']
        ok = True
        for i, ch in enumerate(s):
            if ch == '?':
                continue
            gi = i % n
            if ch != grp[gi]:
                if grp[gi] == '?':
                    grp[gi] = ch
                else:
                    ok = False
                    break
        if ok:
            return n

    return len(s)



ans = 0
for line in sys.stdin:
    l = line.strip()
    if len(l):
        c = solve(l)
        ans += c
print(ans)
