import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

def analyze_financial_impact(exceptions):

    print("\nFinancial Analysis Started...")

    # Total financial impact by exception type
    impact_by_type = (
        exceptions.groupby("exception_type")["financial_impact"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nFinancial Impact by Exception Type:")
    print(impact_by_type)

    # Total financial impact by carrier
    impact_by_carrier = (
        exceptions.groupby("carrier")["financial_impact"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nFinancial Impact by Carrier:")
    print(impact_by_carrier)

    # Top 3 exceptions by financial impact
    top_fixes = exceptions.sort_values(
        by="financial_impact",
        ascending=False
    ).head(3)

    print("\nTop 3 Fixes by Financial Impact:")
    print(
        top_fixes[
            ["exception_type", "order_id", "carrier", "financial_impact", "description"]
        ].to_string(index=False)
    )

        # Save financial analysis reports
    REPORT_DIR = PROJECT_DIR / "reports"
    REPORT_DIR.mkdir(exist_ok=True)

    impact_by_type.to_csv(
        REPORT_DIR / "impact_by_exception_type.csv"
    )

    impact_by_carrier.to_csv(
        REPORT_DIR / "impact_by_carrier.csv"
    )

    top_fixes.to_csv(
        REPORT_DIR / "top_3_fixes.csv",
        index=False
    )

    print("\nFinancial analysis reports saved successfully!")

if __name__ == "__main__":

    exceptions = pd.read_csv(
        PROJECT_DIR / "data" / "exceptions.csv"
    )

    analyze_financial_impact(exceptions)