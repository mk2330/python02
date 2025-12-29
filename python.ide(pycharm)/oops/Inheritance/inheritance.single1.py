class A:
    def __init__(self):
        print('\nDefault Constructor: class A')
        return
    def __init__(self):
        print('\nDestructor: class A')
class B(A):
    def __init__(self):
        print('\nDefault Constructor: class B')
        return
    def __del__(self):
        print('\nDestructor: class B')
        return
B()

'''
Default Constructor: class B

Destructor: class B
'''