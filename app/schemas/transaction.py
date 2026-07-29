from pydantic import BaseModel, ConfigDict
from datetime import datetime

class TransactionBase(BaseModel):
    asset_symbol: str
    amount: float
    transaction_type: str

class TransactionCreate(TransactionBase):
    portfolio_id: int

class TransactionResponse(TransactionBase):
    id: int
    portfolio_id: int
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
