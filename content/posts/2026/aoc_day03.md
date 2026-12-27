---
title: "Advent of Code 2026 - Day 3: Foggy Forest"
date: 2026-12-03
tags: [AdventOfCode, AoC2026]
---

Day 3 turns a grid of trees into a search for squares: how many sets of four
trees sit exactly on the corners of one?

## Part 1: Grid-aligned squares

Part 1 only counts grid-aligned squares. The solution treats each tree as a
potential top-left corner and tries every side length that still fits inside the
grid. For each size, it checks the other three corners: top-right, bottom-left,
and bottom-right.

```go
m := min(len(row)-x, len(grid)-y)
for i := 1; i < m; i++ {
	right := x + i
	bottom := y + i

	if grid.Get(right, y) &&
		grid.Get(x, bottom) &&
		grid.Get(right, bottom) {
		count++
	}
}
```

Since every square has exactly one top-left corner, each is counted once.

## Part 2: Rotated squares

Part 2 allows squares at any rotation. Instead of starting from a corner and a
side length, the solution takes every pair of trees and treats it as a diagonal.
Rotating that diagonal by 90 degrees around its midpoint gives the other two
corners.

Not every pair works: some would put those corners between grid cells. With
`dx` and `dy` as the differences between the two trees, the corners have integer
coordinates only if `dx - dy` is even, so all other pairs are skipped.

```go
if (dx-dy)%2 != 0 {
	continue
}

bX := (tA.X() + tB.X() - dy) / 2
bY := (tA.Y() + tB.Y() + dx) / 2
cX := (tA.X() + tB.X() + dy) / 2
cY := (tA.Y() + tB.Y() - dx) / 2
```

A square is counted if both derived corners are inside the grid and contain
trees. This also covers the grid-aligned squares from Part 1. Each square has two
diagonals and is therefore found twice, so the final count is divided by two.

The full solution is available on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day03).
