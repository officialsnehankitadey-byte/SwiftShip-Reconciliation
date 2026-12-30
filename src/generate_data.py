import pandas as pd
import random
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
                datetime(2026, 12, 30) - timedelta(days=random.randint(1, 8))
            ).strftime("%Y-%m-%d"),

            "order_value": round(random.uniform(200, 2000), 2),

            "contracted_shipping_rate": round(random.uniform(50, 200), 2),
            "order_status": "Active"
        }

        orders.append(order)

    # Introduce one cancelled order for billing verification
    orders[-1]["order_status"] = "Cancelled"
    return orders




def generate_tracking_events(orders):
    tracking_events = []

    for index, order in enumerate(orders, start=1):
        # Cancelled shipments should not have normal tracking events
        if order["order_status"] == "Cancelled":
            continue

        promised_date = datetime.strptime(
            order["promised_delivery_date"], "%Y-%m-%d"
        )

        # Different shipment scenarios for testing
        if index % 4 == 1:
            # Delivered late
            dates = [
                promised_date - timedelta(days=3),
                promised_date - timedelta(days=2),
                promised_date - timedelta(days=1),
                promised_date + timedelta(days=2)
            ]
            final_status = "Delivered"

        elif index % 4 == 2:
            # Delivered on time
            dates = [
                promised_date - timedelta(days=4),
                promised_date - timedelta(days=3),
                promised_date - timedelta(days=2),
                promised_date - timedelta(days=1)
            ]
            final_status = "Delivered"

        elif index % 4 == 3:
            # Stalled in transit
            dates = [
                datetime(2026, 12, 20),
                datetime(2026, 12, 22),
                datetime(2026, 12, 24)
            ]
            final_status = "In Transit"

        else:
            # Recent activity, still in transit
            dates = [
                datetime(2026, 12, 27),
                datetime(2026, 12, 28),
                datetime(2026, 12, 29),
                datetime(2026, 12, 30)
            ]
            final_status = "In Transit"

        statuses = ["Picked Up", "In Transit", "Out for Delivery"]

        if final_status == "Delivered":
            statuses = [
                "Picked Up",
                "In Transit",
                "Out for Delivery",
                "Delivered"
            ]
        else:
            statuses = [
            "Picked Up",
            "In Transit",
            "In Transit",
            "In Transit"
        ][:len(dates)]

        for i, event_date in enumerate(dates):
            event = {
                "event_id": f"EVT{order['order_id'][-3:]}{i+1}",
                "order_id": order["order_id"],
                "carrier": order["carrier"],
                "status": statuses[i],
                "event_timestamp": event_date.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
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

def introduce_data_faults(orders, tracking_events, invoices):

    dirty_orders = [order.copy() for order in orders]
    dirty_tracking = [event.copy() for event in tracking_events]
    dirty_invoices = [invoice.copy() for invoice in invoices]

    # Fault 1: Duplicate tracking event
    duplicate_event = dirty_tracking[0].copy()
    dirty_tracking.append(duplicate_event)

    # Fault 2: Out-of-order tracking timestamps
    dirty_tracking[0]["event_timestamp"] = "2026-12-22 10:00:00"
    dirty_tracking[1]["event_timestamp"] = "2026-12-20 10:00:00"

    # Fault 3: Mixed date formats
    dirty_orders[0]["order_date"] = "30/12/2026"
    dirty_orders[1]["order_date"] = "Dec 29, 2026"

    # Fault 4: Mixed currency formats
    dirty_invoices[0]["invoiced_amount"] = (
        f"INR {dirty_invoices[0]['invoiced_amount']}"
    )
    dirty_invoices[1]["invoiced_amount"] = (
        f"₹{dirty_invoices[1]['invoiced_amount']}"
    )

    # Fault 5: Orphan tracking record
    orphan_event = dirty_tracking[2].copy()
    orphan_event["event_id"] = "EVT_ORPHAN001"
    orphan_event["order_id"] = "ORD999"
    dirty_tracking.append(orphan_event)

    # Fault 6: Orphan invoice
    orphan_invoice = dirty_invoices[2].copy()
    orphan_invoice["invoice_id"] = "INV_ORPHAN001"
    orphan_invoice["order_id"] = "ORD999"
    dirty_invoices.append(orphan_invoice)

    # Fault 7: Contradictory tracking status
    delivered_event = next(
        event for event in dirty_tracking
        if event["order_id"] == "ORD002"
        and event["status"] == "Delivered"
    )

    conflict_time = (
        datetime.strptime(
            delivered_event["event_timestamp"],
            "%Y-%m-%d %H:%M:%S"
        ) + timedelta(hours=1)
    )

    conflicting_event = delivered_event.copy()
    conflicting_event["event_id"] = "EVT_CONFLICT001"
    conflicting_event["status"] = "In Transit"
    conflicting_event["event_timestamp"] = (
        conflict_time.strftime("%Y-%m-%d %H:%M:%S")
    )

    dirty_tracking.append(conflicting_event)

    return dirty_orders, dirty_tracking, dirty_invoices

def main():

    orders = generate_erp_orders()
    tracking_events = generate_tracking_events(orders)
    invoices = generate_invoices(orders)

    # Introduce intentional data faults
    dirty_orders, dirty_tracking, dirty_invoices = (
        introduce_data_faults(orders, tracking_events, invoices)
    )

    # Save raw input datasets
    pd.DataFrame(dirty_orders).to_csv(
        DATA_DIR / "erp_orders.csv", index=False
    )

    pd.DataFrame(dirty_tracking).to_csv(
        DATA_DIR / "tracking_events.csv", index=False
    )

    pd.DataFrame(dirty_invoices).to_csv(
        DATA_DIR / "invoices.csv", index=False
    )

    print("ERP orders:", len(dirty_orders))
    print("Tracking events:", len(dirty_tracking))
    print("Invoices:", len(dirty_invoices))
    print("Messy datasets generated successfully!")


if __name__ == "__main__":
    main()