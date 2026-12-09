products = {'teaa': 40, 'coffee': 80, 'juice': 60, 'water': 20}
minimum = 60
for name, price in sorted(products.items()):
    if price >= minimum:
        print(name)
