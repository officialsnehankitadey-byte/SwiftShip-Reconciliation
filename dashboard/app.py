
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

st.set_page_config(
    page_title="SwiftShip Reconciliation",
    page_icon="📦",
    layout="wide"
)

st.title("📦 SwiftShip Logistics")
st.subheader("Shipment & Billing Reconciliation Dashboard")

# Load data
exceptions = pd.read_csv(DATA_DIR / "exceptions.csv")
orders = pd.read_csv(DATA_DIR / "erp_orders.csv")
tracking = pd.read_csv(DATA_DIR / "tracking_events.csv")
tracking = tracking.drop_duplicates(
    subset=["event_id"],
    keep="first"
)
invoices = pd.read_csv(DATA_DIR / "invoices.csv")
quarantine_path = DATA_DIR / "quarantine" / "quarantined_records.csv"

if quarantine_path.exists():
    quarantine = pd.read_csv(quarantine_path)
else:
    quarantine = pd.DataFrame()

# Sidebar filters
st.sidebar.header("Filter Exceptions")

carriers = ["All"] + sorted(exceptions["carrier"].dropna().unique().tolist())
selected_carrier = st.sidebar.selectbox("Carrier", carriers)

tiers = ["All"] + sorted(exceptions["customer_tier"].dropna().unique().tolist())
selected_tier = st.sidebar.selectbox("Customer Tier", tiers)

types = ["All"] + sorted(exceptions["exception_type"].dropna().unique().tolist())
selected_type = st.sidebar.selectbox("Exception Type", types)

filtered = exceptions.copy()

if selected_carrier != "All":
    filtered = filtered[filtered["carrier"] == selected_carrier]

if selected_tier != "All":
    filtered = filtered[filtered["customer_tier"] == selected_tier]

if selected_type != "All":
    filtered = filtered[filtered["exception_type"] == selected_type]

# Key performance indicators
total_risk = filtered["financial_impact"].sum()

sla_orders = exceptions[
    exceptions["exception_type"] == "SLA Breach"
]["order_id"].nunique()

sla_rate = (sla_orders / len(orders) * 100) if len(orders) else 0

overcharges = len(
    exceptions[exceptions["exception_type"] == "Billing Overcharge"]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Financial Impact at Risk", f"${total_risk:,.2f}")
col2.metric("SLA Breach Rate", f"{sla_rate:.1f}%")
col3.metric("Overcharges Found", overcharges)
col4.metric("Quarantined Records", len(quarantine))

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Financial Impact by Exception Type")

    type_data = (
        filtered.groupby("exception_type")["financial_impact"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        type_data,
        x="exception_type",
        y="financial_impact",
        color="exception_type",
        title="Financial Exposure"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Financial Impact by Carrier")

    carrier_data = (
        filtered.groupby("carrier")["financial_impact"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        carrier_data,
        x="carrier",
        y="financial_impact",
        color="carrier",
        title="Carrier-wise Exposure"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Exception records
st.subheader("Exception Records")

st.dataframe(filtered, use_container_width=True)

# Individual exception details

# Individual exception details
st.subheader("Investigate an Exception")

if not filtered.empty:
    selected_index = st.selectbox(
        "Select an exception",
        filtered.index,
        format_func=lambda x: (
            f"{filtered.loc[x, 'order_id']} — "
            f"{filtered.loc[x, 'exception_type']} — "
            f"{filtered.loc[x, 'description']}"
        )
    )

    selected = filtered.loc[selected_index]
    order_id = selected["order_id"]

    st.write("**Exception:**", selected["exception_type"])
    st.write("**Financial Impact:**", f"${selected['financial_impact']:,.2f}")
    st.write("**Description:**", selected["description"])

    erp_record = orders[orders["order_id"] == order_id]
    tracking_records = tracking[tracking["order_id"] == order_id]
    invoice_records = invoices[invoices["order_id"] == order_id]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### ERP Order")
        if not erp_record.empty:
            st.dataframe(erp_record, use_container_width=True)
        else:
            st.warning("No matching ERP order.")

    with col2:
        st.markdown("### Tracking Events")
        if not tracking_records.empty:
            st.dataframe(tracking_records, use_container_width=True)
        else:
            st.warning(
                "No tracking events found for this order. "
                "The shipment may have been cancelled before carrier pickup."
            )

    with col3:
        st.markdown("### Invoice Records")
        if not invoice_records.empty:
            st.dataframe(invoice_records, use_container_width=True)
        else:
            st.warning("No matching invoice.")

else:
    st.info("No exceptions match the selected filters.")


# Quarantine section
st.divider()
st.subheader("Quarantined Records")

if not quarantine.empty:
    st.dataframe(quarantine, use_container_width=True)
else:
    st.success("No quarantined records.")

st.caption("SwiftShip Logistics | Reconciliation & Operations Intelligence")
