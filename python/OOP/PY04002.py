import sys

class Rectangle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self._color = color.title()
    
    def perimeter(self):
        return 2 * (self.x + self.y)

    def area(self):
        return self.x * self.y
    
    def color(self):
        return self._color

arr = input().split()
if int(arr[0]) > 0 and int(arr[1]) > 0:
    r = Rectangle(int(arr[0]), int(arr[1]), arr[2])
    print('{} {} {}'.format(r.perimeter(), r.area(), r.color()))
else:
    print("INVALID")
sys.exit()

if __name__ == '__main__':
    arr = input().split()
    r = Rectangle(int(arr[0]), int(arr[1]), int(arr[2]))
    print('{} {} {}'.format(r.perimeter(), r.area(), r.color()))