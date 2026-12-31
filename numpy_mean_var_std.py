import numpy

n, m = map(int, input().split())
a = numpy.array([input().split() for _ in range(n)], dtype=float)

print(numpy.mean(a, axis=1))
print(numpy.var(a, axis=0))
print(round(float(numpy.std(a)), 11))
