def all_even(num):
    while num > 0:
        if num % 2 == 1:
            return False
        num //= 10
    return True

def create_palindrome(half):
    res = half
    tmp = half
    
    while tmp > 0:
        digit = tmp % 10
        res = res * 10 + digit
        tmp //= 10
    
    return res

if __name__ == '__main__':

    valid_numbers = []

    for half in range(2, 1000):
        if all_even(half):
            number = create_palindrome(half)
            valid_numbers.append(number)
    
    test = int(input())
    for _ in range(test):
        n = int(input())
        
        for number in valid_numbers:
            if number >= n:
                break
            print(number, end = " ")
        
        print()