count=0
def lenght(s):
    global count
    if s == "":
        return 0
    count+=1
    print(s)
    return lenght(s[1:])
lenght("Coding")
print(count)