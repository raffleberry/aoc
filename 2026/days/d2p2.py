from collections import defaultdict
import sys

def solve():
    instr = sys.stdin.readline().strip()
    fmt = "roygbv"
    tot_trav = 0
    pos = 0
    imp = defaultdict(int)
    for i in instr:
        imp[i] += 1

    while True:
        cans = []
        for nc in fmt:
            if imp[nc] == 0:
                continue
            npos = fmt.find(nc)
            if npos == -1:
                continue
            if npos <= pos:
                trav = len(fmt) - pos + npos
            else:
                trav = npos - pos
            cans.append((trav, npos, nc))
        if len(cans) == 0:
            break
        cans = sorted(cans, reverse=True)
        tot_trav += cans[0][0]
        pos = cans[0][1]
        imp[cans[0][2]] -= 1


    print(tot_trav)
solve()