"""Fastest maze shortest-path solver.

Bidirectional breadth-first search, one whole level at a time, always
expanding the smaller frontier.  Each maze is kept as a mutable byte
grid: the raw rows (their newline bytes act as the wall between the
end of one row and the start of the next) with one padding row of
walls above and below, so no neighbour step needs a bounds check and
no step can wrap around an edge.

Visited cells are marked in the grid itself, with a different byte
for each search direction.  When an expansion first steps onto a cell
marked by the other direction, the two frontier depths plus one is
the exact shortest distance: before that expansion no meeting had
happened, so the true distance exceeds the sum of the frontier
depths, and the meeting path is at most that sum plus one.

A one-cell frontier is walked directly along forced corridor moves
(exactly one open neighbour, no meeting) instead of paying the
level-loop and list overhead for every step; the walk stops at the
first branching cell, which the normal level expansion then handles.
That is what keeps long serpentines and perfect mazes cheap, where a
whole-grid-per-step search would run out of time.
"""

from os import listdir

FROM_START = 1
FROM_EXIT = 2


def solve(block):
    """Shortest S->E distance in one maze given as raw bytes, or -1."""
    nl = block.find(b"\n")
    width = len(block) if nl < 0 else nl
    stride = width + 1
    # Padding rows top and bottom; every row of the block already ends
    # with a newline except possibly the last one.
    grid = bytearray(b"#" * stride)
    grid += block
    if not block.endswith(b"\n"):
        grid += b"\n"
    grid += b"#" * stride

    start = grid.find(83)  # 'S'
    exit_ = grid.find(69)  # 'E'
    grid[start] = FROM_START
    grid[exit_] = FROM_EXIT

    front = [start]   # frontier of the side being expanded
    back = [exit_]    # frontier of the other side
    front_depth = 0
    back_depth = 0
    own = FROM_START
    other = FROM_EXIT
    g = grid

    while front:
        if len(back) < len(front):
            front, back = back, front
            front_depth, back_depth = back_depth, front_depth
            own, other = other, own
        if len(front) == 1:
            # Walk forced corridor moves from the single frontier
            # cell.  Each step is still one BFS level of this side,
            # so front_depth stays exact; a dead end here means this
            # side's whole region is explored and holds no exit.
            pos = front[0]
            while True:
                nxt_pos = -1
                branch = False
                nb = pos - 1
                cell = g[nb]
                if cell == 46:
                    nxt_pos = nb
                elif cell == other:
                    return front_depth + back_depth + 1
                nb = pos + 1
                cell = g[nb]
                if cell == 46:
                    if nxt_pos >= 0:
                        branch = True
                    else:
                        nxt_pos = nb
                elif cell == other:
                    return front_depth + back_depth + 1
                nb = pos - stride
                cell = g[nb]
                if cell == 46:
                    if nxt_pos >= 0:
                        branch = True
                    else:
                        nxt_pos = nb
                elif cell == other:
                    return front_depth + back_depth + 1
                nb = pos + stride
                cell = g[nb]
                if cell == 46:
                    if nxt_pos >= 0:
                        branch = True
                    else:
                        nxt_pos = nb
                elif cell == other:
                    return front_depth + back_depth + 1
                if branch:
                    break
                if nxt_pos < 0:
                    return -1
                g[nxt_pos] = own
                pos = nxt_pos
                front_depth += 1
            front = [pos]
        nxt = []
        append = nxt.append
        # The four neighbours are unrolled: building a tuple of them
        # for every cell measurably costs more than the checks.
        for pos in front:
            nb = pos - 1
            cell = g[nb]
            if cell == 46:  # '.'
                g[nb] = own
                append(nb)
            elif cell == other:
                return front_depth + back_depth + 1
            nb = pos + 1
            cell = g[nb]
            if cell == 46:
                g[nb] = own
                append(nb)
            elif cell == other:
                return front_depth + back_depth + 1
            nb = pos - stride
            cell = g[nb]
            if cell == 46:
                g[nb] = own
                append(nb)
            elif cell == other:
                return front_depth + back_depth + 1
            nb = pos + stride
            cell = g[nb]
            if cell == 46:
                g[nb] = own
                append(nb)
            elif cell == other:
                return front_depth + back_depth + 1
        front = nxt
        front_depth += 1
    return -1


def main():
    name = [n for n in listdir("/input") if n.endswith(".in")][0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    answers = [str(solve(block)) for block in data.split(b"\n\n") if block.strip()]
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
