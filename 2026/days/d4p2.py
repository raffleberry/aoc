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


lines = sys.stdin.readlines()
line = "".join([line.strip() for line in lines if len(line.strip()) > 0])
print(solve(line))
