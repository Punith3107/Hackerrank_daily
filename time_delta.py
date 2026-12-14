from datetime import datetime

def time_delta(t1,t2):
    f='%a %d %b %Y %H:%M:%S %z'
    a=datetime.strptime(t1,f)
    b=datetime.strptime(t2,f)
    return str(int(abs((a-b).total_seconds())))

t=int(input())
for _ in range(t):
    t1=input().strip()
    t2=input().strip()
    print(time_delta(t1,t2))
