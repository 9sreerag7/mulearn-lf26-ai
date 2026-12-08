
import json
from datetime import date

# Menu with item prices
menu = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Sandwich": 100,
    "French Fries": 80,
    "Shawarma": 150,
    "Juice": 60
}


def load_orders():
    """Load orders from the JSON file."""
    try:
        with open("orders.json", "r") as file:
            orders = json.load(file)
        return orders
    except FileNotFoundError:
        print("Error: orders.json file not found.")
        return []
    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return []


def calculate_total(items):
    """Calculate the subtotal of an order."""
    if not items:
        print("Empty order detected.")
        return None

    total = 0

    for item, quantity in items.items():
        if item not in menu:
            print(f"Invalid menu item: {item}")
            return None

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            print(f"Invalid quantity for {item}.")
            return None

        total += menu[item] * quantity

    return total


def apply_discount(total):
    """Apply discounts based on order value."""
    if total >= 500:
        return total * 0.10
    elif total >= 300:
        return total * 0.05
    return 0


def calculate_delivery(total):
    """Calculate delivery charge."""
    if total >= 500:
        return 0
    return 40


def process_orders(orders):
    """Process all valid orders."""
    processed_orders = []
    total_revenue = 0

    for order in orders:
        print(f"\nProcessing Order #{order['order_id']}")

        subtotal = calculate_total(order.get("items", {}))

        if subtotal is None:
            print("Order skipped due to invalid details.")
            continue

        discount = apply_discount(subtotal)
        delivery = calculate_delivery(subtotal)
        final_total = subtotal - discount + delivery

        processed_orders.append({
            "order_id": order["order_id"],
            "customer": order["customer"],
            "subtotal": subtotal,
            "discount": discount,
            "delivery": delivery,
            "final_total": final_total
        })

        total_revenue += final_total

        print(f"Customer: {order['customer']}")
        print(f"Subtotal: Rs. {subtotal:.2f}")
        print(f"Discount: Rs. {discount:.2f}")
        print(f"Delivery: Rs. {delivery:.2f}")
        print(f"Final Total: Rs. {final_total:.2f}")

    return processed_orders, total_revenue


def generate_report(processed_orders, total_revenue):
    """Generate daily sales report."""
    report_date = date.today().strftime("%d-%m-%Y")

    lines = [
        "FOOD DELIVERY - DAILY SALES REPORT",
        f"Date: {report_date}",
        "-" * 40,
        f"Total Orders Processed: {len(processed_orders)}",
        f"Total Revenue: Rs. {total_revenue:.2f}"
    ]

    if processed_orders:
        highest_order = max(
            processed_orders,
            key=lambda order: order["final_total"]
        )

        lines.extend([
            "",
            "HIGHEST VALUE ORDER",
            f"Order ID: {highest_order['order_id']}",
            f"Customer: {highest_order['customer']}",
            f"Order Value: Rs. {highest_order['final_total']:.2f}"
        ])
    else:
        lines.append("No valid orders were processed.")

    report = "\n".join(lines)

    with open("sales_report.txt", "w") as file:
        file.write(report)

    print("\n" + report)
    print("\nSales report saved successfully.")


def main():
    print("=" * 40)
    print("FOOD DELIVERY ORDER PROCESSOR")
    print("=" * 40)

    orders = load_orders()

    if not orders:
        print("No orders available to process.")
        return

    processed_orders, total_revenue = process_orders(orders)
    generate_report(processed_orders, total_revenue)


if __name__ == "__main__":
    main()
