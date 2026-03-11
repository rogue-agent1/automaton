#!/usr/bin/env python3
"""automaton — Cellular automaton (1D elementary + 2D Game of Life). Zero deps."""

def elementary_ca(rule, width=80, steps=40, init=None):
    if init is None:
        state = [0] * width
        state[width // 2] = 1
    else:
        state = list(init)
    lines = []
    for _ in range(steps):
        lines.append(''.join('█' if c else ' ' for c in state))
        new = [0] * width
        for i in range(width):
            l = state[(i-1) % width]
            c = state[i]
            r = state[(i+1) % width]
            pattern = (l << 2) | (c << 1) | r
            new[i] = (rule >> pattern) & 1
        state = new
    return lines

def game_of_life(grid, steps=10):
    rows, cols = len(grid), len(grid[0])
    frames = []
    for _ in range(steps):
        frames.append([''.join('█' if c else '·' for c in row) for row in grid])
        new = [[0]*cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                neighbors = sum(grid[(r+dr)%rows][(c+dc)%cols]
                    for dr in (-1,0,1) for dc in (-1,0,1) if (dr,dc) != (0,0))
                if grid[r][c]:
                    new[r][c] = 1 if neighbors in (2,3) else 0
                else:
                    new[r][c] = 1 if neighbors == 3 else 0
        grid = new
    return frames

def main():
    print("Rule 110 (elementary CA):\n")
    for line in elementary_ca(110, 60, 20):
        print(f"  {line}")

    print("\nGame of Life (glider):\n")
    grid = [[0]*20 for _ in range(15)]
    # Glider
    for r, c in [(1,2),(2,3),(3,1),(3,2),(3,3)]:
        grid[r][c] = 1
    frames = game_of_life(grid, 5)
    for i, frame in enumerate(frames):
        print(f"  Step {i}:")
        for line in frame:
            print(f"    {line}")

if __name__ == "__main__":
    main()
