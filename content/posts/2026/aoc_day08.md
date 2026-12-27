---
title: "Advent of Code 2026 - Day 8: Word Pass"
date: 2026-12-08
tags: [AdventOfCode, AoC2026]
---

Day 8 was difficult, but by far not as difficult as Day 7.

We start with a short seed and extend it in steps. Step `N` copies the `N`
letters starting at position `N`, reverses them, and appends the result. The
password is a substring of the resulting string.

## Part 1: Build the string

For Part 1, we can simply build the string until it's long enough to contain the
password. The one detail to watch out for is to copy the block before reversing
it, so the existing string isn't modified.

```go
n := 1
for len(b) < minLength {
	ext := []byte(b[n-1 : n-1+n])
	slices.Reverse(ext)
	b = append(b, ext...)
	n++
}
```

## Part 2: Work backwards

Part 2 adds 100 trillion to the start position. Building that string would take
around 100 TB of memory.

Instead, we can ask where a single character was copied from. If that source
position is still outside the seed, we ask the same question again, recursing
until we land in the seed.

Step `k` appends exactly `k` characters, so before it runs, the string has length
`seedLen + k(k-1)/2`. This lets us calculate which step wrote any position. If
the character is at offset `j` (starting at 0) within that step's block, the
reversal means it came from position `2k-1-j` (starting at 1).

For example, with the seed `abcde`, position 14 was written by step 4 at offset 2. It was therefore copied from position 5, which is the `e` in the seed.

In the code, a square root gives a close estimate of the step, and a short loop
corrects it. Note that `step` ends up as `k-1`:

```go
func charAt(seed string, position int64) byte {
	seedLen := int64(len(seed))
	pos := position - 1 // 0-based index
	if pos < seedLen {
		return seed[pos]
	}

	step := int64(math.Sqrt(float64(pos-seedLen) * 2))
	for seedLen+step*(step+1)/2 < pos+1 {
		step++
	}
	step--

	stepStart := seedLen + step*(step+1)/2
	stepOffset := step - (pos - stepStart)
	return charAt(seed, step+1+stepOffset)
}
```

Each password character is then looked up individually:

```go
password[i] = charAt(seed, start+part2Offset+int64(i))
```

This is very fast, because each jump goes from a position `p` to at most about
`2 * sqrt(2p)`. Even starting at 100 trillion, only a handful of recursive calls
are needed.

The full solution is on
[GitHub](https://github.com/Nooby/AoC26/tree/main/2026/day08).
