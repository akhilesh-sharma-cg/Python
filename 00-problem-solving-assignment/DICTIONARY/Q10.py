price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
total=0
for key,value in price.items():
    for ke,valu in quantity_sold.items():
        
        if key==ke:
            revenue=value*valu
            print(revenue)
            total+=revenue
print(total)            
