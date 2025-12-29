from array import *
try:
    L=['fox', 'box']
    a=array('u', L)
    print(a)
except Exception as e:
    print("Err.:", e)
try:
    L=['fox', 'box']
    a=array('u', 'fox', 'box')
    print(a)
except Exception as e:
    print("Err.:", e)

a=array('u', 'fox')
print(a)
for c in a:
    print(c)

'''
Err.: array item must be unicode character
Err.: array() takes at most 2 arguments (3 given)
array('u', 'fox')
f
o
x
'''