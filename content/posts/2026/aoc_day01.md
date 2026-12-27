---
title: "Advent of Code 2026 - Day 1: Dusty Shed"
date: 2026-12-01
tags: [AdventOfCode, AoC2026]
---

I've attempted a few Advent of Code events since 2017, but I never really had
time in December to complete many days. This year I have a bit more time.

## The puzzle

[Day 1](https://adventofcode.com/2026/day/1) sends us to a dusty shed to load
supplies onto a Christmas train. We get a list with one ID per container, and
each ID stands for a type of item. There are six types we care about, but nobody
remembers which ID is which.

- **Part 1:** multiply the three most common IDs.
- **Part 2:** multiply the three least common IDs.

## Counting and sorting

Both parts need the same information, so I only build it once. First, I count
how often each ID appears using a map. Go maps have no defined iteration order,
so I then move the entries into a slice sorted from highest to lowest count.

```go
counts := make(map[string]int)
for _, id := range ids {
	counts[id]++
}

list := make([]entry, 0, len(counts))
for key, value := range counts {
	list = append(list, entry{key, value})

	// Move the new entry left until the slice is sorted again.
	for i := len(list) - 1; i > 0 && list[i].value > list[i-1].value; i-- {
		list[i], list[i-1] = list[i-1], list[i]
	}
}
```

This is an insertion sort. With `n` containers and `k` distinct IDs, counting
takes expected O(n) time and sorting takes O(k²) in the worst case. That would
be a poor choice for many distinct IDs, but it's perfectly fine for a handful.

## Solving both parts

With the slice sorted, Part 1 multiplies the first three IDs (`list[:3]`), and
Part 2 multiplies the last three (`list[len(list)-3:]`).

[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day01)
