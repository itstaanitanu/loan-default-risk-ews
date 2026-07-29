from datetime import datetime, date

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.db.database import Base


class Borrower(Base):
    __tablename__ = "borrowers"

    id = Column(Integer, primary_key=True, index=True)
    borrower_id = Column(String(20), unique=True, nullable=False, index=True)
    full_name = Column(String(100), nullable=False)

    monthly_income = Column(Float, nullable=False)
    current_balance = Column(Float, nullable=False)

    credit_utilization = Column(Float, nullable=False)

    auto_debit_enabled = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    loan = relationship(
        "Loan",
        back_populates="borrower",
        uselist=False,
        cascade="all, delete-orphan",
    )

    transactions = relationship(
        "Transaction",
        back_populates="borrower",
        cascade="all, delete-orphan",
    )

    alerts = relationship(
        "RiskAlert",
        back_populates="borrower",
        cascade="all, delete-orphan",
    )


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)

    borrower_id = Column(
        Integer,
        ForeignKey("borrowers.id"),
        nullable=False,
    )

    loan_amount = Column(Float, nullable=False)

    outstanding_balance = Column(Float, nullable=False)

    emi_amount = Column(Float, nullable=False)

    due_day = Column(Integer, nullable=False)

    interest_rate = Column(Float, nullable=False)

    borrower = relationship(
        "Borrower",
        back_populates="loan",
    )

    repayments = relationship(
        "Repayment",
        back_populates="loan",
        cascade="all, delete-orphan",
    )


class Repayment(Base):
    __tablename__ = "repayments"

    id = Column(Integer, primary_key=True, index=True)

    loan_id = Column(
        Integer,
        ForeignKey("loans.id"),
        nullable=False,
    )

    due_date = Column(Date, nullable=False)

    payment_date = Column(Date)

    amount_paid = Column(Float, default=0)

    days_past_due = Column(Integer, default=0)

    payment_status = Column(String(30), nullable=False)

    loan = relationship(
        "Loan",
        back_populates="repayments",
    )


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    borrower_id = Column(
        Integer,
        ForeignKey("borrowers.id"),
        nullable=False,
    )

    transaction_type = Column(String(30), nullable=False)

    amount = Column(Float, nullable=False)

    transaction_date = Column(Date, default=date.today)

    status = Column(String(20), nullable=False)

    borrower = relationship(
        "Borrower",
        back_populates="transactions",
    )


class RiskAlert(Base):
    __tablename__ = "risk_alerts"

    id = Column(Integer, primary_key=True, index=True)

    borrower_id = Column(
        Integer,
        ForeignKey("borrowers.id"),
        nullable=False,
    )

    risk_score = Column(Integer, nullable=False)

    risk_category = Column(String(30), nullable=False)

    reasons = Column(Text, nullable=False)

    recommendation = Column(Text, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    borrower = relationship(
        "Borrower",
        back_populates="alerts",
    )