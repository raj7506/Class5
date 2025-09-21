actualcost = float(input("Please enter the actual product price:"))
saleamount = float(input("Please enter sale amount"))
if saleamount>actualcost:
    profit = saleamount-actualcost
    print("Total profit is={0}".format(profit))
else: 
    print("No profit")