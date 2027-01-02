s = input()
pos = s.find('.')
if s[pos + 1:].lower() == 'py':
    print("yes")
else:
    print("no")