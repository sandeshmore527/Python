product = {"name": "Running Shoes", "price": 1999, "cost_price": 1500}
discount = 0

updated = {
    "name": product["name"],
    "price": product["price"],
    "cost_price": product["cost_price"],
}

public = {
    "name": product["name"],
    "price": product["price"],
}

recommended = ["P101", "P104", "P106", "P108", "P110"]
all_interests = ["P101", "P102", "P104", "P106", "P108", "P110", "P112", "P114"]

print(f"Product : {product['name']}")
print(f"Discount: {discount}")
print(f"Updated : {updated}")
print(f"Public  : {public}")
print(f"Recommend    : {recommended}")
print(f"All interests: {all_interests}")


