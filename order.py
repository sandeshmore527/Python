name = input("Enter your name :-")
city = input("Enter your city :-")
pincode = input("Enter your pincode :-")

print("-"*40)
print(f"WELCOME TO PYKART ORDER SUMMARY, {name}!")
print("-"*40)

customer_details = {
    "Name": name,
    "City": city,
    "Pincode": pincode
}

product_name = input("Enter product name :-")
product_price = float(input("Enter product price :-"))
product_quantity = int(input("Enter product quantity :-"))
total_price = product_price * product_quantity
print(total_price)


product_details = {
    "Product Name": product_name,
    "Product Price": product_price,
    "Product Quantity": product_quantity
}


print("-"*40)
print("type of pincode is :-",type(pincode))
print("type of total_price is :-",type(total_price))