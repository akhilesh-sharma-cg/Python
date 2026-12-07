n=input("ENTER A INTEGER:")
target="420"
found=False
for i in range(len(n)-len(target) +1):
       if n[i:i+len(target)]==target:
            found=True
            break

if found:
    print("Caught")
else:
    print("Escape")    