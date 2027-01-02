import sys
from itertools import combinations, permutations


def canonical(p):
    rev = p[:1] + p[:0:-1]

    return min(
        t[i:] + t[:i]
        for t in (p, rev)
        for i in range(0, 12, 2)
    )


def remove_group(nums, group):
    rest = list(nums)

    for x in group:
        rest.remove(x)

    return rest


def solve(nums):
    total = sum(nums)

    if total % 3 != 0:
        return 0

    s = total // 3
    nums.sort()

    smallest = nums[0]
    ans = set()

    for triple in set(combinations(nums[1:], 3)):
        if smallest + sum(triple) != s:
            continue

        rest = remove_group(nums[1:], triple)

        frames = set()

        for x, y, z in permutations(triple):
            frames.add((smallest, x, y, z))
            frames.add((x, smallest, y, z))

        for row in set(combinations(rest, 4)):
            if sum(row) != s:
                continue

            top = set(permutations(row))
            bottom = set(permutations(remove_group(rest, row)))

            for a, f, g, l in frames:
                for b, c, d, e in top:
                    h = g + l - c
                    i = a + g - b
                    j = a + f - e
                    k = f + l - d

                    if (h, i, j, k) in bottom:
                        p = (a, d, e, g, k, j,
                             l, i, h, f, b, c)

                        ans.add(canonical(p))

    return len(ans)


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    for _ in range(test):
        nums = [next(data) for _ in range(12)]
        print(solve(nums))