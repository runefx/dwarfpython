p = print
r = range
l = len
inp = input

def pj(*a): print(*a, sep=" | ")
def pf(x, n=2): print(f"{x:.{n}f}")
def rd(path):
    with open(path) as f: return f.read()
def wr(path, d):
    with open(path, "w") as f: f.write(d)