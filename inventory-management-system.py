from datetime import datetime

products = []
sales = []

LOW_STOCK_THRESHOLD = 5

def find_product(key):
    key = str(key).strip()
    for p in products:
        if p["id"] == key or p["name"].lower() == key.lower():
            return p
    return None

def divider():
    print("-" * 45)

def add_product():
    print("\n[ Add New Product ]")
    pid = input("Product ID   : ").strip()
    if not pid:
        print("  ID cannot be empty."); return
    if find_product(pid):
        print("  A product with that ID already exists."); return
    name = input("Name         : ").strip()
    if not name:
        print("  Name cannot be empty."); return

    for p in products:
        if p["name"].lower() == name.lower():
            print("  A product with that name already exists."); return

    try:
        price = float(input("Price (₱)    : "))
    except ValueError:
        print("  Price must be a number."); return
    if price < 0:
        print("  Price must be a positive number."); return

    try:
        stock = int(input("Initial Stock: "))
    except ValueError:
        print("  Stock must be a whole number."); return
    if stock < 0:
        print("  Stock must be a non-negative number."); return

    products.append({"id": pid, "name": name, "price": price, "stock": stock})
    print(f"  ✓ '{name}' added successfully.")

def update_product():
    print("\n[ Update Product ]")
    key = input("Search by ID or name: ").strip()
    p = find_product(key)
    if not p:
        print("  Product not found."); return
    print(f"  Editing: [{p['id']}] {p['name']}  ₱{p['price']:,.2f}  Stock: {p['stock']}")
    print("  Leave blank to keep current value.")
    new_name = input("  New name  : ").strip()
    new_price = input("  New price : ").strip()
    new_stock = input("  New stock : ").strip()
    if new_name:
        p["name"] = new_name
    if new_price:
        try:
            val = float(new_price)
            if val < 0:
                print("  Price must be a positive number — skipped.")
            else:
                p["price"] = val
        except ValueError:
            print("  Invalid price — skipped.")
    if new_stock:
        try:
            val = int(new_stock)
            if val < 0:
                print("  Stock must be a non-negative number — skipped.")
            else:
                p["stock"] = val
        except ValueError:
            print("  Invalid stock — skipped.")
    print("  ✓ Product updated.")

def record_sale():
    print("\n[ Record Sale ]")
    key = input("Search by ID or name: ").strip()
    p = find_product(key)
    if not p:
        print("  Product not found."); return
    print(f"  Product : {p['name']}  |  Price: ₱{p['price']:,.2f}  |  In stock: {p['stock']}")
    try:
        qty = int(input("  Quantity sold: "))
    except ValueError:
        print("  Quantity must be a number."); return
    if qty <= 0:
        print("  Quantity must be positive."); return
    if qty > p["stock"]:
        print(f"  Not enough stock (available: {p['stock']})."); return
    p["stock"] -= qty
    total = qty * p["price"]
    sales.append({
        "product_id": p["id"],
        "name"      : p["name"],
        "qty"       : qty,
        "total"     : total,
        "date"      : datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    print(f"  ✓ Sale recorded — {qty} x {p['name']} = ₱{total:,.2f}")
    if p["stock"] <= LOW_STOCK_THRESHOLD:
        print(f"  ⚠ LOW STOCK ALERT: only {p['stock']} unit(s) left!")

def low_stock_alerts():
    print("\n[ Low Stock Alerts  (threshold ≤ {}) ]".format(LOW_STOCK_THRESHOLD))
    divider()
    alerts = [p for p in products if p["stock"] <= LOW_STOCK_THRESHOLD]
    if not alerts:
        print("  All products are sufficiently stocked.")
        return
    print(f"  {'ID':<6} {'Name':<20} {'Stock':>5}")
    divider()
    for p in alerts:
        print(f"  {p['id']:<6} {p['name']:<20} {p['stock']:>5}")

def inventory_value():
    print("\n[ Total Inventory Value ]")
    divider()
    total = 0.0
    print(f"  {'ID':<6} {'Name':<20} {'Stock':>6} {'Price':>8} {'Value':>10}")
    divider()
    for p in products:
        val = p["stock"] * p["price"]
        total += val
        print(f"  {p['id']:<6} {p['name']:<20} {p['stock']:>6} {p['price']:>12,.2f} {val:>12,.2f}")
    divider()
    print(f"  {'TOTAL INVENTORY VALUE':>42} ₱{total:>12,.2f}")

def search_product():
    print("\n[ Search Product ]")
    key = input("Enter ID or name: ").strip()
    p = find_product(key)
    if not p:
        print("  No product found."); return
    divider()
    print(f"  ID    : {p['id']}")
    print(f"  Name  : {p['name']}")
    print(f"  Price : ₱{p['price']:,.2f}")
    print(f"  Stock : {p['stock']}")

def sales_history():
    print("\n[ Sales History ]")
    divider()
    if not sales:
        print("  No sales recorded yet."); return
    print(f"  {'Date':<17} {'Product':<18} {'Qty':>4} {'Total':>10}")
    divider()
    grand = 0.0
    for s in sales:
        print(f"  {s['date']:<17} {s['name']:<18} {s['qty']:>4} ₱{s['total']:>12,.2f}")
        grand += s["total"]
    divider()
    print(f"  {'GRAND TOTAL':>40} ₱{grand:>12,.2f}")

def view_all_products():
    print("\n[ All Products ]")
    divider()
    if not products:
        print("  No products added yet."); return
    print(f"  {'ID':<6} {'Name':<20} {'Price':>8} {'Stock':>6}")
    divider()
    for p in products:
        print(f"  {p['id']:<6} {p['name']:<20} {p['price']:>12,.2f} {p['stock']:>6}")

def menu():
    options = {
        "1": ("Add New Product",           add_product),
        "2": ("Update Product / Stock",    update_product),
        "3": ("Record Sale",               record_sale),
        "4": ("Low Stock Alerts",          low_stock_alerts),
        "5": ("Total Inventory Value",     inventory_value),
        "6": ("Search Product",            search_product),
        "7": ("Sales History",             sales_history),
        "8": ("View All Products",         view_all_products),
        "0": ("Exit",                      None),
    }

    print("\n" + "=" * 45)
    print("      INVENTORY MANAGEMENT SYSTEM")
    print("=" * 45)

    while True:
        print()
        divider()
        for k, (label, _) in options.items():
            print(f"  [{k}] {label}")
        divider()
        choice = input("  Select option: ").strip()

        if choice == "0":
            print("\n  Goodbye!\n"); break
        elif choice in options:
            options[choice][1]()
        else:
            print("  Invalid option. Try again.")

if __name__ == "__main__":
    menu()