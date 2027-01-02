import sys
    
    
if __name__ == '__main__':
    # data = list(map(int, sys.stdin.read().split()))
    line = sys.stdin.readline()
    while line and not line.strip():
        line = sys.stdin.readline()
    
    parts = line.split()
    n = int(parts[0])
       
    max1 = -1
    max2 = -1
        
    def update(val):
        global max1, max2 
        if max1 < val:
            max2 = max1
            max1 = val
        elif max2 < val:
            max2 = val
    
    for token in parts[1:]:
        update(int(token))
    
    for line in sys.stdin:
        for token in line.split():
            update(int(token))

    
    print(f"Silver = {max2}")