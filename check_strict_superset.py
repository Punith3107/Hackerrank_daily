# Enter your code here. Read input from STDIN. Print output to STDOUT
a=set(input().split())
n=int(input())
ans=True

for _ in range(n):
    b=set(input().split())
    if not a>b:
        ans=False
        break

print(ans)
