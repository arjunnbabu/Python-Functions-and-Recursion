def fib(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fib(n-1) + fib(n-2)


numbers = []

for i in range(8):
    numbers.append(fib(i))

print(numbers)


count = 0

def fib_count(n):
    global count
    count += 1

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fib_count(n-1) + fib_count(n-2)


count = 0
result = fib_count(4)

print("fib(4) =", result, "using", count, "calls")