from inventory import InventorySystem

inv = InventorySystem()

while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. Update Product")
    print("3. Delete Product")
    print("4. View Products")
    print("5. Record Sale")
    print("6. Record Purchase")
    print("7. View Transactions")
    print("8. Low Stock Alert")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        inv.add_product()
    elif choice == "2":
        inv.update_product()
    elif choice == "3":
        inv.delete_product()
    elif choice == "4":
        inv.view_products()
    elif choice == "5":
        pid = input("Enter Product ID to sell: ")
        qty = int(input("Enter quantity: "))
        inv.add_transaction(pid, "Sale", qty)
    elif choice == "6":
        pid = input("Enter Product ID to purchase: ")
        qty = int(input("Enter quantity: "))
        inv.add_transaction(pid, "Purchase", qty)
    elif choice == "7":
        inv.view_transactions()
    elif choice == "8":
        inv.low_stock_alert()
    elif choice == "9":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
