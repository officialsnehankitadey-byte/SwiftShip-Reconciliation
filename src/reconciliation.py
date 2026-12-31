import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent


def reconcile_data(orders, tracking, invoices):

    exceptions = []

    # Create a lookup of valid ERP order IDs
    valid_order_ids = set(orders["order_id"])

    # Find the latest tracking event for each order
    tracking["event_timestamp"] = pd.to_datetime(
        tracking["event_timestamp"]
    )

    latest_tracking = (
        tracking.sort_values("event_timestamp")
        .groupby("order_id")
        .tail(1)
    )

    # Create lookup for latest tracking events
    tracking_lookup = latest_tracking.set_index("order_id").to_dict(
        "index"
    )

    # Create invoice lookup
    invoice_lookup = invoices.groupby("order_id").first().to_dict(
        "index"
    )

    # Reconciliation date for our simulation
    today = datetime(2026, 12, 30)

    print("Starting reconciliation...")

    # Exception detection will be added here.
        # 1. SLA BREACH DETECTION

    for _, order in orders.iterrows():

        order_id = order["order_id"]
        if order.get("order_status", "Active") == "Cancelled":
            continue
        promised_date = order["promised_delivery_date"]

        events = tracking[
            tracking["order_id"] == order_id
        ].sort_values("event_timestamp")

        delivered_events = events[
            events["status"] == "Delivered"
        ]

        if not delivered_events.empty:

            delivery_date = delivered_events.iloc[-1][
                "event_timestamp"
            ]

            if delivery_date.date() > promised_date.date():

                penalty = (
                    100 if order["customer_tier"] == "Enterprise"
                    else 50
                )

                exceptions.append({
                    "exception_type": "SLA Breach",
                    "order_id": order_id,
                    "carrier": order["carrier"],
                    "customer_tier": order["customer_tier"],
                    "financial_impact": penalty,
                    "description": "Shipment delivered after promised date"
                })

        else:

            if promised_date.date() < today.date():

                penalty = (
                    100 if order["customer_tier"] == "Enterprise"
                    else 50
                )

                exceptions.append({
                    "exception_type": "SLA Breach",
                    "order_id": order_id,
                    "carrier": order["carrier"],
                    "customer_tier": order["customer_tier"],
                    "financial_impact": penalty,
                    "description": "Shipment overdue and not delivered"
                })
        
    # 2. BILLING OVERCHARGE DETECTION

    for _, invoice in invoices.iterrows():

        order_id = invoice["order_id"]

        # Check whether the invoice belongs to a valid ERP order
        if order_id not in valid_order_ids:
            continue

        order = orders[
            orders["order_id"] == order_id
        ].iloc[0]

        if order.get("order_status", "Active") == "Cancelled":
            exceptions.append({
                "exception_type": "Billing Overcharge",
                "order_id": order_id,
                "invoice_id": invoice["invoice_id"],        
                "carrier": invoice["carrier"],
                "customer_tier": order["customer_tier"],
                "financial_impact": round(float(invoice["invoiced_amount"]), 2),
                "description": (
                    f"Invoice ${invoice['invoiced_amount']:.2f} "
                    "issued for a cancelled shipment"
                )
            })
            continue

        contracted_rate = order["contracted_shipping_rate"]
        invoiced_amount = invoice["invoiced_amount"]

        difference = invoiced_amount - contracted_rate

        # Allow a tolerance of $5
        if difference > 5:

            exceptions.append({
                "exception_type": "Billing Overcharge",
                "order_id": order_id,
                "invoice_id": invoice["invoice_id"],
                "carrier": invoice["carrier"],
                "customer_tier": order["customer_tier"],
                "financial_impact": round(difference, 2),
                "description": (
                    f"Carrier charged ${invoiced_amount:.2f} "
                    f"against contracted rate ${contracted_rate:.2f}"
                )
            })
        
    # 3. STALLED SHIPMENT DETECTION

    for order_id in valid_order_ids:
        order = orders[orders["order_id"] == order_id].iloc[0]

        if order.get("order_status", "Active") == "Cancelled":
            continue

        events = tracking[
            tracking["order_id"] == order_id
        ].sort_values("event_timestamp")

        if events.empty:
            continue

        latest_event = events.iloc[-1]

        last_update = latest_event["event_timestamp"]
        latest_status = latest_event["status"]

        hours_since_update = (
            today - last_update.to_pydatetime()
        ).total_seconds() / 3600

        if (
            latest_status in ["Picked Up", "In Transit", "Out for Delivery"]
            and hours_since_update > 48
        ):

            order = orders[
                orders["order_id"] == order_id
            ].iloc[0]

            exceptions.append({
                "exception_type": "Stalled Shipment",
                "order_id": order_id,
                "carrier": order["carrier"],
                "customer_tier": order["customer_tier"],
                "financial_impact": 0,
                "description": (
                    f"No tracking update for "
                    f"{hours_since_update:.1f} hours"
                )
            })

    # 4. ORPHAN AND CONFLICT DETECTION

    # Detect contradictory tracking statuses
    active_statuses = ["Picked Up", "In Transit", "Out for Delivery"]

    for order_id, events in tracking.sort_values("event_timestamp").groupby("order_id")    :

        delivered_events = events[events["status"] == "Delivered"]

        if delivered_events.empty:
            continue

        last_delivered = delivered_events.iloc[-1]

        later_events = events[
            (events["event_timestamp"] > last_delivered["event_timestamp"])
            & (events["status"].isin(active_statuses))
        ]

        if not later_events.empty:
            conflict = later_events.iloc[0]

            if order_id in valid_order_ids:
                order = orders[orders["order_id"] == order_id].iloc[0]
                carrier = order["carrier"]
                tier = order["customer_tier"]
            else:
                carrier = conflict["carrier"]
                tier = "Unknown"

            exceptions.append({
                "exception_type": "Orphan / Conflict",
                "order_id": order_id,
                "carrier": carrier,
                "customer_tier": tier,
                "financial_impact": 0,
                "description": (
                    f"Tracking conflict: event {last_delivered['event_id']} marked Delivered, "
                    f"but later event {conflict['event_id']} shows {conflict['status']}"
                )
            })

    # Check orphan tracking records
    for _, event in tracking.iterrows():

        if event["order_id"] not in valid_order_ids:

            exceptions.append({
                "exception_type": "Orphan / Conflict",
                "order_id": event["order_id"],
                "carrier": event["carrier"],
                "customer_tier": "Unknown",
                "financial_impact": 0,
                "description": (
                    f"Tracking event {event['event_id']} "
                    "has no matching ERP order"
                )
            })

    # Check orphan invoices
    for _, invoice in invoices.iterrows():

        if invoice["order_id"] not in valid_order_ids:

            exceptions.append({
                "exception_type": "Orphan / Conflict",
                "order_id": invoice["order_id"],
                "invoice_id": invoice["invoice_id"],
                "carrier": invoice["carrier"],
                "customer_tier": "Unknown",
                "financial_impact": invoice["invoiced_amount"],
                "description": (
                    f"Invoice {invoice['invoice_id']} "
                    "has no matching ERP order"
                )
            })

    return pd.DataFrame(exceptions)

if __name__ == "__main__":

    import sys
    sys.path.append(str(PROJECT_DIR / "src"))

    from ingestion import load_data
    orders, tracking, invoices, quarantine = load_data()

    results = reconcile_data(orders, tracking, invoices)

    print("\nReconciliation completed!")
    print("\nExceptions by type:")
    print(results["exception_type"].value_counts())

    print("\nTotal exceptions:", len(results))

    print(
        "Total financial impact: $",
        round(results["financial_impact"].sum(), 2)
    )

    results.to_csv(
        PROJECT_DIR / "data" / "exceptions.csv",
        index=False
    )

    print("\nExceptions saved successfully!")