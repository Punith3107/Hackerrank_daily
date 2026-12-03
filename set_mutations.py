# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
s=set(map(int,input().split()))
for _ in range(int(input())):
    op,k=input().split()
    other=set(map(int,input().split()))
    if op=="update":
        s.update(other)
    elif op=="intersection_update":
        s.intersection_update(other)
    elif op=="difference_update":
        s.difference_update(other)
    else:
        s.symmetric_difference_update(other)
print(sum(s))
