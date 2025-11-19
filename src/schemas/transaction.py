from enum import Enum

from pydantic import BaseModel, Field, PositiveFloat, PositiveInt


class TransactionType(str, Enum):
    """Type of banking transaction."""

    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"


class TransactionIn(BaseModel):
    """Schema for creating a new transaction."""

    account_id: PositiveInt = Field(..., description="Account ID for this transaction", example=1)
    type: TransactionType = Field(..., description="Type of transaction (deposit or withdrawal)", example="deposit")
    amount: PositiveFloat = Field(..., description="Transaction amount (must be positive)", example=100.50, gt=0)

    model_config = {
        "use_enum_values": True,
        "json_schema_extra": {
            "examples": [
                {"account_id": 1, "type": "deposit", "amount": 500.00},
                {"account_id": 1, "type": "withdrawal", "amount": 100.00},
            ]
        },
    }
