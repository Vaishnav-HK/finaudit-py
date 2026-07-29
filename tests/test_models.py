import pytest
from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.models.audit_log import AuditLog
from app.schemas.portfolio import PortfolioCreate

def test_create_portfolio(db_session):
    portfolio = Portfolio(client_name="John Doe", risk_tolerance="high")
    db_session.add(portfolio)
    db_session.commit()
    db_session.refresh(portfolio)
    
    assert portfolio.id is not None
    assert portfolio.client_name == "John Doe"
    assert portfolio.risk_tolerance == "high"
    assert portfolio.created_at is not None

def test_portfolio_relationships(db_session):
    portfolio = Portfolio(client_name="Jane Doe", risk_tolerance="low")
    db_session.add(portfolio)
    db_session.commit()
    
    transaction = Transaction(
        portfolio_id=portfolio.id, 
        asset_symbol="AAPL", 
        amount=150.5, 
        transaction_type="buy"
    )
    audit = AuditLog(
        portfolio_id=portfolio.id, 
        compliance_flag=True, 
        severity="medium", 
        details="Suspicious trade volume"
    )
    
    db_session.add(transaction)
    db_session.add(audit)
    db_session.commit()
    
    db_session.refresh(portfolio)
    assert len(portfolio.transactions) == 1
    assert portfolio.transactions[0].asset_symbol == "AAPL"
    
    assert len(portfolio.audit_logs) == 1
    assert portfolio.audit_logs[0].severity == "medium"

def test_pydantic_schema_validation():
    # Valid data
    schema = PortfolioCreate(client_name="Test Client", risk_tolerance="medium")
    assert schema.client_name == "Test Client"
    
    # Invalid data - missing required field
    with pytest.raises(ValueError):
        PortfolioCreate(client_name="Missing Risk Tolerance")
