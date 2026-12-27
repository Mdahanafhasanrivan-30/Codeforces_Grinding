# Day 02

## 2280A - Are They the Same?

[Problem](https://codeforces.com/problemset/problem/2280/A) | Rating: 1000 | [Solution](2280A_Are_They_the_Same.py)

**Approach:** Adding or subtracting 2 lets an element reach any number with the same parity, so only even and odd matter. I sort both arrays by parity, evens first, and compare them position by position. If the parities match, nothing is needed. If they differ, the only way to change parity is `2*a[i]+k`, which always has the same parity as `k`:
- even to odd works only when `k` is odd
- odd to even works only when `k` is even

If any position can't be fixed, the answer is NO.

**Edge cases:**
- The order of `b` doesn't matter because the result only has to be a permutation. Sorting by parity lines up as many matching elements as possible.
- When `k` has the wrong parity for the change, I mark it as impossible straight away and never enter the loop.
- When `k` has the right parity, one `2*a[i]+k` step is always enough, so the `while True` loop ends on its first pass.
