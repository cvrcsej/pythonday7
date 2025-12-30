def fibo(n):
    a, b = 0, 1
    print(a)
    while(b <= n):
        print(b)
        a, b = b, a+b
limit= int(input('Enter limit'))
fibo(limit)