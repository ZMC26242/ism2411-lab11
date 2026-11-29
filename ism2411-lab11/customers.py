# Exercise 1 - One customer
# Reflection Questions
#
# 1. I would use .get() when working with data that may have missing
# information, such as incomplete customer records. I would use bracket
# notation when a key is required and its absence indicates a problem.
# My rule of thumb is to use .get() for optional information and bracket
# notation for required information.
#
# 2. Building a summary dictionary reminds me of using a PivotTable or
# the SUMIF function in Excel to group and summarize data. Python can
# be more useful for large datasets because it allows me to automate
# calculations and process data without manually updating spreadsheets.

customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00
}

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])

print(customer)
# Exercise 2 - Update and add

customer["phone"] = "555-0100"
print(customer)

customer["tier"] = "platinum"
print(customer)

del customer["email"]
print(customer)
# Exercise 3 - Safe lookup

print(customer.get("email", "no email on file"))

try:
    print(customer["email"])
except KeyError:
    print("KeyError: The email field does not exist.")
    # Exercise 4 - Iterate

for key, value in customer.items():
    print(f"{key}: {value}")

for key in customer:
    print(key)

# Using .items() allows us to access both the key and its value.
# Iterating without .items() only gives us the keys.
# Exercise 5 - Lookup table

tier_discounts = {
    "bronze": 0,
    "silver": .05,
    "gold": .10,
    "platinum": .15
}

tier = customer["tier"]
discount = tier_discounts.get(tier, 0)

purchase = 200
final_price = purchase * (1 - discount)

print("Tier:", tier)
print(f"Discount: {discount:.0%}")
print(f"Final price: ${final_price:.2f}")
# Exercise 6 - List of dictionaries

customers = [
    {"name": "Alice", "tier": "platinum"},
    {"name": "Bob", "tier": "gold"},
    {"name": "Charlie", "tier": "silver"}
]

for person in customers:
    tier = person["tier"]
    discount = tier_discounts.get(tier, 0)
    discount_amount = 300 * discount

    print(f"{person['name']}: {tier}, Discount: ${discount_amount:.2f}")
    # Exercise 7 - Nested catalog
    
    catalog = {
        "Widget A": {"price": 9.99, "stock": 150},
        "Gadget C": {"price": 49.99, "stock": 8}
    }
    
    for product, details in catalog.items():
        if details["stock"] < 20:
            print(f"Low stock alert: {product} - {details['stock']} remaining")
            # Exercise 8 - Sales by region

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200}
]

summary = {}

for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]

    summary[region] = summary.get(region, 0) + amount

for region in sorted(summary):
    print(f"{region}: ${summary[region]:.2f}")
