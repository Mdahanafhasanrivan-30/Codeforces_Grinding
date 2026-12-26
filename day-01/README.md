# Day 01

## 4A - Watermelon

[Problem](https://codeforces.com/problemset/problem/4/A) | Rating: 800 | [Solution](4A_Watermelon.py)

**Approach:** The watermelon has to be split into two parts that both weigh an even number of kilos. Two even numbers always add up to an even number, so an odd weight can never work. Any even weight from 4 up can be split as 2 and the rest.

**Edge cases:** A weight of 2 is even, but it only splits into 1 and 1, so I check for it separately and print NO.

## 96A - Football

[Problem](https://codeforces.com/problemset/problem/96/A) | Rating: 900 | [Solution](96A_Football.py)

**Approach:** I compare each player with the next one and count the matching neighbours in a row. Seven players of the same team standing together make six matching pairs, so the situation is dangerous once the count reaches 6.

**Edge cases:**
- The count goes back to 0 when the team changes, but only if it is still below 6. A dangerous run in the middle of the string is not lost when the team changes after it.
- The loop stops one position before the end, so `inp[i+1]` never goes out of range.
- With a single player the loop does not run at all, and the answer is NO.
