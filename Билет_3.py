a = list(map(int, input().split()))
b = list(map(int, input().split()))
f = a + b
print(max(f))
print(sorted(x for x in f if x < 0))
print(sum(b) - sum(a))
