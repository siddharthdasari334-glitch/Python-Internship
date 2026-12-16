name = input("Enter your name: ")
city = input("Enter your city: ")
pincode = input("Enter pincode: ")

product = "Laptop"
price = 45000
quantity = 2
is_express = True

total = price * quantity

print("\nOrder Details")
print("Name:", name)
print("City:", city)
print("Pincode:", pincode)
print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Express Delivery:", is_express)
print("Total Amount:", total)

print("Pincode type:", type(pincode))
print("Total type:", type(total))

# Pincode is stored as a string because it is not used for calculations.
# It also helps to keep zeros at the beginning.
