class A:
    def __init__(self):
        print('\nDefault Constructor: class A')
        return
    def __del__(self):
        print('\nDestructor: class A')
        return
class B:
    def __init__(self):
        print('\nDefault Constructor: class B')
        return
    def __del__(self):
        print('\nDestructor: class B')
        return
class C(A, B):
    def __init__(self):
        self.objA=A()
        self.objB=B()
        print('\nDefault constructor: class C')
        return
    def __del__(self):
        print('\nDestructor: class C')
        del self.objB
        del self.objA
        return
C()

'''
Default Constructor: class A

Default Constructor: class B

Default constructor: class C

Destructor: class C

Destructor: class B

Destructor: class A
'''


