# Fibonacci series-
def fibo(n):
    if n <= 1:
        return n
    else:
        return fibo(n-1) + fibo(n-2)

print(fibo(3))
n=11
for i in range(n):
    print(f"{i}={fibo(i)}",end=' ')