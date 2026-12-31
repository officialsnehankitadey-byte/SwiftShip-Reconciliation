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

### 1. BlueDart — ORD004: Overdue shipment
ERP records show that ORD004, an Enterprise shipment handled by BlueDart, had a promised delivery date of 24 December 2026. Its latest tracking event (EVT0044) was recorded on 30 December 2026 at 00:00 with the status "In Transit". No Delivered event was found in the supplied tracking records.

This indicates that the shipment remained overdue without confirmed delivery. Under the illustrative Enterprise SLA penalty assumption of $100, this represents $100 in potential SLA exposure.
Invoice INV004 also confirms that the invoiced amount ($82.30) matches the contracted amount ($82.30), so no billing overcharge was identified for this order.

### 2. DHL — ORD005: Late delivery and billing overcharge
ORD005, an Enterprise shipment handled by DHL, had a promised delivery date of 28 December 2026. Tracking event EVT0054 confirms delivery on 30 December 2026 at 00:00, two calendar days late.

The invoice INV005 also shows a billing discrepancy:
- Contracted amount: $101.59
- Invoiced amount: $176.59
- Difference: $75.00

This indicates both a delivery SLA breach and a potential billing overcharge. The combined identified exposure for this shipment is $175.00 under the illustrative SLA penalty assumption.

### 3. FedEx — ORD008: Overdue shipment
ORD008, an Enterprise shipment handled by FedEx, had a promised delivery date of 26 December 2026. Its latest tracking event (EVT0084) was recorded on 30 December 2026 at 00:00 with the status "In Transit". No Delivered event was found in the supplied tracking records.

This indicates an overdue shipment without confirmed delivery. Under the illustrative Enterprise SLA penalty assumption of $100, this represents $100 in potential SLA exposure.
Invoice INV008 confirms that the invoiced amount ($107.02) matches the contracted amount ($107.02), so no billing overcharge was identified for this order.

### Additional finding — Unmatched invoice
Invoice INV_ORPHAN001 from BlueDart references ORD999, which does not exist in the ERP orders dataset. The invoice amount is $138.39. A tracking event (EVT_ORPHAN001) also references ORD999.

This is an orphan-record issue requiring carrier verification. The $138.39 is treated as unmatched invoice exposure, not a confirmed financial loss.

### Additional finding — Cancelled shipment billed

ERP records identify ORD060, handled by FedEx, as a cancelled shipment. However, invoice INV060 shows that the carrier billed $231.32 against this cancelled order.

The full invoiced amount of $231.32 is flagged as potential billing exposure and requires verification with FedEx before payment or recovery action.

### Additional finding — Contradictory tracking status

For ORD002, handled by BlueDart, tracking event EVT0024 marked the shipment as Delivered on 28 December 2026 at 00:00. However, a later event, EVT_CONFLICT001, recorded the status as In Transit on 28 December 2026 at 01:00.

This contradictory tracking sequence requires carrier verification. It is classified as a data-quality exception with no direct financial impact assigned.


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