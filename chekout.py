print("="*40)
print("        Order Details       ")
print("="*40)

product_price = float(input("Enetr the price of the product: "))

quantity = int(input("Enter the total number of product: "))

coupon_code = input("Enter coupon code: ").strip().upper()

discount = 0

subtotal = float(product_price*quantity)
print(subtotal)

if coupon_code == "NEW10" and subtotal >= 500:
    discount = subtotal * 0.10
    final_amount =subtotal - discount
    print("Coupon appiled 10% off discount on this purchase !")
elif coupon_code == "NEW10" and coupon_code < 500:
    print("Coupon only applied for purchase more than 500 !")
else:
    discount = 0
print(")Subtotal for this purchase: ", final_amount)

print("Delivery details")

delivery = float(0)
if subtotal >= 500:
    delivery = 0
    print("No delivery charges for purcahse above 500 ")
else:
    delivery = 40
    print("Delivery charges Rs.40 as applicable ")

print(final_amount)

print(delivery)
if quantity >= 3:
    print("Congratulations you got a free gift as you have purchased 3 products !")
else:
    print("free gift = 0")

print("Amount to pay : " , final_amount)






