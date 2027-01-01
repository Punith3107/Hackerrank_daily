import numpy

n=int(input())
a=numpy.array([input().split() for _ in range(n)],int)
b=numpy.array([input().split() for _ in range(n)],int)

print(numpy.matmul(a,b))
