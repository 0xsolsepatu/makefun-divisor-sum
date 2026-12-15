# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/0xsolsepatu/makefun-divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/0xsolsepatu/makefun-divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the [make.fun bounty](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063):
`main.py` reads up to 128 integers `X` (2 ≤ X ≤ 2^62 − 1) from
`/input/<id>.in` and writes sigma(X), the sum of all positive divisors
of each X, one per line to `/output/<id>.out`.

Method: trial division by the primes below 1000, deterministic
Miller–Rabin for numbers below 2^64, Pollard rho with Brent cycle
search and batched gcd (restart constants when a cycle closes without
a factor), then sigma from the prime factorization multiplicatively.
