# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 2 - Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System
import datetime
import math

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "price": 60, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120, "stock": 30, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 450, "stock": 20, "category": "Grocery"},
    "P202": {"name": "Cooking Oil", "price": 520, "stock": 15, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1499, "stock": 8, "category": "Electronics"},
    "P302": {"name": "Chips", "price": 20, "stock": 100, "category": "Snacks"},
}
promo_categories = {"Stationery", "Snacks"}
cart = []
purchased_categories = set()


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<14}{'Category':<13}{'Price':>7}{'Stock':>7}")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<14}{d['category']:<13}{d['price']:>7}{d['stock']:>7}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("Invalid product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"Invalid quantity (available: {inventory[code]['stock']}).")
        return
    d = inventory[code]
    d["stock"] -= qty
    cart.append({"code": code, "name": d["name"], "category": d["category"],
                 "price": d["price"], "qty": qty})
    purchased_categories.add(d["category"])
    print(f"Added {qty} x {d['name']}.")


def checkout():
    if not cart:
        print("Cart is empty.")
        return
    sub = bu.cart_subtotal(cart)
    tier = bu.tiered_discount_rate(sub)
    tier_amt = sub * tier
    promo_amt = bu.promo_discount(cart, promo_categories)
    taxable = sub - tier_amt - promo_amt
    gst = bu.gst_amount(taxable)
    total = bu.round_up_rupee(taxable + gst)

    print("\n" + "=" * 52)
    print("                 RETAIL INVOICE")
    print("Date/Time:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    print(f"{'Item':<16}{'Qty':>5}{'Price':>9}{'Amount':>12}")
    for i in cart:
        print(f"{i['name']:<16}{i['qty']:>5}{i['price']:>9}{bu.line_total(i):>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<30}{sub:>22.2f}")
    print(f"{'Tier discount (' + str(int(tier * 100)) + '%)':<30}{-tier_amt:>22.2f}")
    print(f"{'Promo discount (5%)':<30}{-promo_amt:>22.2f}")
    print(f"{'GST (18%)':<30}{gst:>22.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<30}{total:>22}")
    print("=" * 52)
    print("Categories purchased   :", sorted(purchased_categories))
    print("Promo categories bought:", sorted(purchased_categories & promo_categories))
    print("Promo not yet tried    :", sorted(promo_categories - purchased_categories))
    print("All categories touched :", sorted(purchased_categories | promo_categories))
    print(f"(Total payable approx. {math.floor(total)} rupees)")
    cart.clear()
    purchased_categories.clear()


while True:
    print("\n1.Show inventory  2.Add to cart  3.Checkout  0.Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        show_inventory()
    elif ch == "2":
        add_to_cart()
    elif ch == "3":
        checkout()
    elif ch == "0":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")
