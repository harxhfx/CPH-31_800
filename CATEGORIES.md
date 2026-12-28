# DSA Category Guide (`CPH-31_800`)

A beginner-friendly guide explaining what each category folder in this repository means, how to recognize it in a problem, the core idea behind it, and which problems here use it.

---

## Quick Overview

| Category | Count | One-Line Meaning |
|---|---:|---|
| [Bit Manipulation](#1-bit-manipulation) | 1 | Solving problems using binary bit operations like XOR (`^`), AND (`&`), OR (`\|`). |
| [Brute Force](#2-brute-force) | 1 | Trying all small possibilities directly when input limits allow it. |
| [Constructive](#3-constructive) | 8 | Building any valid answer/array that satisfies the given rules. |
| [Game Theory](#4-game-theory) | 2 | Finding who wins when two players both play optimally (no mistakes). |
| [Greedy](#5-greedy) | 5 | Making the best local choice step by step to get the best overall result. |
| [Implementation](#6-implementation) | 2 | Translating the problem rules cleanly into loops, conditions, and tracking. |
| [Math](#7-math) | 5 | Using formulas, sums, digit counts, or simple algebra instead of simulation. |
| [Number Theory](#8-number-theory) | 1 | Working with divisibility, GCD, LCM, primes, or factors. |
| [Parity](#9-parity) | 3 | Using even/odd properties to decide what is possible or minimum. |
| [Permutation](#10-permutation) | 1 | Reasoning about arrangements containing each number `1` to `n` once. |
| [Sorting](#11-sorting) | 1 | Ordering elements (or checking if elements can be ordered). |
| [Two Pointers](#12-two-pointers) | 1 | Tracking or shrinking from both ends (or two indices) at the same time. |

---

## 1. Bit Manipulation

- **What it means:** Working directly with the binary (0s and 1s) form of numbers using operators like XOR (`^`), AND (`&`), OR (`|`), and shifts.
- **How to spot it:** The problem explicitly mentions bitwise XOR/AND/OR, toggling bits, or cancelling duplicate numbers.
- **Key beginner trick (XOR):** `a ^ a = 0` and `a ^ 0 = a`, and order does not matter.
- **Problems in this repo:**
  - `1805A` — We Need the Zero: [Code](Bit_Manipulation/1805A.py) | [Note](notes/1805A.jpg)

## 2. Brute Force

- **What it means:** Trying every allowed move or candidate answer directly instead of finding a fancy formula.
- **How to spot it:** Very small constraints (for example, `n * m <= 25`) or a process that finishes in just a few steps.
- **Key beginner trick:** Check the worst-case number of steps first; if it is tiny, a simple loop is fast and bug-free.
- **Problems in this repo:**
  - `1881A` — Don't Try to Count: [Code](Brute_Force/1881A.py) | [Note](notes/1881A.jpg)

## 3. Constructive

- **What it means:** Instead of finding one unique number, you must *build* an array, sequence, or set of steps that obeys all the rules (or prove it is impossible).
- **How to spot it:** Statements that say *"output any valid array"*, *"print YES and an example"*, or *"find any sequence of moves"*.
- **Key beginner trick:** Look for the simplest valid pattern (like repeating `1`s or `2`s, putting `max` first, or pairing `x` with `(n + 1) - x`).
- **Problems in this repo:**
  - `1761A` — Two Permutations: [Code](Constructive/1761A.py) | [Note](notes/1761A.jpg)
  - `1783A` — Make it Beautiful: [Code](Constructive/1783A.py) | [Note](notes/1783A.jpg)
  - `1831A` — Twin Permutations: [Code](Constructive/1831A.py) | [Note](notes/1831A.jpg)
  - `1837A` — Grasshopper on a Line: [Code](Constructive/1837A.py) | [Note](notes/1837A.jpg)
  - `1845A` — Forbidden Integer: [Code](Constructive/1845A.py) | [Note](notes/1845A.jpg)
  - `1859A` — United We Stand: [Code](Constructive/1859A.py) | [Note](notes/1859A.jpg)
  - `1862B` — Sequence Game: [Code](Constructive/1862B.py) | [Note](notes/1862B.jpg)
  - `1890A` — Doremy's Paint 3: [Code](Constructive/1890A.py) | [Note](notes/1890A.jpg)

## 4. Game Theory

- **What it means:** Two players take turns following fixed rules, and both play perfectly. You need to figure out who is guaranteed to win.
- **How to spot it:** Phrases like *"First and Second take turns"*, *"Alice and Bob"*, and *"both play optimally"*.
- **Key beginner trick:** Work backward from winning positions or look for an invariant (like remainders mod `3` or who gets the extra shared turn).
- **Problems in this repo:**
  - `1858A` — Buttons: [Code](Game_Theory/1858A.py) | [Note](notes/1858A.jpg)
  - `1899A` — Game with Integers: [Code](Game_Theory/1899A.py) | [Note](notes/1899A.jpg)

## 5. Greedy

- **What it means:** Choosing the locally best option right now (smallest gap, fewest flips, biggest bottleneck) because it always leads to the best final answer.
- **How to spot it:** Words like *"minimum operations"*, *"minimum tank size"*, or *"maximum possible"* where one obvious bottleneck controls the whole answer.
- **Key beginner trick:** Always test your greedy idea on a small counterexample before trusting it.
- **Problems in this repo:**
  - `1834A` — Unit Array: [Code](Greedy/1834A.py) | [Note](notes/1834A.jpg)
  - `1853A` — Desorting: [Code](Greedy/1853A.py) | [Note](notes/1853A.jpg)
  - `1878A` — Daytona Cost: [Code](Greedy/1878A.py) | [Note](notes/1878A.jpg)
  - `1900A` — Cover in Water: [Code](Greedy/1900A.py) | [Note](notes/1900A.jpg)
  - `1901A` — Line Trip: [Code](Greedy/1901A.py) | [Note](notes/1901A.jpg)

## 6. Implementation

- **What it means:** No hidden formula or heavy algorithm — the task is turning the described rules directly into clean, bug-free code.
- **How to spot it:** Scoring grids, counting streaks, or straightforward step-by-step simulation.
- **Key beginner trick:** Break the rules into small checks and watch edge cases (like array boundaries, index `0` vs `9`, or resetting a streak counter).
- **Problems in this repo:**
  - `1829B` — Blank Space: [Code](Implementation/1829B.py) | [Note](notes/1829B.jpg)
  - `1873C` — Target Practice: [Code](Implementation/1873C.py) | [Note](notes/1873C.jpg)

## 7. Math

- **What it means:** Using arithmetic, sums, digit length, absolute values, or simple equations to jump straight to the answer in a few lines.
- **How to spot it:** Large input numbers (up to `10^9` or `10^18`), sums that cancel out, coordinate moves, or patterns across powers of 10.
- **Key beginner trick:** Write out a few small examples on paper; a formula often shows up immediately.
- **Problems in this repo:**
  - `1766A` — Extremely Round: [Code](Math/1766A.py) | [Note](notes/1766A.jpg)
  - `1788A` — One and Two: [Code](Math/1788A.py) | [Note](notes/1788A.jpg)
  - `1806A` — Walking Master: [Code](Math/1806A.py) | [Note](notes/1806A.jpg)
  - `1866A` — Ambitious Kid: [Code](Math/1866A.py) | [Note](notes/1866A.jpg)
  - `1877A` — Goals of Victory: [Code](Math/1877A.py) | [Note](notes/1877A.jpg)

## 8. Number Theory

- **What it means:** Properties of integers — divisibility, greatest common divisor (GCD), least common multiple (LCM), and prime numbers.
- **How to spot it:** The problem explicitly talks about `gcd`, `lcm`, divisors, remainders, or *"divides"*.
- **Key beginner trick:** Adding more numbers can only keep `gcd` the same or make it smaller (`gcd(a, b, c) <= gcd(a, b)`).
- **Problems in this repo:**
  - `1789A` — Serval and Mocha's Array: [Code](Number_Theory/1789A.py) | [Note](notes/1789A.jpg)

## 9. Parity

- **What it means:** Focusing only on whether numbers are **even** or **odd**, instead of their exact values.
- **How to spot it:** Sums, products, coins, or swaps where only even/odd behavior matters (for example, `odd + odd = even`, `even + odd = odd`).
- **Key beginner trick:** Replace numbers mentally with `E` (even) and `O` (odd) — many tricky problems collapse into 2–3 lines.
- **Problems in this repo:**
  - `1777A` — Everybody Likes Good Arrays!: [Code](Parity/1777A.py) | [Note](notes/1777A.jpg)
  - `1814A` — Coins: [Code](Parity/1814A.py) | [Note](notes/1814A.jpg)
  - `1857A` — Array Coloring: [Code](Parity/1857A.py) | [Note](notes/1857A.jpg)

## 10. Permutation

- **What it means:** Problems specifically about permutations — arrays of length `n` that contain every integer from `1` to `n` exactly once (no duplicates, nothing missing).
- **How to spot it:** The problem defines the input as *"a permutation of length n"* and talks about swapping or fixing positions.
- **Key beginner trick:** Ask where `1` (the smallest) or `n` (the largest) can move; many swaps never affect the first or last position.
- **Problems in this repo:**
  - `1896A` — Jagged Swaps: [Code](Permutation/1896A.py) | [Note](notes/1896A.jpg)

## 11. Sorting

- **What it means:** Arranging elements in increasing/decreasing order, or checking whether allowed operations can sort an array.
- **How to spot it:** Keywords like *"non-decreasing"*, *"sorted"*, *"reverse subarray"*, or comparing elements against sorted order.
- **Key beginner trick:** Check if the allowed operation gives you full freedom to swap adjacent elements (like reversing length `>= 2` subarrays).
- **Problems in this repo:**
  - `1903A` — Halloumi Boxes: [Code](Sorting/1903A.py) | [Note](notes/1903A.jpg)

## 12. Two Pointers

- **What it means:** Using two positions (often the start and end of a string/array) and moving them inward or forward based on a condition.
- **How to spot it:** Operations that remove/compare opposite ends (prepend & append), find matching pairs, or scan a window.
- **Key beginner trick:** Stop as soon as the condition breaks or the two ends meet/cross — what remains in the middle is your answer.
- **Problems in this repo:**
  - `1791C` — Prepend and Append: [Code](Two_Pointers/1791C.py) | [Note](notes/1791C.jpg)
