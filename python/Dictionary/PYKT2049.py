import sys
input = sys.stdin.buffer.readline

parent = list(range(100001))
size = [1] * 100001


def find(x):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]

    return x


def union(x, y):
    a = find(x)
    b = find(y)

    if a == b:
        return

    if size[a] < size[b]:
        a, b = b, a

    parent[b] = a
    size[a] += size[b]


if __name__ == '__main__':
    q = int(input())
    ans = []

    for _ in range(q):
        x, y, z = map(int, input().split())

        if z == 1:
            union(x, y)
        else:
            ans.append('1' if find(x) == find(y) else '0')

    sys.stdout.write('\n'.join(ans))