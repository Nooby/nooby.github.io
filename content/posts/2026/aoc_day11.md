---
title: "Advent of Code 2026 - Day 11: Sprawling Warehouse"
date: 2026-12-11
tags: [AdventOfCode, AoC2026]
---

Day 11, "Sprawling Warehouse", gives us a tiny assembly language with a single
register, the accumulator (`acc`). There are only two instructions,
`acc = acc + X` and `acc = X - acc`, each with an optional condition such as
`if acc < Y` or `if acc > Y`.

Part 1 was fairly straightforward, but for Part 2 I got a hint from a Reddit
thread discussing answers.

## Part 1: Running the program

We initialize the accumulator with the item number `2026` and execute the
instructions from top to bottom, skipping those whose condition doesn't match.
The final value is the location ID.

```go
acc := init
for _, inst := range program {
	if !conditionMatches(acc, inst) {
		continue
	}

	left, right := inst.operand, acc
	if inst.accFirst {
		left, right = right, left
	}

	switch inst.operation {
	case "+":
		acc = left + right
	case "-":
		acc = left - right
	}
}
```

## Part 2: Running it backward

It turns out the software actually works the other way around: it takes a
location ID and returns an item number. So we need to count every starting value
that ends at `2026`. Location IDs can be any integer, even negative ones, so
simply trying them all isn't a great option.

Instead, we start with the interval `[2026, 2026]` and process the instructions
in reverse. At each step, we ask: which values _before_ this instruction would
lead to a value in our current intervals?

Both operations are easy to invert. For `acc = acc + X`, we subtract `X` from
both ends of the interval. For `acc = X - acc`, the old value is `X - new`, which
also flips the interval: `[lo, hi]` becomes `[X - hi, X - lo]`.

Conditions are the interesting part, because there are two ways to arrive at a
value:

- **The instruction ran:** invert the interval, then keep only the values for
  which the condition is true.
- **The instruction was skipped:** the accumulator didn't change, so keep only
  the values of the current interval for which the condition is false.

The condition is always checked against the value _before_ the instruction,
which is why we invert first and clip afterwards in the first case.

```go
for _, ins := range slices.Backward(program) {
	var previous []interval

	for _, r := range values {
		if ins.cond == "" {
			previous = append(previous, inverse(r, ins))
			continue
		}

		executed := inverse(r, ins)
		if c, ok := clip(executed, ins.cond, ins.condOperand, true); ok {
			previous = append(previous, c)
		}

		if c, ok := clip(r, ins.cond, ins.condOperand, false); ok {
			previous = append(previous, c)
		}
	}

	values = normalize(previous)
}
```

After each instruction, `normalize` sorts the intervals and merges any that
overlap or touch, which keeps the list compact. Once we reach the top of the
program, the intervals contain exactly the location IDs that produce `2026`, so
the answer is the sum of their sizes. For the example program, that's 40.

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day11).
