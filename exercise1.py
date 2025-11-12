from math import isqrt

def fib(n):
    """Return the nth Fibonacci number (0-indexed): fib(0)=0, fib(1)=1."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def is_prime(n):
    """Return True if n is prime (n >= 2)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    limit = isqrt(n)
    i = 3
    while i <= limit:
        if n % i == 0:
            return False
        i += 2
    return True

def first_ten_primes():
    """Return a list of the first ten prime numbers."""
    primes = []
    candidate = 2
    while len(primes) < 10:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes

if __name__ == "__main__":
    # quick checks
    print("fib(0..10):", [fib(i) for i in range(11)])
    print("first ten primes:", first_ten_primes())
    