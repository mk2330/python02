class UMath:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        return
    def __del__(self, x=0, y=0):
        del self.x ,self.y
        return
    def setX(self, i):
        self.x = i
        return
    def setY(self, a):
        self.y = a
        return
    def setXY(self, x, y):
        self.x = x
        self.y = y
    def usum(self):
        print(self.x + self.y)
        return
    def umul(self):
        return self.x * self.y
obj1=UMath()
obj2=UMath(2, 5)
obj1.usum()
print(obj1.umul())
obj2.usum()
print(obj2.umul())
del obj1,obj2
obj1.usum()


'''
0
0
7
10
'''
