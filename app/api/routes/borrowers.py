from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Borrower
from app.services.risk_engine import RiskEngine
from app.services.recommendation_engine import RecommendationEngine


router = APIRouter(
    prefix="/borrowers",
    tags=["Borrowers"]
)


risk_engine = RiskEngine()
recommendation_engine = RecommendationEngine()


@router.get("/")
def get_all_borrowers(
    db: Session = Depends(get_db)
):

    borrowers = db.query(Borrower).all()

    response = []

    for borrower in borrowers:

        loan = borrower.loan

        risk = risk_engine.calculate_risk(
            borrower,
            loan,
            loan.repayments,
            borrower.transactions
        )

        recommendation = recommendation_engine.get_recommendation(
            risk["risk_category"]
        )

        response.append(
            {
                "borrower_id": borrower.borrower_id,
                "name": borrower.full_name,
                "risk_score": risk["risk_score"],
                "risk_category": risk["risk_category"],
                "recommendation": recommendation["action"]
            }
        )

    return response



@router.get("/{borrower_id}")
def get_borrower_details(
    borrower_id: str,
    db: Session = Depends(get_db)
):

    borrower = (
        db.query(Borrower)
        .filter(
            Borrower.borrower_id == borrower_id
        )
        .first()
    )


    if not borrower:
        raise HTTPException(
            status_code=404,
            detail="Borrower not found"
        )


    loan = borrower.loan


    risk = risk_engine.calculate_risk(
        borrower,
        loan,
        loan.repayments,
        borrower.transactions
    )


    recommendation = recommendation_engine.get_recommendation(
        risk["risk_category"]
    )


    return {

        "borrower": {
            "id": borrower.borrower_id,
            "name": borrower.full_name
        },

        "loan": {
            "loan_amount": loan.loan_amount,
            "outstanding_balance": loan.outstanding_balance,
            "emi": loan.emi_amount
        },

        "risk": risk,

        "recommendation": recommendation

    }