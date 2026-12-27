---
title: "Advent of Code 2026 - Day 12: Unfathomable Workshop"
date: 2026-12-12
tags: [AdventOfCode, AoC2026]
---

Finally, the last day of Advent of Code 2026! I learned a lot about Go and algorithms this year, 
and I am looking forward to next year. I also want to go back and attempt previous years, 
as I have never completed more than a couple of days when I attempted these challenges in the past.

Day 12 has no real Part 2. The second star is just a check that you already
have the other 23 stars.

The workshop is built by recursively replacing each room with a template of
other rooms. After eight expansions, every room is turned into its actual
layout of walls and floors, and we need the shortest path from the left edge to
the right edge. The final grid is far too large to build (almost 10 million
tiles wide in the example), so we need a shortcut.

## Summarizing rooms

All copies of a room type at the same expansion level are identical. Instead of
building the grid, my solution stores one summary per room type and level: the
shortest distances between its four central doorways (left, right, top and
bottom).

The base summaries come directly from the room layouts. For each level, the
code turns every room template into a small graph. Each cell has four doorway
nodes, connected using the distances from the child room's summary. Facing
doorways of neighboring cells are connected with a cost of one step. Dijkstra's
algorithm then calculates the summary of the new, larger room.

Simplified, the main loop looks like this:

```go
for level := 0; level <= expansions; level++ {
	next := make(map[byte]roomSummary, len(rooms))
	for name, room := range rooms {
		next[name] = summarizeTemplate(room.template, children)
	}
	children = next
}
answer := children[root][left][right]
```

The first pass handles the initial template, followed by one pass for each of
the eight expansions. The answer is the left-to-right distance in the final
summary of room `T`.

## A caveat

Expanded rooms actually have more than one opening on each side, but my summary
only keeps the central one. This keeps every summary at a tiny 4×4 table, but
it ignores other possible routes. It worked for this puzzle, but it is not
guaranteed to find the shortest path for arbitrary room layouts.

The full code is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day12).
