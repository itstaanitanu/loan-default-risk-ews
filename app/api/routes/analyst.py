from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Borrower

from app.schemas.analyst import AnalystQuery

from app.services.risk_engine import RiskEngine
from app.services.recommendation_engine import RecommendationEngine
from app.services.llm_service import LLMService


router = APIRouter(
    prefix="/analyst",
    tags=["Analyst"]
)


risk_engine = RiskEngine()
recommendation_engine = RecommendationEngine()
llm_service = LLMService()


@router.post("/query")
def analyst_query(
    request: AnalystQuery,
    db: Session = Depends(get_db)
):

    borrower = (
        db.query(Borrower)
        .filter(
            Borrower.borrower_id == request.borrower_id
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


    recommendation = (
        recommendation_engine
        .get_recommendation(
            risk["risk_category"]
        )
    )


    context = {

        "borrower_id": borrower.borrower_id,

        "risk_score": risk["risk_score"],

        "risk_category": risk["risk_category"],

        "reasons": risk["reasons"],

        "recommended_action":
            recommendation["action"],

        "analyst_question":
            request.question
    }


    answer = llm_service.generate_explanation(
        context
    )


    return {
        "borrower_id": borrower.borrower_id,
        "question": request.question,
        "answer": answer
    }