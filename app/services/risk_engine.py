from typing import List
from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.schemas.risk import AuditResult, RiskFlag

class RiskEvaluator:
    """
    Evaluates compliance risk flags for a given portfolio and its transactions.
    """
    def evaluate(self, portfolio: Portfolio, transactions: List[Transaction]) -> AuditResult:
        flags = []
        holdings = {}
        
        # Calculate holdings and total value based on buys and sells
        for t in transactions:
            if t.asset_symbol not in holdings:
                holdings[t.asset_symbol] = 0.0
                
            tx_type = t.transaction_type.lower() if t.transaction_type else ""
            if tx_type == "buy":
                holdings[t.asset_symbol] += t.amount
            elif tx_type == "sell":
                holdings[t.asset_symbol] -= t.amount

            # Rule: Flag sudden large volume transactions (> $100,000)
            if t.amount > 100000:
                flags.append(
                    RiskFlag(
                        rule="LARGE_VOLUME",
                        severity="high",
                        details=f"Transaction volume ${t.amount:,.2f} exceeds $100,000 threshold.",
                        transaction_id=t.id
                    )
                )
                
        total_value = sum(holdings.values())
        
        # Rule: Flag high-concentration assets (> 30% of portfolio)
        if total_value > 0:
            for symbol, amount in holdings.items():
                concentration = amount / total_value
                if concentration > 0.30:
                    flags.append(
                        RiskFlag(
                            rule="HIGH_CONCENTRATION",
                            severity="medium",
                            details=f"Asset {symbol} concentration ({concentration*100:.2f}%) exceeds 30% threshold."
                        )
                    )

        return AuditResult(
            portfolio_id=portfolio.id,
            total_value=total_value,
            flags=flags,
            is_compliant=len(flags) == 0
        )
