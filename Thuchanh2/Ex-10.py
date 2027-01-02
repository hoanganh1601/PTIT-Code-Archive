digits = ['2', '3', '5', '7']
res = []

def is_valid(s):
    if s[-1] == '2': 
        return False
    return all(d in s for d in digits)

def backtrack(target_length, cur_str):
    if len(cur_str) == target_length:
        if is_valid(cur_str):
            res.append(cur_str)
        return
        
    for d in digits:
        backtrack(target_length, cur_str + d)

if __name__ == '__main__':
    n = int(input())
    for length in range(4, n + 1):
        backtrack(length, "")
        
    for num in res:
        print(num)