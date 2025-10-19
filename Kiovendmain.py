import KioVend

def main():
    while True:
        print("\nKio-Vend Machine")
        print("1. View Inventory")
        print("2. Purchase Product")
        print("3. Exit")
        choice = KioVend.get_user_input("Enter choice: ")
        
        if choice == "1":
            print("\nProduct Categories")
            print("1. Medicinal Drugs")
            print("2. Foods and Snacks")
            print("3. Hygiene Kits")
            choice2 = KioVend.get_user_input("Enter choice: ")

            if choice2 == "1":
                KioVend.display_med_inventory()

            elif choice2 == "2":
                KioVend.display_snack_inventory()
            
            elif choice2 == "3":
                KioVend.display_hygiene_inventory()
        
        elif choice == "2":
            KioVend.purchase_product()

        elif choice == "3":
            print("Exiting program. Thank you!")
            break
        
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()

    #LIST OF MEMBERS
    # HEZRON MHEL A. APATAN
    # CHARLES GERALD E. NAMANG
    # KEZIAH RINSULAT