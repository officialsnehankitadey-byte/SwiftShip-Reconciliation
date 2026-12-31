# SwiftShip Logistics — Customer Handover

## 1. Executive Summary

The reconciliation system analysed 60 ERP orders, 223 valid tracking events and 61 invoices. It identified 74 exceptions with a total financial exposure of **$4,894.71**.

The analysis highlights three major areas requiring operational attention: SLA failures, billing discrepancies and unmatched records.

## 2. Key Findings

### Financial exposure by exception type

| Exception type | Exceptions | Financial impact |
|---|---:|---:|
| SLA Breach | 44 | $3,700.00 |
| Billing Overcharge | 12 | $1,056.32 |
| Orphan / Conflict | 3 | $138.39 |
| Stalled Shipment | 15 | $0.00 |
| **Total** | **74** | **$4,894.71** |

### Financial exposure by carrier

| Carrier | Financial impact |
|---|---:|
| BlueDart | $2,188.39 |
| FedEx | $1,681.32 |
| DHL | $1,025.00 |

BlueDart currently has the highest identified financial exposure.

## 3. Root Cause Diagnosis

The following three cases are ranked by their identified financial exposure.

### 1. FedEx — ORD060: Cancelled shipment billed

**Financial exposure: $231.32**

ERP records identify ORD060 as a cancelled shipment handled by FedEx. However, invoice INV060, dated 30 December 2026, shows an invoiced amount of $231.32.

- Contracted amount recorded: $156.32
- Amount invoiced: $231.32
- Difference: $75.00

The carrier has billed for an order marked as cancelled in the ERP. The reconciliation pipeline flags the full invoice amount of $231.32 for review because the shipment was cancelled.

**Recommended action:** Dispute the full invoice with FedEx and request shipment and cancellation evidence before approving payment.

### 2. BlueDart — ORD999: Unmatched invoice and tracking records

**Financial exposure: $138.39**

BlueDart supplied invoice INV_ORPHAN001 and tracking event EVT_ORPHAN001, both referencing ORD999. However, no matching order exists in the ERP dataset.

- Invoice date: 30 December 2026
- Invoice amount: $138.39
- Tracking timestamp: 25 December 2026, 00:00
- Tracking status: Out for Delivery

Although the invoice's contracted amount field also shows $138.39, it cannot be independently verified against an ERP order because the order reference is missing.

**Recommended action:** Request the original order reference and supporting shipment documentation from BlueDart. Keep the $138.39 invoice under review until verified.

### 3. BlueDart — ORD004: Enterprise shipment overdue

**Financial exposure: $100.00**

ORD004 is an Enterprise shipment handled by BlueDart, with a promised delivery date of 24 December 2026.

- Latest tracking event: EVT0044
- Latest tracking timestamp: 30 December 2026, 00:00
- Latest tracking status: In Transit
- Invoice: INV004
- Contracted amount: $82.30
- Invoiced amount: $82.30

The latest tracking record shows that the shipment remained in transit after its promised delivery date. No Delivered event was found in the supplied tracking records.

The invoice matches the contracted amount, so no billing overcharge was identified. The $100.00 exposure comes from the illustrative Enterprise SLA penalty assumption.

**Recommended action:** Escalate the shipment with BlueDart, confirm its delivery status and review the applicable Enterprise SLA penalty.

### Financial Assumptions

- The $100 Enterprise SLA penalty is an illustrative assumption because actual carrier penalty contracts were not provided.
- ORD060's $231.32 is the full cancelled-shipment invoice amount flagged for review.
- ORD999's $138.39 is an unmatched invoice exposure, not a confirmed financial loss.
- The combined $469.71 represents the identified exposure of these three highest-ranked cases, not guaranteed recoveries or savings.



## 4. Monthly Savings Opportunity

The current simulated dataset identifies **$4,894.71** in financial exposure.

This is a preliminary exposure estimate, not confirmed monthly savings. Actual recoveries and avoided penalties must be validated against historical invoices, carrier contracts and operational records.

The priority is to reduce SLA failures, recover verified overcharges and prevent unmatched invoices from being paid.

## 5. Implementation Roadmap

### Day 1

- Review the highest-value exceptions.
- Validate SLA breaches against carrier delivery evidence.
- Hold disputed invoices for manual verification.
- Investigate unmatched ERP and invoice records.

### Next 30 Days

**Week 1:** Establish daily reconciliation and exception monitoring.

**Week 2:** Integrate ERP order and customer contract data.

**Week 3:** Improve carrier webhook monitoring and automated billing validation.

**Week 4:** Review carrier performance, measure recovery and refine escalation rules.

## 6. SwiftShip IT Requirements

The following access and information will be required during Weeks 2–4:

- Read access to ERP order and customer-tier data.
- Carrier tracking API or webhook documentation.
- Current carrier contracts and SLA definitions.
- Invoice ledger access and billing reference mappings.
- Approved authentication credentials and test environment.
- A designated IT contact for integration support.

## 7. Operational Runbook

### If a carrier feed goes down

1. Detect missing tracking updates.
2. Record the feed outage and affected shipments.
3. Notify the carrier integration contact.
4. Avoid treating missing data as confirmed delivery.
5. Resume ingestion after feed recovery.
6. Reconcile delayed events and investigate discrepancies.

### If the quarantine backlog increases

1. Review quarantined records and their reasons.
2. Prioritise records affecting billing or active shipments.
3. Correct source data through authorised procedures.
4. Reprocess corrected records.
5. Maintain an audit trail of corrections and replay attempts.

## 8. 30-Day Success KPIs

- Reduce the number of unresolved SLA breaches.
- Reduce verified invoice overcharges.
- Reduce unmatched ERP, tracking and invoice records.
- Maintain a high percentage of successfully processed tracking events.
- Reduce average exception resolution time.
- Track recovered billing disputes and avoided SLA penalties.

## 9. Conclusion

The reconciliation pipeline provides SwiftShip with a centralised view of shipment, billing and data-quality exceptions.

By prioritising SLA failures, automating invoice checks and improving record matching, SwiftShip can reduce avoidable operational losses and improve visibility across its logistics operations.

*Note: All financial figures in this handover come from the simulated assignment dataset and use illustrative penalty assumptions. They should not be interpreted as verified historical losses or guaranteed savings.*