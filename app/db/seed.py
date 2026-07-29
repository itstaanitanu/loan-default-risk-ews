from datetime import date, timedelta

from app.db.database import Base, SessionLocal, engine
from app.db.models import (
    Borrower,
    Loan,
    Repayment,
    RiskAlert,
    Transaction,
)


def seed_database():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Clear existing data
    db.query(RiskAlert).delete()
    db.query(Transaction).delete()
    db.query(Repayment).delete()
    db.query(Loan).delete()
    db.query(Borrower).delete()

    borrowers = [
        {
            "borrower_id": "B101",
            "name": "Rahul Sharma",
            "income": 80000,
            "balance": 120000,
            "utilization": 28,
            "auto_debit": True,
            "loan": 500000,
            "outstanding": 240000,
            "emi": 15000,
            "interest": 10.5,
            "dpd": 0,
            "status": "PAID",
        },
        {
            "borrower_id": "B102",
            "name": "Priya Singh",
            "income": 55000,
            "balance": 18000,
            "utilization": 82,
            "auto_debit": False,
            "loan": 350000,
            "outstanding": 310000,
            "emi": 11000,
            "interest": 12,
            "dpd": 8,
            "status": "PARTIAL",
        },
        {
            "borrower_id": "B103",
            "name": "Amit Verma",
            "income": 35000,
            "balance": 5000,
            "utilization": 95,
            "auto_debit": False,
            "loan": 700000,
            "outstanding": 650000,
            "emi": 22000,
            "interest": 13,
            "dpd": 18,
            "status": "MISSED",
        },
        {
            "borrower_id": "B104",
            "name": "Sneha Kapoor",
            "income": 95000,
            "balance": 150000,
            "utilization": 35,
            "auto_debit": True,
            "loan": 450000,
            "outstanding": 180000,
            "emi": 12000,
            "interest": 10,
            "dpd": 0,
            "status": "PAID",
        },
    ]

    for item in borrowers:

        borrower = Borrower(
            borrower_id=item["borrower_id"],
            full_name=item["name"],
            monthly_income=item["income"],
            current_balance=item["balance"],
            credit_utilization=item["utilization"],
            auto_debit_enabled=item["auto_debit"],
        )

        db.add(borrower)
        db.flush()

        loan = Loan(
            borrower_id=borrower.id,
            loan_amount=item["loan"],
            outstanding_balance=item["outstanding"],
            emi_amount=item["emi"],
            due_day=5,
            interest_rate=item["interest"],
        )

        db.add(loan)
        db.flush()

        repayment = Repayment(
            loan_id=loan.id,
            due_date=date.today() - timedelta(days=30),
            payment_date=None if item["status"] == "MISSED" else date.today(),
            amount_paid=0 if item["status"] == "MISSED" else item["emi"],
            days_past_due=item["dpd"],
            payment_status=item["status"],
        )

        db.add(repayment)

        salary = Transaction(
            borrower_id=borrower.id,
            transaction_type="SALARY",
            amount=item["income"],
            transaction_date=date.today() - timedelta(days=10),
            status="SUCCESS",
        )

        db.add(salary)

        auto_debit = Transaction(
            borrower_id=borrower.id,
            transaction_type="AUTO_DEBIT",
            amount=item["emi"],
            transaction_date=date.today() - timedelta(days=5),
            status="SUCCESS" if item["auto_debit"] else "FAILED",
        )

        db.add(auto_debit)

    db.commit()
    db.close()

    print("Database seeded successfully!")


if __name__ == "__main__":
    seed_database()