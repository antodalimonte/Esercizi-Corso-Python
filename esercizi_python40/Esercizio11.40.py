n=5

if n <= 0:
    print(n)
elif n == 1:
    print(n)

fib_num = 1
b = 0

print("0", end=", ")
print("1", end=", ")

for _ in range(n, n+1):
    temp = fib_num + b
    b = fib_num
    fib_num = temp

print(fib_num, end=", ")