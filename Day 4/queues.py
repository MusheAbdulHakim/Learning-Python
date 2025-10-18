from collections import deque


q = deque([1,2,4,5,5,4,76,878,31])

q.append(40)

print(q.popleft())

print(q)

