import sys
from heapq import heappush, heapreplace


def solve(a):
    heap = []
    ans = 0

    for i, value in enumerate(a):
        x = value - i

        heappush(heap, -x)

        if -heap[0] > x:
            ans += -heap[0] - x
            heapreplace(heap, -x)

    return ans


if __name__ == '__main__':
    data = map(int, sys.stdin.buffer.read().split())
    n = next(data)

    print(solve(data))