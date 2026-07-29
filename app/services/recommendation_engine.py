class RecommendationEngine:
    """
    Maps borrower risk category to recommended business action.
    """

    def get_recommendation(self, risk_category: str) -> dict:

        recommendations = {

            "Low": {
                "severity": "Low",
                "action": "No immediate action required. Continue monitoring."
            },

            "Watchlist": {
                "severity": "Medium",
                "action": "Send soft payment reminder and monitor repayment behaviour."
            },

            "High Risk": {
                "severity": "High",
                "action": "Initiate proactive borrower call and offer payment assistance."
            },

            "Critical": {
                "severity": "Critical",
                "action": (
                    "Immediate collections review required. "
                    "Evaluate repayment plan or restructuring options."
                )
            }
        }

        return recommendations.get(
            risk_category,
            {
                "severity": "Unknown",
                "action": "Manual analyst review required."
            }
        )