# import sys
import re
from collections import Counter

if __name__ == '__main__':
    # data = sys.stdin.read()
    
    # lines = data.strip().split('\n')
    
    # firstLine = list(map(int, lines[0].split()))
    # k = firstLine[1]
    
    n = int(input())
    lines = []
    for _ in range(n):
        lines.append(input())
    
    text = " ".join(lines[0:]).lower()
    
    words = re.findall(r'[a-z]+', text)
    wordCount = Counter(words)
    
    validWords = [(word, cnt) for word, cnt in wordCount.items()]
    validWords.sort(key = lambda x : (-x[1], x[0]))
    
    for word, cnt in validWords:
        if word.isdigit(): 
            continue
        print(word, cnt, sep = " ")