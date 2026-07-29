from pydantic import BaseModel, ConfigDict
from datetime import datetime

class AuditLogBase(BaseModel):
    compliance_flag: bool
    severity: str
    details: str

class AuditLogCreate(AuditLogBase):
    portfolio_id: int

class AuditLogResponse(AuditLogBase):
    id: int
    portfolio_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
