import sys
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

    def go(res: list[int]):
        if len(res) == 3:
            can = "0"
            for j in res:
                can = process(can, s[j])
            curs.add(can)
            return

        for j in range(len(s)):
            res.append(j)
            go(res)
            res.pop()

    go([])
    cans = sorted([int(cur) for cur in curs])
    return sum(cans)

s = sys.stdin.readline()
inst = [i.strip() for i in s.split(" ")]
inst = [i[1 : len(i) - 1] for i in inst]
print(solve(inst))
