---
title: "Advent of Code 2026 - Day 7: Lava Flows"
date: 2026-12-07
tags: [AdventOfCode, AoC2026]
---

Day 7 lulls you in with a fairly easy Part 1 and then hits you
with a much harder Part 2.

## Part 1: Following the dependencies

To find the `SHOVEL`, I first collect everything it depends on with a
breadth-first traversal. Walking that list in reverse guarantees that each
location's dependencies are resolved before the location itself: `at`
instructions provide the starting points, and offsets and midpoints are
calculated from there.

This relies on every location needed for the `SHOVEL` having exactly one
instruction and on there being no circular dependencies.

## Part 2: Solving a system of equations

For `X`, following dependencies is no longer enough. Instead, every instruction,
including the seemingly unrelated ones, becomes a vector equation:

| Instruction             | Equation          |
| ----------------------- | ----------------- |
| `A is at x,y`           | `A = (x,y)`       |
| `A is dx,dy from B`     | `A - B = (dx,dy)` |
| `A is between B and C`  | `2A - B - C = (0,0)` |

Many people reach for a solver like Z3, but I wanted to stick to Go without any
third-party solver, so I wrote a small Gaussian elimination.

Equations are added one at a time. Each variable can have one "pivot" equation,
in which it is the first variable. If a new equation starts with a variable that
already has a pivot, I eliminate that variable and repeat until the equation
either becomes a new pivot or has no variables left. In the latter case, a
non-zero right-hand side means the constraints contradict each other.

To stay with integers, I don't divide by the pivot coefficient. Instead, I
cross-multiply the two equations:

```go
for index, coefficient := range row.coefficients {
	row.coefficients[index] = coefficient * pivotCoefficient
}

for index, coefficient := range pivot.coefficients {
	row.addCoefficient(index, -rowCoefficient*coefficient)
}
```

The right-hand side is transformed in the same way. Afterwards, each equation is
divided by its greatest common divisor to keep the numbers small.

The neat trick is the variable order: `X` is deliberately placed last. A pivot
equation only contains its pivot variable and variables that come after it, so
the pivot for `X` can only contain `X`. No back substitution is needed:

```go
row, ok := pivots[indices["X"]]
```

If that equation has a coefficient of 1, its right-hand side is the answer.

The idea for Part 2 came from a Reddit thread. The useful shift was to stop
solving backward from `X` and instead build the complete system of equations
and solve it forward.

The full code is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day07).
