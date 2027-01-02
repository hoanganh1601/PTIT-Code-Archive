import sys

if __name__ == "__main__":
    data = sys.stdin.read().split()
    longest_word = max(data, key = len)
    
    print(f"{longest_word} {len(longest_word)}")