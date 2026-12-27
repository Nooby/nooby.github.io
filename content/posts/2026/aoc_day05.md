---
title: "Advent of Code 2026 - Day 5: Rhythmic Factory"
date: 2026-12-05
tags: [AdventOfCode, AoC2026]
---

Day 5 is about a "fancy microwave" with unusual buttons. The screen starts at 0,
and each button transforms the displayed value. A button can:

- append digits (`[9]`)
- multiply or divide, rounding down (`[*9]`, `[/2]`)
- replace every occurrence of some digits with others (`[1->9]`)
- convert the value to its octal representation (`[oct]`)
- remove the last decimal digit (`[bksp]`)

The parser turns each button into a function which takes an int argument and returns an int,
so both parts can treat every button the same way. The task is then to explore which
values are reachable and sum each distinct one once.

## Part 1: At most three presses

Part 1 expands the search level by level for exactly three rounds. Each round
presses every button on every value in the current frontier. All results go into
a global `reachable` set, which also contains the starting value 0.

The next frontier is deduplicated within its round. A value seen in an earlier
round may be expanded again, but with only three rounds, that's no problem. The
four-digit screen limit isn't introduced until Part 2, so it isn't applied here.

## Part 2: Any number of presses

Now there's no limit on button presses, but the screen only holds four digits. A
button that would exceed 9999 does nothing. Since doing nothing can't produce a
new value, the search can simply discard such results.

This is a breadth-first search that only queues values it hasn't seen before. It
ends once every queued value has been processed and no new ones have appeared.

With at most 10,000 possible screen values, each expanded only once, the search
space is small.

## Thoughts

This is a straightforward brute-force solution, but it's fast enough. I try to
keep the runtime under a second, and if I can do that with brute force, that's
good enough for me.

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day05).
