def prime(n):
    if n<=1:
        return "not a prime"
    for i in range(2,n):
        if n%i==0:
            return "notprime"
    return "prime"
n=int(input())
print(prime(n))