# Enter your code here. Read input from STDIN. Print output to STDOUT
k=int(input())
rooms=list(map(int,input().split()))

unique=set(rooms)
print((sum(unique)*k-sum(rooms))//(k-1))
