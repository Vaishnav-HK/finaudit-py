from pydantic import BaseModel
from typing import List, Optional

class RiskFlag(BaseModel):
    rule: str
    severity: str
    details: str
    transaction_id: Optional[int] = None

class AuditResult(BaseModel):
    portfolio_id: int
    total_value: float
    flags: List[RiskFlag]
    is_compliant: bool
