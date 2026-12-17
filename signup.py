print("="*40)
print("      Welcome to the signup page!     ")
print("="*40)
name = input("Enter your name: ").strip().title()
city = input("Enter your city: ").strip().title()
email = input("Enter your email: ").strip().lower()
phone = input("Enter your phone number: ").strip().replace(" ", "")
username = input("Choose a username: ").strip()

print("="*40)


print("name:", name)
print("city:", city)
print("email:", email)
print("phone:", phone)
print("username:", username)

print("\nThank you for signing up!", username)
print("="*40)

isdigit = phone.isdigit()
print("The phone has only digits:", isdigit)

