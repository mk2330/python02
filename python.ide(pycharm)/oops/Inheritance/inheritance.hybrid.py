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
class C(A):
    def __init__(self):
        self.objA=A()
        print('\nDefault Constructor: class C')
        return
    def __del__(self):
        print('\nDestructor: class C')
        del self.objA
        return
class D(B, C):
    def __init__(self):
        self.objB=B()
        self.objC=C()
        print('\nDefault Constructor: class D')
        return
    def __del__(self):
        print('\nDestructor: class D')
        del self.objC
        del self.objB
        return
D()

'''
Default Constructor: class A

Default Constructor: class B

Default Constructor: class A

Default Constructor: class C

Default Constructor: class D

Destructor: class D

Destructor: class C

Destructor: class A

Destructor: class B

Destructor: class A

'''
