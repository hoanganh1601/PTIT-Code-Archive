def get_rotation_sum(s):
    return sum(ord(c) - ord('A') for c in s) % 26

def rotate_string(s, k):
    return "".join(chr((ord(c) - ord('A') + k) % 26 + ord('A')) for c in s)

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        s = input()
        half_len = len(s) // 2
        s1, s2 = s[:half_len], s[half_len:]
        
        s1 = rotate_string(s1, get_rotation_sum(s1))
        s2 = rotate_string(s2, get_rotation_sum(s2))
        
        res = "".join(
            chr((ord(s1[i]) - ord('A') + ord(s2[i]) - ord('A')) % 26 + ord('A')) 
            for i in range(half_len)
        )
        print(res)