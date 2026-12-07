n=input("ENTER A NUMBER:")
result=""
for i in range(0,len(n),2):
    string=n[i]
    count=n[i+1]
    result+=string*int(count)
print(result)
