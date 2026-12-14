# ============================================================
# Keystone Coffee Supply - Order Tracker
# Updated for the CIS 105 Final Project
# ============================================================

TAX = 0.06          # PA sales tax
DISCOUNT = 0.10     # Loyalty members save 10%

orders = [
    {"id": 101, "customer": "Ava Nguyen",  "item": "Coffee Beans 1lb", "qty": 3, "price": 12.50, "member": True,  "address": "12 Rose St"},
    {"id": 102, "customer": "Ben Carter",  "item": "Cold Brew Kit",    "qty": 1, "price": 34.99, "member": False, "address": "8 Hill Ave"},
    {"id": 103, "customer": "Cara Diaz",   "item": "Espresso Beans 1lb", "qty": 2, "price": 15.75, "member": True,  "address": "441 Pine Rd"},
    {"id": 104, "customer": "Dan Okafor",  "item": "French Press",     "qty": 1, "price": 27.00, "member": False, "address": "9 Elm Blvd"},
]

inventory = [
    {"item": "Coffee Beans 1lb",   "stock": 42, "reorder_at": 10},
    {"item": "Cold Brew Kit",      "stock": 15, "reorder_at": 5},
    {"item": "Espresso Beans 1lb", "stock": 22, "reorder_at": 8},
    {"item": "French Press",       "stock": 3,  "reorder_at": 5},
]


def calculate_order_total(order):
    """Calculate an order total after any loyalty discount and sales tax."""
    subtotal = order["qty"] * order["price"]

    if order["member"]:
        subtotal -= subtotal * DISCOUNT

    return subtotal + subtotal * TAX


def print_daily_totals():
    """Print each order total, the grand total, and the average order value."""
    grand_total = 0

    print("--- Daily Totals ---")
    for order in orders:
        order_total = calculate_order_total(order)
        grand_total += order_total
        print(
            "Order", order["id"], "-", order["customer"],
            "- $" + format(order_total, ".2f")
        )

    average_order = grand_total / len(orders)
    print("Grand total: $" + format(grand_total, ".2f"))
    print("Average order: $" + format(average_order, ".2f"))


def print_receipts():
    """Print the shipping name and address for every order."""
    print("\n--- Receipts ---")
    for order in orders:
        print("Ship to:", order["customer"], ",", order["address"])


def print_low_stock_report():
    """List every inventory item that is below its reorder level."""
    print("\n--- Low Stock ---")
    found_low_stock = False

    for item in inventory:
        if item["stock"] < item["reorder_at"]:
            print("REORDER:", item["item"], "- only", item["stock"], "left")
            found_low_stock = True

    if not found_low_stock:
        print("All stock levels look fine.")


def find_orders(customer):
    """Return orders whose customer name contains the search text.

    The search is case-insensitive, so a full name or part of a name works.
    """
    search_text = customer.strip().casefold()
    if not search_text:
        return []

    matching_orders = []
    for order in orders:
        if search_text in order["customer"].casefold():
            matching_orders.append(order)

    return matching_orders


def show_example_search():
    """Demonstrate the customer search with the example name 'ava'."""
    search_term = "ava"
    matching_orders = find_orders(search_term)

    print("\n--- Customer Search ---")
    print("Example search for:", search_term)
    if matching_orders:
        for order in matching_orders:
            print(
                "Order", order["id"], "-", order["customer"],
                "-", order["item"], "- quantity:", order["qty"]
            )
    else:
        print("No matching orders found.")


def main():
    """Run the order tracker reports and the example customer search."""
    print_daily_totals()
    print_receipts()
    print_low_stock_report()
    show_example_search()


if __name__ == "__main__":
    main()
