"""Transaction controller endpoints."""

from fastapi import APIRouter, Depends, status

from src.schemas.transaction import TransactionIn
from src.security import login_required
from src.services.transaction import TransactionService
from src.views.transaction import TransactionOut

router = APIRouter(prefix="/transactions", dependencies=[Depends(login_required)])

service = TransactionService()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=TransactionOut,
    summary="Create new transaction",
    description="Create a new banking transaction (deposit or withdrawal) and update the account balance.",
    response_description="The created transaction with generated ID and timestamp",
)
async def create_transaction(transaction: TransactionIn):
    """
    Create a new banking transaction.

    This endpoint handles both deposits and withdrawals:

    **Deposits:**
    - Add funds to the account
    - Amount must be positive

    **Withdrawals:**
    - Deduct funds from the account
    - Amount must be positive
    - Account must have sufficient balance
    - Returns 409 Conflict if insufficient funds

    **Request body:**
    - **account_id**: ID of the account for this transaction
    - **type**: Transaction type ("deposit" or "withdrawal")
    - **amount**: Transaction amount (must be positive)

    **Validations:**
    - Account must exist (returns 404 if not found)
    - Amount must be positive (validated by schema)
    - For withdrawals: balance must be sufficient (returns 409 if insufficient)

    **Response:**
    Returns the created transaction with its ID, timestamp, and updated account balance.
    """
    return await service.create(transaction)
