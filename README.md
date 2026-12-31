# SwiftShip Reconciliation

**A logistics data reconciliation and financial risk analysis platform.**

SwiftShip Reconciliation identifies shipment SLA breaches, carrier billing overcharges, stalled shipments and orphan records by reconciling data from ERP orders, carrier tracking events and invoice records.

## Live Dashboard

**[Open SwiftShip Logistics Dashboard](https://swiftship-reconciliation-ai.streamlit.app/)**

## Problem

Logistics operations often rely on disconnected systems for orders, shipment tracking and billing. This creates data inconsistencies, delayed issue detection, billing disputes and potential financial losses.

SwiftShip Reconciliation automates the process of validating, matching and analysing these records.

## Key Features

- **Data ingestion:** Loads ERP orders, tracking events and invoice records.
- **Data validation:** Normalises mixed date and currency formats and detects duplicate records.
- **Quarantine:** Separates invalid or duplicate records with recorded reasons.
- **SLA monitoring:** Identifies late deliveries and overdue shipments.
- **Billing reconciliation:** Detects invoices exceeding contracted shipping rates.
- **Stalled shipment detection:** Flags shipments without recent tracking updates.
- **Orphan detection:** Identifies tracking and invoice records without matching ERP orders.
- **Financial analysis:** Calculates exposure by exception type and carrier and ranks priority fixes.
- **Interactive dashboard:** Provides filters, financial KPIs, charts and side-by-side exception investigation.

## Technology Stack

- Python
- Pandas
- Streamlit
- Plotly
- Git and GitHub

## Project Structure

```text
SwiftShip-Reconciliation/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── erp_orders.csv
│   ├── tracking_events.csv
│   ├── invoices.csv
│   ├── exceptions.csv
│   └── quarantine/
│
├── reports/
│
├── src/
│   ├── generate_data.py
│   ├── ingestion.py
│   ├── validation.py
│   ├── reconciliation.py
│   └── financial_analysis.py
│
├── CUSTOMER_HANDOVER.md
├── requirements.txt
└── README.md
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/officialsnehankitadey-byte/SwiftShip-Reconciliation.git
cd SwiftShip-Reconciliation
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Generate the sample datasets**

```bash
python src/generate_data.py
```

**5. Run the reconciliation pipeline**

```bash
python src/ingestion.py
python src/reconciliation.py
python src/financial_analysis.py
```

**6. Launch the dashboard**

```bash
streamlit run dashboard/app.py
```

## Sample Results

The current synthetic dataset produces:

| Metric | Result |
|---|---:|
| ERP Orders | 60 |
| Valid Tracking Events | 223 |
| Invoices | 61 |
| Quarantined Records | 1 |
| Detected Exceptions | 74 |
| Financial Exposure | $4,894.71 |

The sample financial exposure is calculated from the generated test data and illustrative business-rule assumptions. It is not a verified real-world loss or guaranteed monthly saving.


## Business Value

The platform helps operations teams prioritise shipment exceptions, investigate billing discrepancies, improve carrier accountability and reduce manual reconciliation effort.

## Documentation

See [CUSTOMER_HANDOVER.md](CUSTOMER_HANDOVER.md) for the operational diagnosis, recommendations, implementation roadmap and runbook.

- [Top 3 Root Cause Analysis](reports/root_cause_analysis.md)
- [Customer Communication Templates](reports/customer_emails.md)
- [Financial Impact by Carrier](reports/impact_by_carrier.csv)
- [Financial Impact by Exception Type](reports/impact_by_exception_type.csv)
- [Top 3 Priority Fixes](reports/top_3_fixes.csv)

---

**Project:** SwiftShip Logistics — Shipment & Billing Reconciliation  
**Repository:** [GitHub](https://github.com/officialsnehankitadey-byte/SwiftShip-Reconciliation)  
**Dashboard:** [Streamlit Live App](https://swiftship-reconciliation-ai.streamlit.app/)

**Demo Video:** [Watch SwiftShip Reconciliation Walkthrough](https://drive.google.com/file/d/1GWTO3SqIGK4iYdX30Y53HbVQYkiMkeFR/view?usp=sharing)