#!/usr/bin/env python3
"""playfair - Playfair cipher."""
import sys
def make_grid(key):
    seen, grid = set(), []
    for c in key.upper().replace("J","I") + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c.isalpha() and c not in seen: seen.add(c); grid.append(c)
    return grid
def find(grid, c):
    i = grid.index(c.upper().replace("J","I"))
    return i // 5, i % 5
def encrypt(text, key):
    grid = make_grid(key)
    text = text.upper().replace("J","I")
    text = "".join(c for c in text if c.isalpha())
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) and text[i+1] != a else "X"
        pairs.append((a, b))
        i += 2 if b != "X" or (i+1 < len(text) and text[i+1] != a) else 1
    result = []
    for a, b in pairs:
        r1, c1 = find(grid, a); r2, c2 = find(grid, b)
        if r1 == r2: result.append(grid[r1*5+(c1+1)%5] + grid[r2*5+(c2+1)%5])
        elif c1 == c2: result.append(grid[((r1+1)%5)*5+c1] + grid[((r2+1)%5)*5+c2])
        else: result.append(grid[r1*5+c2] + grid[r2*5+c1])
    return "".join(result)
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: playfair <key> <text>"); sys.exit(1)
    print(encrypt(" ".join(sys.argv[2:]), sys.argv[1]))
