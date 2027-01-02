import sys

MOD = 10**9 + 7
MAX = 1001

fact = 1

for i in range(1, MAX + 1):
    fact = fact * i % MOD

inv_fact = [1] * (MAX + 1)
inv_fact[MAX] = pow(fact, MOD - 2, MOD)

for i in range(MAX, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD


def solve(n, k):
    if k == 0:
        return n % MOD

    d = k + 1
    x = n % MOD

    y = [0] * (d + 1)

    for i in range(1, d + 1):
        y[i] = (y[i - 1] + pow(i, k, MOD)) % MOD

    if x <= d:
        return y[x]

    pref = [1] * (d + 1)

    for i in range(d):
        pref[i + 1] = pref[i] * (x - i) % MOD

    ans = 0
    suffix = 1

    for i in range(d, -1, -1):
        term = y[i] * pref[i] * suffix % MOD
        term = term * inv_fact[i] * inv_fact[d - i] % MOD

        if (d - i) % 2 == 1:
            ans -= term
        else:
            ans += term

        suffix = suffix * (x - i) % MOD

    return ans % MOD


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    for _ in range(test):
        n, k = next(data), next(data)
        print(solve(n, k))