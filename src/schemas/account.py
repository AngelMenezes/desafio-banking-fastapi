from pydantic import BaseModel, Field, PositiveInt


class AccountIn(BaseModel):
    """Schema for creating a new account."""

    user_id: PositiveInt = Field(..., description="User ID associated with this account", example=1)
    balance: float = Field(default=0.0, ge=0.0, description="Initial account balance", example=1000.0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"user_id": 1, "balance": 0.0},
                {"user_id": 42, "balance": 1500.50},
            ]
        }
    }
