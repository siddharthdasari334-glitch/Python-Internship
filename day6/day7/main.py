
def login():
    print("WELCOME TO PYKART")

    email = input("Enter Gmail: ")
    password = input("Enter Password: ")

    if email == "siddharth@gmail.com" and password == "1011":
        print("Login Successful!")
        return True
    else:
        print("Invalid Login!")
        return False


def show_products(cart):
    print("\nAVAILABLE PRODUCTS")
    print("1. Mobile - Rs. 12000")
    print("2. Laptop - Rs. 35000")
    print("3. Headphones - Rs. 1500")
    print("4. Keyboard - Rs. 800")
    print("5. Mouse - Rs. 500")

    choice = input("Select product: ")

    if choice == "1":
        cart.append(["Mobile", 12000])
    elif choice == "2":
        cart.append(["Laptop", 35000])
    elif choice == "3":
        cart.append(["Headphones", 1500])
    elif choice == "4":
        cart.append(["Keyboard", 800])
    elif choice == "5":
        cart.append(["Mouse", 500])
    else:
        print("Invalid choice!")
        return

    print("Product added to cart!")


def show_cart(cart):
    print("\nYOUR SHOPPING CART")

    if len(cart) == 0:
        print("Cart is empty!")
    else:
        total = 0

        for item in cart:
            print(item[0], "- Rs.", item[1])
            total = total + item[1]

        print("Total Amount: Rs.", total)


def checkout(cart):
    if len(cart) == 0:
        print("Cart is empty!")
    else:
        total = 0

        for item in cart:
            total = total + item[1]

        discount = total * 5 / 100
        final_amount = total - discount

        print("\nCHECKOUT")
        print("Total Amount: Rs.", total)
        print("Discount: Rs.", discount)
        print("Final Amount: Rs.", final_amount)

        choice = input("Confirm order? (yes/no): ")

        if choice == "yes":
            print("Order placed successfully!")
            cart.clear()
        else:
            print("Order cancelled!")


def main():
    if login():
        cart = []

        while True:
            print("\nPYKART MAIN MENU")
            print("1. View Products")
            print("2. View Cart")
            print("3. Checkout")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                show_products(cart)
            elif choice == "2":
                show_cart(cart)
            elif choice == "3":
                checkout(cart)
            elif choice == "4":
                print("Thank you for using PyKart!")
                break
            else:
                print("Invalid choice!")


main()
