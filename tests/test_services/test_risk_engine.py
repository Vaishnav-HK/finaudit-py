import pytest
from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.services.risk_engine import RiskEvaluator

def test_risk_evaluator_compliant():
    portfolio = Portfolio(id=1, client_name="Alice", risk_tolerance="medium")
    transactions = [
        Transaction(id=1, portfolio_id=1, asset_symbol="AAPL", amount=20000, transaction_type="buy"),
        Transaction(id=2, portfolio_id=1, asset_symbol="MSFT", amount=20000, transaction_type="buy"),
        Transaction(id=3, portfolio_id=1, asset_symbol="GOOGL", amount=20000, transaction_type="buy"),
        Transaction(id=4, portfolio_id=1, asset_symbol="AMZN", amount=20000, transaction_type="buy"),
    ]
    
    evaluator = RiskEvaluator()
    result = evaluator.evaluate(portfolio, transactions)
    
    assert result.is_compliant is True
    assert len(result.flags) == 0
    assert result.total_value == 80000

def test_risk_evaluator_large_volume():
    portfolio = Portfolio(id=1)
    transactions = [
        # Large volume should trigger the rule
        Transaction(id=1, portfolio_id=1, asset_symbol="TSLA", amount=150000, transaction_type="buy"),
        Transaction(id=2, portfolio_id=1, asset_symbol="AAPL", amount=50000, transaction_type="buy"),
    ]
    
    evaluator = RiskEvaluator()
    result = evaluator.evaluate(portfolio, transactions)
    
    assert result.is_compliant is False
    flags = [f.rule for f in result.flags]
    assert "LARGE_VOLUME" in flags
    # TSLA is 150k out of 200k (75%), so it should also trigger high concentration
    assert "HIGH_CONCENTRATION" in flags

def test_risk_evaluator_high_concentration_only():
    portfolio = Portfolio(id=1)
    transactions = [
        Transaction(id=1, portfolio_id=1, asset_symbol="AAPL", amount=40000, transaction_type="buy"),
        Transaction(id=2, portfolio_id=1, asset_symbol="MSFT", amount=10000, transaction_type="buy"),
    ]
    
    evaluator = RiskEvaluator()
    result = evaluator.evaluate(portfolio, transactions)
    
    assert result.is_compliant is False
    assert len(result.flags) == 1
    assert result.flags[0].rule == "HIGH_CONCENTRATION"
