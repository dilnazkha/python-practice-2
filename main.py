name = input("Enter customer name: ")
k = 0
sub_total = 0
itemName = input("Enter item name (or 'done' to finish): ") 
while itemName != 'done':
    sub_total += float(input("Enter price: "))
    k += 1
    itemName = input("Enter item name (or 'done' to finish): ")
print("Customer :" , name , '\n' +  "Items :" , k , '\n' + "Subtotal :" , sub_total , "KZT")
hour = int(input("Enter current hour (0-23): "))
discount = 0
type = ''
if  6 <= hour < 12 :
    type = "Morning discount"
    discount = sub_total * 0.1
elif 12 <= hour < 17:
    type = "No discount"
elif 17 <= hour < 22:
    type = 'Evening discount'
    discount = sub_total * 0.05
else:
    print('Closed')
    exit()
discount1 = sub_total - discount
tip = discount1 * 0.10
total = discount1 + tip
print("-" * 30 + '\n'+ "Time period :", type, '\n' + "Discount :", discount, "KZT", '\n' + "Tip (10%) :", tip, "KZT", '\n'+  "Total :", total, "KZT", '\n' +'-' * 30)
print("Name uppercase :", name.upper(), '\n'+ "Name lowercase :", name.lower(), '\n' +  "Name length :", len(name))
if name[0].upper() == 'A' or name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")
