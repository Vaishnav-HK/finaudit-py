from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.models.audit_log import AuditLog
from app.schemas.portfolio import PortfolioCreate, PortfolioResponse
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.schemas.audit_log import AuditLogResponse
from app.schemas.risk import AuditResult
from app.services.risk_engine import RiskEvaluator
from app.services.genai_summary import ComplianceSummarizer
import json

router = APIRouter()

@router.post("/", response_model=PortfolioResponse, status_code=status.HTTP_201_CREATED)
def create_portfolio(portfolio: PortfolioCreate, db: Session = Depends(get_db)):
    db_portfolio = Portfolio(**portfolio.model_dump())
    db.add(db_portfolio)
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio

@router.post("/{id}/transactions/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(id: int, transaction: TransactionCreate, db: Session = Depends(get_db)):
    if transaction.portfolio_id != id:
        raise HTTPException(status_code=400, detail="Path ID does not match transaction portfolio_id")
    
    portfolio = db.query(Portfolio).filter(Portfolio.id == id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
        
    db_transaction = Transaction(**transaction.model_dump())
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@router.post("/{id}/audit/", response_model=AuditLogResponse, status_code=status.HTTP_201_CREATED)
def run_audit(id: int, db: Session = Depends(get_db)):
    portfolio = db.query(Portfolio).filter(Portfolio.id == id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
        
    transactions = db.query(Transaction).filter(Transaction.portfolio_id == id).all()
    
    # Run Risk Engine
    evaluator = RiskEvaluator()
    audit_result = evaluator.evaluate(portfolio, transactions)
    
    # Generate Summary
    summarizer = ComplianceSummarizer()
    summary = summarizer.summarize_audit(audit_result)
    
    # Determine severity
    severity = "low"
    if any(flag.severity == "high" for flag in audit_result.flags):
        severity = "high"
    elif any(flag.severity == "medium" for flag in audit_result.flags):
        severity = "medium"
        
    # Create details string
    details = json.dumps({
        "summary": summary,
        "flags": [flag.model_dump() for flag in audit_result.flags]
    })
    
    # Save AuditLog
    audit_log = AuditLog(
        portfolio_id=id,
        compliance_flag=not audit_result.is_compliant,
        severity=severity,
        details=details
    )
    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)
    
    return audit_log

@router.get("/{id}/history/", response_model=list[AuditLogResponse])
def get_audit_history(id: int, db: Session = Depends(get_db)):
    portfolio = db.query(Portfolio).filter(Portfolio.id == id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
        
    logs = db.query(AuditLog).filter(AuditLog.portfolio_id == id).all()
    return logs
