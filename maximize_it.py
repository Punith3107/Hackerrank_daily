# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import product

k,m=map(int,input().split())
lists=[]
for _ in range(k):
    a=list(map(int,input().split()))
    lists.append([x*x%m for x in a[1:]])

ans=0
for combination in product(*lists):
    ans=max(ans,sum(combination)%m)
print(ans)
