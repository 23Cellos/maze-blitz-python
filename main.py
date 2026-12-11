import os
from pathlib import Path

WALL = 35  # '#'


def solve_one(rows, height, width):
    padded = width + 2
    grid = bytearray(b"#" * ((height + 2) * padded))
    start = -1
    goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * padded + 1
        grid[base:base + width] = row
        sc = row.find(b"S")
        if sc >= 0:
            start = base + sc
        ec = row.find(b"E")
        if ec >= 0:
            goal = base + ec
    visited = bytearray(len(grid))
    queue = [start]
    visited[start] = 1
    head = 0
    dist = 0
    while head < len(queue):
        for _ in range(len(queue) - head):
            cur = queue[head]
            head += 1
            for nb in (cur - 1, cur + 1, cur - padded, cur + padded):
                if grid[nb] != WALL and not visited[nb]:
                    if nb == goal:
                        return dist + 1
                    visited[nb] = 1
                    queue.append(nb)
        dist += 1
    return -1


def solve_bytes(data):
    lines = data.splitlines()
    pos = 0
    total = int(lines[pos])
    pos += 1
    answers = []
    for _ in range(total):
        parts = lines[pos].split()
        pos += 1
        height = int(parts[0])
        width = int(parts[1])
        rows = lines[pos:pos + height]
        pos += height
        answers.append(str(solve_one(rows, height, width)))
    return ("\n".join(answers) + "\n").encode()


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for in_path in sorted(input_dir.glob("*.in")):
        result = solve_bytes(in_path.read_bytes())
        out_path = output_dir / (in_path.stem + ".out")
        out_path.write_bytes(result)
        os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
