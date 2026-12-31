# SwiftShip Logistics — Top 3 Root Cause Analysis

## Financial Priority Ranking

The following cases are ranked using the financial impact calculated by the reconciliation pipeline.

### 1. ORD060 — Cancelled Shipment Billed by FedEx

**Financial impact: $231.32**

- Order ID: ORD060
- Carrier: FedEx
- Customer tier: Enterprise
- ERP status: Cancelled
- Invoice ID: INV060
- Invoice date: 30 December 2026
- Contracted amount recorded in invoice: $156.32
- Amount invoiced: $231.32
- Difference above recorded contracted amount: $75.00

**Root cause:**

The ERP identifies ORD060 as a cancelled shipment, but FedEx still issued invoice INV060 for $231.32. The invoice exceeds its recorded contracted amount of $156.32 by $75.00. Because the shipment was cancelled, the reconciliation pipeline flags the full invoice amount of $231.32 for review rather than treating only the $75.00 difference as the exposure.

**Recommended action:** Dispute the full invoice with FedEx and request cancellation evidence and billing justification.

### 2. ORD999 — Invoice and Tracking Records Without an ERP Order

**Financial impact: $138.39**

- Order ID: ORD999
- Carrier: BlueDart
- Invoice ID: INV_ORPHAN001
- Invoice date: 30 December 2026
- Invoice contracted amount field: $138.39
- Amount invoiced: $138.39
- Tracking event: EVT_ORPHAN001
- Tracking timestamp: 25 December 2026, 00:00
- Tracking status: Out for Delivery

**Root cause:**

BlueDart supplied both a tracking event and an invoice referencing ORD999, but the ERP contains no matching order. Although the invoice's contracted amount field and invoiced amount both show $138.39, the amount cannot be independently verified against an ERP order because that order is missing.

**Recommended action:** Request the original order reference and shipment documentation from BlueDart. Keep the $138.39 invoice under review until the reference is verified.

### 3. ORD004 — Enterprise Shipment Overdue and Not Delivered

**Financial impact: $100.00**

- Order ID: ORD004
- Carrier: BlueDart
- Customer tier: Enterprise
- Promised delivery date: 24 December 2026
- Latest tracking event: EVT0044
- Latest tracking timestamp: 30 December 2026, 00:00
- Latest tracking status: In Transit
- Invoice ID: INV004
- Invoice date: 30 December 2026
- Contracted amount: $82.30
- Amount invoiced: $82.30

**Root cause:**

ORD004 was promised for delivery by 24 December 2026. However, its latest tracking event, EVT0044, still showed In Transit on 30 December 2026 at 00:00. The shipment was overdue and had not been marked delivered. Its invoice matches the contracted amount, so the identified exposure comes from the Enterprise SLA breach assumption rather than a billing overcharge.

**Recommended action:** Escalate the shipment with BlueDart, obtain a confirmed delivery status and review the applicable Enterprise SLA penalty.

---

## Important Financial Assumptions

- The $100 Enterprise SLA penalty is an illustrative rule used in this assignment because actual carrier penalty contracts were not provided.
- ORD060's $231.32 is the full cancelled-shipment invoice exposure flagged by the pipeline.
- ORD999's $138.39 is an unmatched invoice exposure, not a confirmed financial loss.
- The combined $469.71 represents the top three ranked exception impacts in the generated dataset, not guaranteed recovered savings.