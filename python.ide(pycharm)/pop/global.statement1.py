x=10
def show():
    global x
    print('before change: ',x)
    x=20
    print('after change: ',x)
    x=30
    return
print(x)
show()
print(x)

'''
10
before change: 0
after change: 20
10
'''