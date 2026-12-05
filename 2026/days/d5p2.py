import sys

sys.setrecursionlimit(10**5)


class NoMatchError(Exception):
    pass


def solve(s: list[str]):
    def process(cur: str, btn: str):
        match btn:
            case b if btn.startswith("*"):
                return str(int(cur) * int(b[1:]))
            case b if btn.startswith("/"):
                if cur == "0":
                    return cur
                return str(int(cur) // int(b[1:]))
            case b if "->" in b:
                p, q = btn.split("->")
                return cur.replace(p, q)
            case "oct":
                return oct(int(cur))[2:]
            case "bksp":
                r = cur[: len(cur) - 1]
                if len(r) == 0:
                    return "0"
                return r
            case _:
                if cur == "0":
                    return btn
                return cur + btn

    curs = set()

    def go(cur):
        if cur in curs:
            return
        curs.add(cur)

        for j in range(len(s)):
            cur_nxt = process(cur, s[j])
            if len(cur_nxt) <= 4:
                go(cur_nxt)

    go("0") 
    cans = [int(cur) for cur in curs]
    return sum(cans)

s = sys.stdin.readline()
inst = [i.strip() for i in s.split(" ")]
inst = [i[1 : len(i) - 1] for i in inst]
print(solve(inst))
