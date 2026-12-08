import re
import sys

t=int(sys.stdin.readline())
for _ in range(t):
    s=sys.stdin.readline().rstrip('\n')
    try:
        re.compile(s)
        print(True)
    except re.error:
        print(False)
