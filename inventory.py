import json
import os
from datetime import datetime

DB_FILE = "inventory_db.json"

class InventorySystem:

    def __init__(self):
        if not os.path.exists(DB_FILE):
            with open(DB_FILE, "w") as f:
                json.dump({"products": {}, "transactions": []}, f)

    def load_data(self):
        with open(DB_FILE, "r") as f:
            return json.load(f)

    def save_data(self, data):
        with open(DB_FILE, "w") as f:
            json.dump(data, f, indent=4)

    # ===== PRODUCT MANAGEMENT =====
    def add_product(self):
        data = self.load_data()
        pid = input("Enter Product ID: ")
        if pid in data["products"]:
            print("Product ID already exists!")
            return

        name = input("Enter Product Name: ")
        price = float(input("Enter Price per unit: "))
        quantity = int(input("Enter Quantity: "))

        data["products"][pid] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        self.save_data(data)
        print(f"Product '{name}' added successfully!")

    def update_product(self):
        data = self.load_data()
        pid = input("Enter Product ID to update: ")
        if pid not in data["products"]:
            print("Product not found!")
            return

        name = input("Enter new name: ")
        price = float(input("Enter new price: "))
        quantity = int(input("Enter new quantity: "))

        data["products"][pid].update({
            "name": name,
            "price": price,
            "quantity": quantity
        })

        self.save_data(data)
        print("Product updated successfully!")

    def delete_product(self):
        data = self.load_data()
        pid = input("Enter Product ID to delete: ")
        if pid in data["products"]:
            name = data["products"][pid]["name"]
            del data["products"][pid]
            self.save_data(data)
            print(f"Product '{name}' deleted successfully!")
        else:
            print("Product not found!")

    # ===== STOCK MANAGEMENT =====
    def view_products(self):
        data = self.load_data()
        if not data["products"]:
            print("No products in inventory.")
            return
        print("\n--- Current Inventory ---")
        print("{:<10} {:<20} {:<10} {:<10}".format("ID","Name","Price","Qty"))
        for pid, info in data["products"].items():
            print("{:<10} {:<20} {:<10} {:<10}".format(pid, info["name"], info["price"], info["quantity"]))

    # ===== TRANSACTIONS =====
    def add_transaction(self, pid, type_, qty):
        data = self.load_data()
        if pid not in data["products"]:
            print("Product not found!")
            return False

        if type_ == "Sale" and qty > data["products"][pid]["quantity"]:
            print("Insufficient stock!")
            return False

        if type_ == "Sale":
            data["products"][pid]["quantity"] -= qty
        else:  # Purchase
            data["products"][pid]["quantity"] += qty

        transaction = {
            "pid": pid,
            "type": type_,
            "qty": qty,
            "price": data["products"][pid]["price"],
            "total": qty * data["products"][pid]["price"],
            "date": str(datetime.now())
        }

        data["transactions"].append(transaction)
        self.save_data(data)
        print(f"{type_} recorded successfully!")
        return True

    def view_transactions(self):
        data = self.load_data()
        if not data["transactions"]:
            print("No transactions found.")
            return
        print("\n--- Transaction History ---")
        print("{:<10} {:<10} {:<6} {:<8} {:<10} {:<20}".format("PID","Type","Qty","Price","Total","Date"))
        for t in data["transactions"]:
            print("{:<10} {:<10} {:<6} {:<8} {:<10} {:<20}".format(
                t["pid"], t["type"], t["qty"], t["price"], t["total"], t["date"]
            ))

    # ===== LOW STOCK ALERT =====
    def low_stock_alert(self, threshold=5):
        data = self.load_data()
        print("\n--- Low Stock Alert ---")
        for pid, info in data["products"].items():
            if info["quantity"] <= threshold:
                print(f"Product '{info['name']}' - Qty: {info['quantity']}")
