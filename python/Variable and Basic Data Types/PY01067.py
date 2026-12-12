from collections import deque

res = []

def init():
    q = deque(['1', '2'])
    while len(res) < 1000:
        s = q.popleft()
        if s.count('2') * 2 > len(s):
            res.append(s)
        
        q.append(s + '0')
        q.append(s + '1')
        q.append(s + '2')

if __name__ == "__main__":
    
    init()
    test = int(input())
    for _ in range(test):
        n = int(input())
        print(" ".join(res[:n]))    