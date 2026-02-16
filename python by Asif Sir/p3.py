#   *args variable (VAriable length arguments)

def sum(*args):
    sum=0
    print(args)
    for i in args:
        sum=sum+i
    return sum    
print("Sum:", sum(1,4,6,9))



def result(**kwargs):
    for s in kwargs.items():
        print(s)
result(maths=22, dbms=44, java=988, python=92)        