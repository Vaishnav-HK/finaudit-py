from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List
from .transaction import TransactionResponse
from .audit_log import AuditLogResponse

class PortfolioBase(BaseModel):
    client_name: str
    risk_tolerance: str

class PortfolioCreate(PortfolioBase):
    pass

class PortfolioResponse(PortfolioBase):
    id: int
    created_at: datetime
    transactions: List[TransactionResponse] = []
    audit_logs: List[AuditLogResponse] = []

    model_config = ConfigDict(from_attributes=True)
