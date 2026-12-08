def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def primes_in_range(a, b):
    result = []

    for i in range(a, b + 1):
        if is_prime(i):
            result.append(i)

    return result


print(primes_in_range(10, 30))
print(primes_in_range(24, 28))
