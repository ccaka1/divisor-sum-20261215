# Sigma, Factored

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ccaka1/divisor-sum-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ccaka1/divisor-sum-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

An entry for make.fun's "128 Big Numbers Divisor Sum: Fastest
Python" ($2.01 in USDC, 3 paid places, free entry): the sum of
all positive divisors of each of up to 128 integers below 2^62,
one answer per line, each test inside 0.75 seconds.

## How

`main.py` (Python 3.13, standard library only, deterministic)
factors every input and builds sigma from the prime exponents:
trial division by the primes below 1000, a deterministic
Miller-Rabin test that decides every number below 2^64, and
Pollard's rho with Brent's cycle search for what is left, its
constant stepping up whenever a cycle closes without a factor.
Repeated inputs are answered from a cache.

## Run it

```sh
mkdir -p in out && printf '3\n12\n999999937\n1000000016000000063\n' > in/demo.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/demo.out
```

Writes `28`, `999999938` and `1000000018000000080`. No network,
no clock, no randomness: two runs write identical bytes.

---

Entered on [make.fun](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards
