from datetime import datetime
from types import SimpleNamespace
from app.services.risk_engine import RiskEvaluator
from app.services.genai_summary import ComplianceSummarizer

# 1. Create mock Portfolio and Transaction objects using SimpleNamespace (or your SQLAlchemy models)
mock_portfolio = SimpleNamespace(
    id=101, 
    client_name="Fidelity Test Client", 
    risk_tolerance="moderate"
)

mock_transactions = [
    SimpleNamespace(
        id=1,
        portfolio_id=101,
        asset_symbol="AAPL",
        amount=150000.0,      # Triggers LARGE_VOLUME flag (> $100k)
        transaction_type="buy", # Lowercase 'buy' to match evaluate() logic
        timestamp=datetime.utcnow()
    ),
    SimpleNamespace(
        id=2,
        portfolio_id=101,
        asset_symbol="AAPL",
        amount=50000.0,       # Pushes AAPL to 100% of portfolio, triggering HIGH_CONCENTRATION (> 30%)
        transaction_type="buy",
        timestamp=datetime.utcnow()
    )
]

def main():
    print("--- 1. Running Risk Evaluator ---")
    evaluator = RiskEvaluator()
    
    # Pass the portfolio object (not portfolio_id)
    audit_result = evaluator.evaluate(portfolio=mock_portfolio, transactions=mock_transactions)
    
    print(f"Portfolio ID: {audit_result.portfolio_id}")
    print(f"Total Value: ${audit_result.total_value:,.2f}")
    print(f"Is Compliant: {audit_result.is_compliant}")
    print(f"Flags Triggered: {len(audit_result.flags)}")
    for flag in audit_result.flags:
        print(f"  - [{flag.severity.upper()}] {flag.rule}: {flag.details}")

    print("\n--- 2. Calling Gemini Compliance Summarizer ---")
    summarizer = ComplianceSummarizer()
    
    # Called synchronously without 'await'
    summary = summarizer.summarize_audit(audit_result)
    
    print("\n--- Executive Summary Output ---")
    print(summary)

if __name__ == "__main__":
    main()