class polymorphism:
    def task(self, x=0, y=0):
        try:
            return x + y
        except:
            return 0
obj = polymorphism()
print(obj.task())
print(obj.task(3))
print(obj.task(y=7))
print(obj.task(2, 16))
print(obj.task('2', '5'))
print(obj.task('2', 5))


'''
0
3
7
18
25
0
'''