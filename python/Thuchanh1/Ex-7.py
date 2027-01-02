# import sys
import re
from collections import Counter

if __name__ == '__main__':
    # data = sys.stdin.read()
    
    # lines = data.strip().split('\n')
    
    # firstLine = list(map(int, lines[0].split()))
    # k = firstLine[1]
    
    n, k = map(int, input().split())
    lines = []
    for _ in range(n):
        lines.append(input())
    body = " ".join(lines).lower()
    
    body = re.sub(r'[.,?!:;()\-/\\]', " ", body)
    # body = re.sub(r'\d+', '', body)
    
    words = body.split()
    wordCount = Counter(words)
    
    validWords = [(word, cnt) for word, cnt in wordCount.items() if cnt >= k]
    validWords.sort(key = lambda x : (-x[1], x[0]))
    
    for word, cnt in validWords:
        print(word, cnt, sep = " ")