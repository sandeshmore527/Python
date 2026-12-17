correct_email = "sandesh@pykart.com"
correct_password = "py123"
wallet = 1000
metro_cities = {"pune", "mumbai", "delhi", "bengaluru"}

email = input("Enter email: ").strip().lower()
password = input("Enter password: ")

if email == "" or password == "":
    print("Email and password cannot be empty")
else:
    if email == correct_email and password == correct_password:
        print("Login successful!")

        order_amount = float(input("Enter order amount: "))

        if order_amount > wallet:
            more_needed = order_amount - wallet
            print(f"Insufficient balance. You need Rs. {more_needed} more")
        else:
            city = input("Enter delivery city: ").strip().lower()

            if city in metro_cities:
                print("Delivery in 2 days")
            else:
                print("Delivery in 5 days")

            wallet_left = wallet - order_amount
            print(f"Wallet balance left: Rs. {wallet_left}")
    else:
        print("Wrong email or password")
