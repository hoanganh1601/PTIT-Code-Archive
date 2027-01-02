import sys

if __name__ == '__main__':
    def get_numbers():
        for line in sys.stdin:
            for word in line.split():
                yield int(word)
    
    numbers = get_numbers()
    
    while True:
        try:
            n = next(numbers)
        except StopIteration:
            break
        res = n * (n + 1) // 2
        total = 0
        
        for _ in range(n - 1):
            total += next(numbers)
        
        print(res - total)
                
    
# import sys

# if __name__ == "__main__":
#     data = sys.stdin.read().split()
#     if not data:
#         raise
    
#     n = int(data[0])
#     res = n * (n + 1) // 2
#     total = sum(map(int, data[1:]))
#     print(res - total)
    