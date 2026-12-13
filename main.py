import gc
from _collections import _count_elements

try:
    import posix as _os
except ImportError:
    import os as _os

gc.disable()

TABLE = (
    b" " * 65
    + b"abcdefghijklmnopqrstuvwxyz"
    + b"      "
    + b"abcdefghijklmnopqrstuvwxyz"
    + b" " * 133
)

CHUNK = 131072


def process_file(in_path: str, out_path: str) -> None:
    with open(in_path, "rb") as f:
        t = f.read().translate(TABLE).decode("ascii")

    counts: dict[str, int] = {}
    n = len(t)
    if n <= CHUNK:
        _count_elements(counts, t.split())
    else:
        i = 0
        find = t.find
        while i < n:
            j = i + CHUNK
            if j >= n:
                _count_elements(counts, t[i:].split())
                break
            j = find(" ", j)
            if j == -1:
                _count_elements(counts, t[i:].split())
                break
            _count_elements(counts, t[i:j].split())
            i = j + 1

    if not counts:
        out = b""
    elif len(counts) <= 100:
        best = sorted(counts.items(), key=lambda p: (-p[1], p[0]))
        out = ("\n".join(f"{w} {c}" for w, c in best) + "\n").encode("ascii")
    else:
        cutoff = sorted(counts.values(), reverse=True)[99]
        above = []
        tied = []
        for w, c in counts.items():
            if c > cutoff:
                above.append((-c, w))
            elif c == cutoff:
                tied.append(w)
        above.sort()
        tied.sort()
        lines = [f"{w} {-nc}" for nc, w in above]
        need = 100 - len(above)
        if need:
            lines.extend(f"{w} {cutoff}" for w in tied[:need])
        out = ("\n".join(lines) + "\n").encode("ascii")

    with open(out_path, "wb") as f:
        f.write(out)


def main() -> None:
    if _os.__name__ == "posix":
        env = _os.environ
        in_dir = env.get(b"MAKEFUN_INPUT_DIR", b"/input").decode()
        out_dir = env.get(b"MAKEFUN_OUTPUT_DIR", b"/output").decode()
    else:
        env = _os.environ
        in_dir = env.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = env.get("MAKEFUN_OUTPUT_DIR", "/output")

    for name in _os.listdir(in_dir):
        if name.endswith(".in"):
            process_file(
                in_dir + "/" + name,
                out_dir + "/" + name[:-3] + ".out",
            )


if __name__ == "__main__":
    main()
