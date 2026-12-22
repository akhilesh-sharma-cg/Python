fruit = {"Apple": 120, "Banana": 50, "Mango": 90}
fruits=input("enter a fruit name:")

for key,value in fruit.items():

   if  key==fruits:
    print("your fruits is available in our stock")
    print("how much quantity you want")
    quantity=int(input("HOW MUCH QUANTITY YOU WANT:"))    
    print(value*quantity)
