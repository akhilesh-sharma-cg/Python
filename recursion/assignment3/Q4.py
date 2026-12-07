count=0
def num(n):
    global count
    if n==0:
        return 
    n=n%10
    if n%5==0 and n !=0:
        count+=1
    num(n//10)
num(525254568545)
print(count)