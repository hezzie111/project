import json
med_inventory = {
    "Biogesic": {"price": 47, "stock": 30},
    "Bioflu": {"price": 45, "stock": 20},
    "Loperamide": {"price": 134, "stock": 30 },
    "Carbocisteine": {"price": 59, "stock": 20}
}

snack_inventory = {
    "Piattos": {"price": 35, "stock": 20},
    "Vitamilk Soymilk": {"price": 30, "stock": 15},
    "Kitkat": {"price": 35, "stock": 30}
}

hygiene_inventory = {
    "Colgate Toothpaste": {"price": 82, "stock": 10},
    "Cotton Buds": {"price": 69, "stock": 15},
    "Whisper Sanitary Napkin": {"price": 67, "stock": 10}
}

def display_med_inventory():
    print("\nAvailable Drug/Medicinal Products") 
    print("{:<5} {:<40} {:<10} {:<10}".format("No", "Product", "Price", "Stock"))
    print("-" * 70)
    for idx, (product, details) in enumerate(med_inventory.items(), start=1):
        print(f"{idx:<5} {product:<40} {details['price']:<10} {details['stock']:<10}")
    print("-" * 70)

def display_snack_inventory():
    print("\nAvailable Food and Snacks") 
    print("{:<5} {:<40} {:<10} {:<10}".format("No", "Product", "Price", "Stock"))
    print("-" * 70)
    for idy, (product, details) in enumerate(snack_inventory.items(), start=1):
        print(f"{idy:<5} {product:<40} {details['price']:<10} {details['stock']:<10}")
    print("-" * 70)

def display_hygiene_inventory():
    print("\nAvailable Hygiene Products") 
    print("{:<5} {:<40} {:<10} {:<10}".format("No", "Product", "Price", "Stock"))
    print("-" * 70)
    for idz, (product, details) in enumerate(hygiene_inventory.items(), start=1):
        print(f"{idz:<5} {product:<40} {details['price']:<10} {details['stock']:<10}")
    print("-" * 70)

TRANSACTION_FILE = r"C:\Users\USER\OneDrive\Desktop\CPE Final Project\transactions.txt"

def save_transaction(customer_info, purchased_items, total_cost):
    try:
        with open(TRANSACTION_FILE, "a") as file:
            file.write(f"Customer: {customer_info['name']}, Age: {customer_info['age']}, Phone: {customer_info['phone']}, Address: {customer_info['address']}\n")
            for item in purchased_items:
                file.write(f"Products: {item[0]}, Quantity: {item[1]}, Price per Item: PHP {item[2]}, Total: PHP {item[3]}\n")
            file.write(f"Total Transaction Cost: PHP {total_cost}\n")
            file.write("-" * 70 + "\n")
    except OSError:
        print("Error saving transaction.")

def get_user_input(prompt):
    try:
        return input(prompt)
    except OSError:
        print("Input is not supported in this environment.")
        return "no"  
    
def get_valid_confirmation(prompt):
    while True:
        response = get_user_input(prompt).strip().lower()
        if response in ['yes', 'no']:
            return response
        else:
            print("❌ Invalid input. Please enter 'yes' or 'no' only.")

def get_valid_name():
    while True:
        name = get_user_input("Enter your name: ").strip().title()
        if name.replace(" ", "").isalpha():
            return name
        else:
            print("Invalid name. Please enter letters only.")

def get_valid_age():
    while True:
        age = get_user_input("Enter your age: ").strip()
        if age.isdigit() and int(age) > 0:
            return int(age)
        else:
            print("Invalid age. Please enter a valid number.")


def get_valid_phone_number():
    while True:
        phone = get_user_input("Enter your phone number: ").strip()
        if phone.isdigit() and len(phone) == 11 and phone.startswith("09"):
            return phone
        else:
            print("Invalid phone number. Please enter a valid 11-digit number starting with 09.")


def get_customer_info():
    name = get_valid_name()
    age = get_valid_age()
    phone = get_valid_phone_number()
    address = get_user_input("Enter your address: ").strip()
    return {"name": name, "age": age, "phone": phone, "address": address}


def print_receipt(customer_info, purchased_items, total_cost):
    print("\nReceipt")
    print("=-" * 26)
    print(f"Name: {customer_info['name']}")
    print(f"Age: {customer_info['age']}")
    print(f"Phone: {customer_info['phone']}")
    print(f"Address: {customer_info['address']}")
    print("\nItems Purchased:")
    for item in purchased_items:
        print(f"{item[0]} - {item[1]} pcs - PHP {item[2]}₱ each - Total: PHP {item[3]}₱")
    print(f"\nTotal Cost: ₱{total_cost}")
    print("Thank you for your purchase!")
    print("=-" * 26)

def purchase_product():
    customer_info = get_customer_info()
    total_cost = 0
    purchased_items = []

    while True:
        print("\nKio-Vend Machine")
        print("1. Medicinal Drugs")
        print("2. Foods and Snacks")
        print("3. Hygiene Kits")
        print("4. Proceed Checkout")
        print("5. Exit")
        choice3 = get_user_input("Enter choice: ")

        if choice3 == "1":
            while True:
                display_med_inventory()
                med_list = list(med_inventory.keys())
                choice4 = get_user_input("\nEnter the number or name of the medicine/drug you want to buy (or type 'exit' to cancel): ").strip()

                if choice4.lower() == 'exit':
                    break

                if choice4.isdigit():
                    choice_index = int(choice4) - 1
                    if 0 <= choice_index < len(med_list):
                        med_name = med_list[choice_index]
                    else:
                        print("Invalid Choice.")
                        continue
            
                else:
                    med_name = choice4.title()
            
                if med_name in med_inventory:
                    try:
                        while True:
                            quantity = int(get_user_input("Enter quantity: "))
                            if 0 < quantity <= med_inventory[med_name]["stock"]:
                                item_cost = quantity * med_inventory[med_name]["price"]
                                total_cost += item_cost
                                med_inventory[med_name]["stock"] -= quantity
                                purchased_items.append((med_name, quantity, med_inventory[med_name]["price"], item_cost))
                                print(f"Added {quantity} x {med_name} to cart. Subtotal: PHP {total_cost}")
                                break
                            else:
                                print("Invalid quantity or insufficient stock.")
                    except ValueError:
                            print("Please enter a valid number.")
                else:
                    print("Medicine/Drug not available.")
        
        elif choice3 == "2":
            while True:
                display_snack_inventory()
                snack_list = list(snack_inventory.keys())
                choice4 = get_user_input("\nEnter the number or name of the snack/food product you want to buy (or type 'exit' to cancel): ").strip()

                if choice4.lower() == 'exit':
                    break

                if choice4.isdigit():
                    choice_index = int(choice4) - 1
                    if 0 <= choice_index < len(snack_list):
                        snack_name = snack_list[choice_index]
                    else:
                        print("Invalid Choice.")
                        continue
            
                else:
                    snack_name = choice4.title()
            
                if snack_name in snack_inventory:
                    try:
                        while True:
                            quantity = int(get_user_input("Enter quantity: "))
                            if 0 < quantity <= snack_inventory[snack_name]["stock"]:
                                item_cost = quantity * snack_inventory[snack_name]["price"]
                                total_cost += item_cost
                                snack_inventory[snack_name]["stock"] -= quantity
                                purchased_items.append((snack_name, quantity, snack_inventory[snack_name]["price"], item_cost))
                                print(f"Added {quantity} x {snack_name} to cart. Subtotal: PHP {total_cost}")
                                break
                            else:
                                print("Invalid quantity or insufficient stock.")
                    except ValueError:
                            print("Please enter a valid number.")
                else:
                    print("Snack/Food product not available.")

        elif choice3 == "3":
            while True:
                display_hygiene_inventory()
                hygiene_list = list(hygiene_inventory.keys())
                choice4 = get_user_input("\nEnter the number or name of the hygiene kit you want to buy (or type 'exit' to cancel): ").strip()

                if choice4.lower() == 'exit':
                    break

                if choice4.isdigit():
                    choice_index = int(choice4) - 1
                    if 0 <= choice_index < len(hygiene_list):
                        hygiene_name = hygiene_list[choice_index]
                    else:
                        print("Invalid Choice.")
                        continue
            
                else:
                    hygiene_name = choice4.title()
            
                if hygiene_name in hygiene_inventory:
                    try:
                        while True:
                            quantity = int(get_user_input("Enter quantity: "))
                            if 0 < quantity <= hygiene_inventory[hygiene_name]["stock"]:
                                item_cost = quantity * hygiene_inventory[hygiene_name]["price"]
                                total_cost += item_cost
                                hygiene_inventory[hygiene_name]["stock"] -= quantity
                                purchased_items.append((hygiene_name, quantity, hygiene_inventory[hygiene_name]["price"], item_cost))
                                print(f"Added {quantity} x {hygiene_name} to cart. Subtotal: PHP {total_cost}")
                                break
                            else:
                                print("Invalid quantity or insufficient stock.")
                    except ValueError:
                            print("Please enter a valid number.")
                else:
                    print("Hygiene product not available.")
        
        elif choice3 == "4":
            confirm_checkout = get_valid_confirmation("Do you want to proceed to checkout? (Y/N): ")
            if confirm_checkout == 'Y' or 'y':
                break
            if confirm_checkout == 'N' or 'n':
                continue

        elif choice3 == "5":
            confirm_exit = get_valid_confirmation("Would you like to cancel your transaction? (Y/N): ")
            if confirm_exit == 'yes':
                import Kiovendmain
                Kiovendmain.main()
            if confirm_exit == 'no':
                continue
            
        else:
            print("Invalid Choice.")
            
    if purchased_items:
        print("\nGenerating receipt...")
        save_transaction(customer_info, purchased_items, total_cost)
        print_receipt(customer_info, purchased_items, total_cost)
    else:
        print("Transaction cancelled.")
    
    



