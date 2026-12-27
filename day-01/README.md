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

### First attempt (buggy)

[96A_Football_buggy.py](96A_Football_buggy.py) gives wrong answers. I keep it here to remember what went wrong:

- **Checks too late:** the counts are only compared with 7 after the loop ends, and a team change resets them. A dangerous run that ends before the last player is lost, so `00000001` gives NO instead of YES.
- **Counts the second player twice:** `inp[1]` is counted before the loop and again when the loop starts at 1. So `0111111`, with only six 1s in a row, gives YES instead of NO.
- **Single player:** `inp[1]` doesn't exist when there is only one player, so the program crashes.

**What I changed in the accepted version:** I count matching neighbours instead of players, start from the first player, and keep the count once it reaches 6.
