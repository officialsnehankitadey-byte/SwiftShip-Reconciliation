import pandas as pd
from pathlib import Path

from validation import validate_data

# Locate project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

# Create quarantine folder
QUARANTINE_DIR = DATA_DIR / "quarantine"
QUARANTINE_DIR.mkdir(exist_ok=True)


def load_data():
    orders = pd.read_csv(DATA_DIR / "erp_orders.csv")
    tracking = pd.read_csv(DATA_DIR / "tracking_events.csv")
    invoices = pd.read_csv(DATA_DIR / "invoices.csv")

    print("Data loaded successfully!")

    orders, tracking, invoices, quarantine = validate_data(
        orders, tracking, invoices
    )

    return orders, tracking, invoices, quarantine

if __name__ == "__main__":
    load_data()