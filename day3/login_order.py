correct_email = "siddharthdasari334@gmail.com"
correct_password = "py123"
wallet = 1000
metro_cities = {"pune", "mumbai", "delhi", "bengaluru"}

email = input("Email: ").strip().lower()
password = input("Password: ")

if email == "" or password == "":
    print("Email and password cannot be empty.")
else:
    if email == correct_email and password == correct_password:
        print("Login successful!")

        amount = float(input("Order amount (Rs.): "))

        if amount > wallet:
            more = amount - wallet
            print("Insufficient balance. You need Rs.", more, "more.")
        else:
            city = input("Delivery city: ").strip().lower()

            if city in metro_cities:
                print("Delivery in 2 days")
            else:
                print("Delivery in 5 days")

            wallet = wallet - amount
            print("Wallet balance left: Rs.", wallet)
    else:
        print("Wrong email or password")
