name = input("Enter your name: ")
email = input("Enter your email: ")
phone = input("Enter phone number: ")
city = input("Enter your city: ")

name = name.strip().title()
email = email.strip().lower()
phone = phone.replace(" ", "")
city = city.strip().title()

username = email.split("@")[0]

print("\nSignup Details")
print("Name:", name)
print("Email:", email)
print("Phone:", phone)
print("City:", city)
print("Username:", username)
print("Phone contains only digits:", phone.isdigit())
