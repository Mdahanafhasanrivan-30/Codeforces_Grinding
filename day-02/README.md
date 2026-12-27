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

### First attempt (rejected)

[2280A_Are_They_the_Same_rejected.py](2280A_Are_They_the_Same_rejected.py) got Wrong Answer. I keep it here to remember what went wrong:

- **Extra output:** the `input()` prompts and the debug prints of `n`, `k` and the arrays go to the output, so the judge rejects it.
- **Only one test case:** it reads `tc` but never loops over the test cases.
- **Flags:** all three flags start as False and all three must become True to print YES. Two identical arrays already give NO.
- **Wrong idea:** it tries to reach the exact value of `b[i]` with `2*a[i]+k` alone. Since +2 and -2 are allowed, only the parity has to match.
- **Order:** it compares `a[i]` with `b[i]` without sorting, but the result can be any permutation of `b`.

**What I changed in the accepted version:** I loop over every test case, print only the answer, start the flags as True, sort both arrays by parity and compare parity instead of exact values.
