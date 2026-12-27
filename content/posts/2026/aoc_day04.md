---
title: "Advent of Code 2026 - Day 4: Perilous Pier"
date: 2026-12-04
tags: [AdventOfCode, AoC2026]
---

Day 4 is about reprinting damaged barcodes. The printer repeats a sequence of
color instructions until the barcode has the desired length, and we want the
shortest sequence that matches every readable color. Unreadable positions (`?`)
are wildcards.

## Finding the shortest period

In other words, we are looking for the smallest period of a string with
wildcards. I try every period `k`, starting at 1. Each period has `k` instruction
slots, and position `i` of the barcode is printed by slot `i % k`.

All slots start out as `?`, meaning "no color required yet". I then walk through
the barcode and skip the unknown positions. A known color either claims its empty
slot or has to agree with the color already there. On the first conflict, I move
on to the next period. The first period without any conflict is the answer.

```go
slot := i % k
if instructions[slot] == '?' {
	instructions[slot] = color
} else if instructions[slot] != color {
	matches = false
	break
}
```

A period equal to the barcode's length can never cause a conflict, so every
non-empty barcode has a solution. In the worst case this takes O(n²) time for a
barcode of length n, but stopping at the first conflict helps to skip bad periods
early.

## Part 1

Each line is a separate barcode, so I find the shortest period for every line and
add them up.

## Part 2

It turns out the lines were one giant barcode all along. I join them without the
newlines and run the same function once on the result. Luckily, my approach from
Part 1 was already fast enough, so Part 2 needed hardly any new code.

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day04).
