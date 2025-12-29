x=10
def show():
    x=20
    print(x)
    def display():
        x=30
        print(x)
        def exhibit():
            x=40
            print(x)
            return
        exhibit()
        return
    display()
    return
print(x)
show()
print(x)


'''
10
20
30
40
10
'''