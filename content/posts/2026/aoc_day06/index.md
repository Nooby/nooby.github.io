---
title: "Advent of Code 2026 - Day 6: Obscured Airfield"
date: 2026-12-06
tags: [AdventOfCode, AoC2026]
---

Day 6 combines graph reconstruction with geometric transformations.
The input describes the wires between lights: an undirected
graph that forms a square grid. We have to untangle it and assign coordinates to each light.

## Part 1: Untangling the grid

Part 1 was fun. The goal is to find the ID of the light in the middle of the
grid.

The side length is the square root of the number of nodes, and the four corners
are easy to spot because they are the only nodes with exactly two neighbors. I
pick one corner as A, which serves as the origin. The two corners that are
`size - 1` steps away from it are its adjacent corners, B and C.

A breadth-first search from each of these three corners gives the distance to
every node. In a grid, this is the Manhattan distance, so the coordinates follow
directly:

```go
x := (distA[node] - distB[node] + size - 1) / 2
y := (distA[node] - distC[node] + size - 1) / 2
```

Why does this work? For a node at `(x, y)`, the distance to A is `x + y` and the
distance to B is `(size - 1 - x) + y`. Subtracting them cancels out `y`. The
same trick with C cancels out `x`.

With every light placed, the answer is simply the middle cell:

```go
middle := len(cells) / 2
answer := cells[middle][middle]
```

## Part 2: Finding the correct orientation

Part 2 was harder. The reconstructed grid may be rotated or mirrored, and we are
given the target coordinates of lights 1, 2 and 3.

I got stuck here for a long time until I figured out that you also have to
consider translation, not just flipping and rotating. My coordinates start at
one of the corners, while the puzzle's coordinate system has a different origin.

The solution tries all eight orientations of a square: the identity, three
rotations and four reflections. For each one, it uses light 1 as an anchor to
calculate the required translation, then checks all three targets:

```go
anchor := orientation.mapCoord(coordinates[anchorID])
translation := targets[anchorID].Sub(anchor)

for id, target := range targets {
	actual := orientation.mapCoord(coordinates[id]).Add(translation)
	if actual != target {
		matches = false
		break
	}
}
```

Once an orientation matches, the same transformation and translation are applied
to every light. All that is left is to read the coordinates of light 2026.

## Visualization

I also made a visualization of the untangled grid using [Graphviz](https://graphviz.org/) by writing each wire
as an edge in a `.dot` file and then rendering it using the 'neato' layout algorithm. 
The result is shown below.

{{< figure
  src="aoc_2026.06.svg"
  link="aoc_2026.06.svg"
  alt="The untangled light grid"
  caption="Lights 1 (red), 2 (green), 3 (blue) and 2026 (magenta)"
  width="600">}}

The full solution is available on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day06).
