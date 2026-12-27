---
title: "Advent of Code 2026 - Day 10: Icy Expanse"
date: 2026-12-10
tags: [AdventOfCode, AoC2026]
---

Day 10 has us guiding groups of robots through frozen mazes into shelters. It
also makes for a nice visualisation, and I was comfortable with the pathfinding
because I had worked with something similar before at the Open University (OU).

## A useful property of the maps

In the example maps, each robot sits in its own walled-off section with one
shelter. My solution relies on this: it never checks whether two robots occupy
the same tile or end up in the same shelter. On maps where robots can reach each
other, it would need extra logic.

## Part 1: One robot at a time

Each robot can be moved independently, so I use a breadth-first search (BFS) to
find the shortest path from each robot to its nearest shelter. Adding these path
lengths gives the total for an area, and multiplying the area totals gives the
answer.

## Part 2: Broadcast mode

Now every instruction moves the whole group, and a robot that would hit a wall
stays where it is. The paths can no longer be solved separately, so I use A\*
with:

- **State:** the positions of all robots, stored in a fixed-size array so it can
  be used as a map key (up to 12 robots)
- **Edge:** one broadcast instruction (up, down, left or right)
- **Cost:** the number of instructions so far
- **Heuristic:** each robot's distance to its nearest shelter, taking the
  largest of these values

The distances are precomputed with a single BFS starting from all shelters at
once. The heuristic never overestimates, because one instruction brings each
robot at most one step closer to a shelter. The search is therefore guaranteed
to find a shortest sequence. When the heuristic reaches zero, every robot is on
a shelter.

Generating the next state looks like this:

```go
next := current.state

for i := range a.Robot {
	if position, ok := a.CanMove(current.state[i], direction); ok {
		next[i] = position
	}
}
```

The search records the previous state and direction for each new state, which
lets me reconstruct the instruction sequence. As in Part 1, the final answer is
the product of the shortest lengths for all areas.

## Visualisation

For both parts, I draw the robots' paths onto the map using arrows, combining
them where a path crosses or revisits a tile.

<pre style="line-height: 1em;font-size: 0.75em;">
█████████████████████████████████
█♜█     █♜→→→↓█↓█♜→→→↓  █♜█→→↓█ █
█↓█ █ █████ █↓█↕█ ███↓█ █↓█↑█↓█ █
█↓  █ █ █   █→→↕█ █↓←←█ █↓█↑█↓█ █
█↓███ █ ███████↓█ █↓█████↓█↑█↓█ █
█↓█ █   █     █↓█ █↓█   █→→↑█→→↓█
█↓█ █████ █ ███↓█ █↓█ █████████↓█
█→→→→→→⌂█ █    ⌂█ █→→→→⌂█      ⌂█
█████████████████████████████████
█████████████████████████████████████████████████
█♜↔←█ █     █   █♜→↧←   █       █♜█   █         █
█↓█ █ █ ███ █ █ █ █↓█ ███ █████ █↓█ ███ ███████ █
█↓█ █ █ █ █   █ █ █↓█ █   █   █ █↓█ █     █     █
█↓█ █ █ █ █████ █ █↓█ █ █ █ ███ █↓█ █ ███ █████ █
█↓█   █   █     █ █↓█ █ █ █ █   █↓█ █ █   █   █ █
█↓███████ █ █████ █↓███ █ █ █ ███↓█ █ █ ███ █ ███
█↓█     █ █   █ █ █→→↓█ █ █ █   █↓  █ █     █   █
█↓█ ███ █ ███ █ █ ███↓█ ███ ███ █↓███ █████ ███ █
█↓█ █ █   █ █   █ █↓←←█     █ █ █↓█   █→→↓█ █→→↓█
█↓█ █ █████ ███████↓█████████ █ █↓█ ███↑█↓███↑█↓█
█↓  █ █  →→↓█  ↓█↓←←█→→→→↓    █ █↓█ █→→↑█→→↓█↑█↓█
█↓███ █ █↑█↓█ █↕█↓█ █↑███↓█████ █↓███↑█████↓█↑█↓█
█→→↓█   █↑█↓█ █↕█↓█ █↑█ █↓█     █→→→→↑█ █↓←←█↑█↓█
███↓█████↑█↓███↕█↓███↑█ █↓█ ███████████ █↓███↑█↓█
█  →→→→→→↑█→→→→⌂█→→→→↑  █→→→→→→⌂█        →→→→↑█⌂█
█████████████████████████████████████████████████
</pre>

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day10).
