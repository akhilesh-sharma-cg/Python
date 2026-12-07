def positive(n):
    if n%2==1:
        n=n-1
        
    if n < 2:
        return

    positive(n - 2)
    print(n, end=" ")

positive(11)