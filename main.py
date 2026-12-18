"""Fastest Python 3.13 maze shortest-path solver.

Reads the test's mazes from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and
writes one answer line per maze to /output/<id>.out (or
$MAKEFUN_OUTPUT_DIR): the number of moves in a shortest path from S to
E, or -1 when no path exists.

Method: a bidirectional breadth-first search, one level at a time,
always expanding the smaller frontier, over a byte grid padded with a
wall border, so a neighbour is plain index arithmetic (+-1, +-W) with no
bounds checks. Walls are folded into the distance arrays (-2), so each
neighbour costs a single list lookup. The best meeting found so far is
kept, and the search stops as soon as the two frontier depths sum past
it: any path shorter than the best would already have been met by then,
so the best is the shortest path. A maze with no walls at all is
answered at once by its Manhattan distance. Only the standard library
is used; `os` is the one import.
"""

import os

WALL = 35  # ord('#')
INF = 1 << 30


def _solve(block):
    rows = block.split(b"\n")
    if rows and rows[-1] == b"":
        rows.pop()
    C = len(rows[0])
    s = block.find(b"S")
    e = block.find(b"E")
    sr, sc = divmod(s, C + 1)
    er, ec = divmod(e, C + 1)
    # No walls at all: the Manhattan distance is the shortest path.
    if WALL not in block:
        return abs(sr - er) + abs(sc - ec)
    W = C + 2
    wall = b"#" * W
    grid = wall + b"".join(b"#" + r + b"#" for r in rows) + wall
    si = (sr + 1) * W + sc + 1
    ei = (er + 1) * W + ec + 1
    # Distance arrays, -1 unvisited, -2 wall, >= 0 distance.
    dist_s = [-2 if c == WALL else -1 for c in grid]
    dist_e = dist_s[:]
    dist_s[si] = 0
    dist_e[ei] = 0
    fs = [si]
    fe = [ei]
    ds = 0
    de = 0
    best = INF
    while fs and fe:
        if ds + de >= best + 1:
            break
        if len(fs) <= len(fe):
            nxt = []
            ap = nxt.append
            nd = ds + 1
            for u in fs:
                v = u - W
                if dist_s[v] == -1:
                    dv = dist_e[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_s[v] = nd
                        ap(v)
                v = u + W
                if dist_s[v] == -1:
                    dv = dist_e[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_s[v] = nd
                        ap(v)
                v = u - 1
                if dist_s[v] == -1:
                    dv = dist_e[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_s[v] = nd
                        ap(v)
                v = u + 1
                if dist_s[v] == -1:
                    dv = dist_e[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_s[v] = nd
                        ap(v)
            fs = nxt
            ds = nd
        else:
            nxt = []
            ap = nxt.append
            nd = de + 1
            for u in fe:
                v = u - W
                if dist_e[v] == -1:
                    dv = dist_s[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_e[v] = nd
                        ap(v)
                v = u + W
                if dist_e[v] == -1:
                    dv = dist_s[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_e[v] = nd
                        ap(v)
                v = u - 1
                if dist_e[v] == -1:
                    dv = dist_s[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_e[v] = nd
                        ap(v)
                v = u + 1
                if dist_e[v] == -1:
                    dv = dist_s[v]
                    if dv >= 0:
                        cand = nd + dv
                        if cand < best:
                            best = cand
                    else:
                        dist_e[v] = nd
                        ap(v)
            fe = nxt
            de = nd
    return best if best < INF else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    in_path = os.path.join(in_dir, in_name)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    out_lines = []
    append_line = out_lines.append
    for block in data.split(b"\n\n"):
        if block:
            append_line(str(_solve(block)))

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out_lines))
        f.write("\n")


if __name__ == "__main__":
    main()
