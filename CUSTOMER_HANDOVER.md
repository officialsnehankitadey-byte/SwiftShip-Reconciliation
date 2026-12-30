# SwiftShip Logistics — Customer Handover

## 1. Executive Summary

The reconciliation system analysed 60 ERP orders, 226 valid tracking events and 61 invoices. It identified 74 exceptions with a total financial exposure of **$4,838.39**.

The analysis highlights three major areas requiring operational attention: SLA failures, billing discrepancies and unmatched records.

## 2. Key Findings

### Financial exposure by exception type

| Exception type | Exceptions | Financial impact |
|---|---:|---:|
| SLA Breach | 45 | $3,800.00 |
| Billing Overcharge | 12 | $900.00 |
| Orphan / Conflict | 2 | $138.39 |
| Stalled Shipment | 15 | $0.00 |
| **Total** | **74** | **$4,838.39** |

### Financial exposure by carrier

| Carrier | Financial impact |
|---|---:|
| BlueDart | $2,188.39 |
| FedEx | $1,625.00 |
| DHL | $1,025.00 |

BlueDart currently has the highest identified financial exposure.

## 3. Root Cause Diagnosis

### Finding 1: SLA delivery failures

SLA breaches account for $3,800 in identified exposure across 45 exceptions.

Examples:
- ORD004 — BlueDart: Overdue and not delivered; $100.
- ORD005 — DHL: Delivered after promised date; $100.
- ORD008 — FedEx: Overdue and not delivered; $100.

Recommended action: Review carrier performance, delivery commitments and escalation procedures, with separate monitoring for Enterprise and Standard customers.

### Finding 2: Billing discrepancies

Twelve billing overcharges account for $900 in identified exposure.

Recommended action: Automate invoice validation against contracted shipping rates before payment approval.

### Finding 3: Unmatched records

Two orphan/conflict exceptions account for $138.39 in identified exposure.

The unmatched invoice INV_ORPHAN001 references ORD999, which does not exist in the ERP order dataset.

Recommended action: Introduce mandatory order-ID validation and quarantine unmatched records for investigation.

## 4. Monthly Savings Opportunity

The current simulated dataset identifies $4,838.39 in financial exposure.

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