def timeit(fn):
    import time
    def wrap(*a, **k):
        s = time.time()
        r = fn(*a, **k)
        print(f"{fn.__name__}: {time.time()-s:.4f}s")
        return r
    return wrap

def read(path):
    with open(path) as f:
        return f.read()

def write(path, data):
    with open(path, "w") as f:
        f.write(data)