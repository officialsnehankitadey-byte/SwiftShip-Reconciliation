import pandas as pd
import random
import json
from datetime import datetime, timedelta
from pathlib import Path

# Keep random data consistent every time
random.seed(42)

# Find the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Create the data folder path
DATA_DIR = PROJECT_DIR / "data"

# Make sure the data folder exists
DATA_DIR.mkdir(exist_ok=True)

# Available carriers
CARRIERS = ["DHL", "FedEx", "BlueDart"]

# Available customer tiers
CUSTOMER_TIERS = ["Enterprise", "Standard"]

# Number of orders to generate
NUM_ORDERS = 60

def generate_erp_orders():

    orders = []

    for i in range(1, NUM_ORDERS + 1):

        order = {
            "order_id": f"ORD{i:03d}",
            "customer_id": f"CUST{random.randint(1, 20):03d}",
            "customer_tier": random.choice(CUSTOMER_TIERS),
            "carrier": random.choice(CARRIERS),

            "order_date": (
                datetime(2026, 12, 30) - timedelta(days=random.randint(5, 15))
            ).strftime("%Y-%m-%d"),

            "promised_delivery_date": (
                datetime(2026, 12, 30) + timedelta(days=random.randint(1, 5))
            ).strftime("%Y-%m-%d"),

            "order_value": round(random.uniform(200, 2000), 2),

            "contracted_shipping_rate": round(random.uniform(50, 200), 2)
        }

        orders.append(order)

    return orders




def generate_tracking_events(orders):

    tracking_events = []

    statuses = [
        "Picked Up",
        "In Transit",
        "Out for Delivery",
        "Delivered"
    ]

    for order in orders:

        # Generate 3 tracking events for each order
        for i in range(3):

            event = {
                "event_id": f"EVT{order['order_id'][-3:]}{i+1}",
                "order_id": order["order_id"],
                "carrier": order["carrier"],
                "status": statuses[i],
                "event_timestamp": (
                    datetime(2026, 12, 20)
                    + timedelta(days=i)
                ).strftime("%Y-%m-%d %H:%M:%S")
            }

            tracking_events.append(event)

    return tracking_events

def generate_invoices(orders):

    invoices = []

    for i, order in enumerate(orders, start=1):

        contracted_rate = order["contracted_shipping_rate"]

        # Create intentional billing overcharges
        if i % 5 == 0:
            invoiced_amount = round(contracted_rate + 75, 2)
        else:
            invoiced_amount = contracted_rate

        invoice = {
            "invoice_id": f"INV{i:03d}",
            "order_id": order["order_id"],
            "carrier": order["carrier"],
            "contracted_amount": contracted_rate,
            "invoiced_amount": invoiced_amount,
            "invoice_date": "2026-12-30"
        }

        invoices.append(invoice)

    return invoices

def main():

    # Generate ERP orders
    orders = generate_erp_orders()

    orders_df = pd.DataFrame(orders)
    orders_df.to_csv(DATA_DIR / "erp_orders.csv", index=False)

    # Generate carrier tracking events
    tracking_events = generate_tracking_events(orders)

    tracking_df = pd.DataFrame(tracking_events)
    tracking_df.to_csv(DATA_DIR / "tracking_events.csv", index=False)

    # Generate invoices
    invoices = generate_invoices(orders)

    invoices_df = pd.DataFrame(invoices)
    invoices_df.to_csv(DATA_DIR / "invoices.csv", index=False)

    print("ERP orders:", len(orders_df))
    print("Tracking events:", len(tracking_df))
    print("Invoices:", len(invoices_df))

    print("All datasets generated successfully!")


if __name__ == "__main__":
    main()