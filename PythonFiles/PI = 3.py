item_name = input('Enter food item name:\n')
item_price = float(input("Enter item price:\n"))
item_quanity = float(input("Enter item quantity:\n"))

print()



# FIXME (1): Finish reading item price and quantity, then output a receipt
item_total1 = item_quanity*item_price
item_quanity = int(item_quanity)

print("RECEIPT")
print(item_quanity, item_name, "@", "$", end="") 
print(f'{item_price:.2f}', "=","$", end="" )
print(f'{item_total1:.2f}')
print("Total cost: $", f'{item_total1:.2f}', sep="")

print("\n")

# FIXME (2): Read in a second food item name, price, and quantity, then output a second receipt
item_name2 = input('Enter second food item name:\n')
item_price2 = float(input("Enter item price:\n"))
item_quanity2 = float(input("Enter item quantity:\n"))

print()

# FIXME (3): Add a gratuity and total with tip to the second receipt
item_total2 = item_quanity2*item_price2
item_quanity2 = int(item_quanity2)
Total_Cost = item_total1 + item_total2


#receipt 2
print("RECEIPT")
print(item_quanity, item_name, "@", "$", end="") 
print(f'{item_price:.2f}', "=","$", end="" )
print(f'{item_total1:.2f}')
print(item_quanity2, item_name2, "@", "$", end="") 
print(f'{item_price2:.2f}', "=","$", end="" )
print(f'{item_total2:.2f}')
print("Total cost: $", f'{Total_Cost:.2f}', sep="")

print()

tip_number = (Total_Cost*0.15)
Total_with_tip = Total_Cost + tip_number
print("15% gratuity: $",f'{tip_number:.2f}', sep="" )
print("Total with tip: $", f'{Total_with_tip:.2f}', sep="")


