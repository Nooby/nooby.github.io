---
title: "Advent of Code 2026 - Day 2: Fulminating Farmland"
date: 2026-12-02
tags: [AdventOfCode, AoC2026]
---

Starting off easy.

A robot travels along waypoints in a repeating cycle of six colors: red,
orange, yellow, green, blue, and violet. It starts on red, and each instruction
sends it forward to the next waypoint of the given color.

To calculate with colors, I map each one to its position in the cycle:

```go
var positions = map[rune]int{
	'r': 0,
	'o': 1,
	'y': 2,
	'g': 3,
	'b': 4,
	'v': 5,
}
```

## Part 1: Follow the program

I read the program one rune at a time. The distance to the next target is a bit
of modular arithmetic. The one catch: targeting the current color means
traveling a full cycle (6), not 0.

```go
dist := (target - current + 6) % 6
if dist == 0 {
	dist = 6
}

total += dist
current = target
```

## Part 2: Rearrange the program

Now we may reorder the instructions, always picking the one that moves the
robot the farthest. Only the number of instructions per color matters, so while
reading the input I just count them:

```go
remaining[target]++
instCount++
```

Then, for each step, I check which colors are still available, pick the
farthest one by calculating the distance for each, and decrement its count.

For example, `rybryb` is rearranged into `rrbbyy`, increasing the total
distance from 16 to 32.

With only six colors to check per step, both parts run in O(n) time.

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day02).
