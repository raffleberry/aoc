from collections import defaultdict
from curses import nonl
import sys

def solve():
    instr = sys.stdin.readline()
    fmt = "roygbv"
    tot_trav = 0
    pos = 0


    for i in instr:
        npos = fmt.find(i)
        if npos == -1:
            continue
        trav = 0
        if npos <= pos:
            trav = len(fmt) - pos + npos
        else:
            trav = npos - pos
        # print(trav)
        tot_trav += trav
        pos = npos

    print(tot_trav)
solve()