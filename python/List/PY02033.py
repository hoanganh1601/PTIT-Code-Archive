if __name__ == '__main__':
    num = input()
    if len(num) % 2 == 1:
        num = num[0:len(num) - 1]
    seen = {}
    
    for i in range(0, len(num), 2):
        tmp = int(num[i:i+2])
        seen[tmp] = seen.get(tmp, 0) + 1
    
    for key, value in seen.items():
        print(key, end = " ") 