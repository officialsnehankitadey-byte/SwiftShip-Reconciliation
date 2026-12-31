import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
QUARANTINE_DIR = PROJECT_DIR / "data" / "quarantine"
QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)


def normalize_dates(df, columns):
    df = df.copy()

    for column in columns:
        df[column] = pd.to_datetime(
            df[column],
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

    return df


def normalize_amounts(df, columns):
    df = df.copy()

    for column in columns:
        df[column] = (
            df[column]
            .astype(str)
            .str.replace("INR", "", regex=False)
            .str.replace("₹", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    return df

def validate_data(orders, tracking, invoices):

    quarantine = []

    # Step 1: Normalize dates
    orders = normalize_dates(
        orders, ["order_date", "promised_delivery_date"]
    )

    tracking = normalize_dates(
        tracking, ["event_timestamp"]
    )

    invoices = normalize_dates(
        invoices, ["invoice_date"]
    )

    # Step 2: Normalize financial amounts
    orders = normalize_amounts(
        orders, ["order_value", "contracted_shipping_rate"]
    )

    invoices = normalize_amounts(
        invoices, ["contracted_amount", "invoiced_amount"]
    )

    # Step 3: Check invalid order records
    invalid_orders = orders[
    orders["order_id"].isna()
        |orders["order_date"].isna()
        |orders["promised_delivery_date"].isna()
        |orders["order_value"].isna()
        |orders["contracted_shipping_rate"].isna()
    ].copy()

    for _, row in invalid_orders.iterrows():
        quarantine.append({
            "source": "ERP Orders",
            "record_id": row["order_id"],
            "reason": "Invalid or unreadable date or shipping rate"
        })

    orders = orders.drop(invalid_orders.index)

    # Step 4: Check invalid tracking records
    invalid_tracking = tracking[
        tracking["event_timestamp"].isna()
        | tracking["event_id"].isna()
        | tracking["order_id"].isna()
    ].copy()

    for _, row in invalid_tracking.iterrows():
        quarantine.append({
            "source": "Tracking",
            "record_id": row["event_id"],
            "reason": "Invalid timestamp or missing event/order ID"
        })

    tracking = tracking.drop(invalid_tracking.index)

    # Step 5: Detect duplicate tracking events
    duplicates = tracking[
        tracking.duplicated(subset=["event_id"], keep="first")
    ].copy()

    for _, row in duplicates.iterrows():
        quarantine.append({
            "source": "Tracking",
            "record_id": row["event_id"],
            "reason": "Duplicate tracking event ID"
        })

    tracking = tracking.drop_duplicates(
        subset=["event_id"], keep="first"
    )

    # Step 6: Check invalid invoices
    invalid_invoices = invoices[
    invoices["invoice_id"].isna()
        | invoices["order_id"].isna()
        | invoices["invoice_date"].isna()
        | invoices["invoiced_amount"].isna()
        | invoices["contracted_amount"].isna()
    ].copy()

    for _, row in invalid_invoices.iterrows():
        quarantine.append({
            "source": "Invoices",
            "record_id": row["invoice_id"],
            "reason": "Missing invoice/order ID or invalid date or invoice amount"
        })

    invoices = invoices.drop(invalid_invoices.index)

    # Step 7: Save quarantine records
    quarantine_df = pd.DataFrame(
        quarantine,
        columns=["source", "record_id", "reason"]
    )

    quarantine_df.to_csv(
        QUARANTINE_DIR / "quarantined_records.c    sv",
        index=False
    )

    print("Validation completed!")
    print("Valid orders:", len(orders))
    print("Valid tracking events:", len(tracking))
    print("Valid invoices:", len(invoices))
    print("Quarantined records:", len(quarantine_df))

    return orders, tracking, invoices, quarantine_df
