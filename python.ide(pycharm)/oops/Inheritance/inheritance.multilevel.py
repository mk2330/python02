class A:
    def __init__(self):
        print('\nDefault Constructor: class A')
        return
    def __del__(self):
        print('\nDestructor: class A')
        return
class B(A):
    def __init__(self):
        self.objA=A()
        print('\nDefault Constructor: class B')
        return
    def __del__(self):
        print('\nDestructor: class B')
        del self.objA
        return
class C(B):
    def __init__(self):
        self.objB=B()
        print('\nDefault Constructor: class C')
        return
    def __del__(self):
        print('\nDestructor: class C')
        del self.objB
        return
C()

'''
Default Constructor: class A

Default Constructor: class B

Default Constructor: class C

Destructor: class C

Destructor: class B

Destructor: class A
'''