def sum_to(n):
    if n==0:
        return
    return n+sum_to(n-1)       
print(sum_to(5))  # 15