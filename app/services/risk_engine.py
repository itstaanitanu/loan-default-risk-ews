from typing import Dict, List


class RiskEngine:
    """
    Rule-based borrower risk scoring engine.

    Score range:
    0 - 100

    Categories:
    0-25     Low
    26-50    Watchlist
    51-75    High Risk
    76-100   Critical
    """

    def calculate_risk(self, borrower, loan, repayments, transactions) -> Dict:

        score = 0
        reasons: List[str] = []

        # -----------------------------
        # 1. Days Past Due Analysis
        # -----------------------------

        max_dpd = max(
            [rep.days_past_due for rep in repayments],
            default=0
        )

        if max_dpd >= 15:
            score += 40
            reasons.append(
                f"{max_dpd} days past due"
            )

        elif max_dpd >= 5:
            score += 20
            reasons.append(
                f"{max_dpd} days payment delay"
            )


        # -----------------------------
        # 2. Failed Auto Debit
        # -----------------------------

        failed_auto_debits = [
            txn for txn in transactions
            if txn.transaction_type == "AUTO_DEBIT"
            and txn.status == "FAILED"
        ]

        if failed_auto_debits:

            score += 20

            reasons.append(
                "Failed auto debit attempts detected"
            )


        # -----------------------------
        # 3. Credit Utilization
        # -----------------------------

        utilization = borrower.credit_utilization

        if utilization >= 90:

            score += 20

            reasons.append(
                f"High credit utilization ({utilization}%)"
            )

        elif utilization >= 70:

            score += 10

            reasons.append(
                f"Rising credit utilization ({utilization}%)"
            )


        # -----------------------------
        # 4. Missed Payments
        # -----------------------------

        missed_payments = [
            rep for rep in repayments
            if rep.payment_status == "MISSED"
        ]

        if len(missed_payments) >= 2:

            score += 20

            reasons.append(
                "Multiple missed EMI payments"
            )

        elif len(missed_payments) == 1:

            score += 10

            reasons.append(
                "Missed EMI payment"
            )


        # -----------------------------
        # Limit score
        # -----------------------------

        score = min(score, 100)


        # -----------------------------
        # Risk Category
        # -----------------------------

        if score <= 25:
            category = "Low"

        elif score <= 50:
            category = "Watchlist"

        elif score <= 75:
            category = "High Risk"

        else:
            category = "Critical"


        return {
            "risk_score": score,
            "risk_category": category,
            "reasons": reasons
        }