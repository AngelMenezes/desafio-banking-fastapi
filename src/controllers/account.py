"""Account controller endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from src.schemas.account import AccountIn
from src.security import login_required
from src.services.account import AccountService
from src.services.transaction import TransactionService
from src.views.account import AccountOut, TransactionOut

router = APIRouter(prefix="/accounts", dependencies=[Depends(login_required)])

account_service = AccountService()
tx_service = TransactionService()


@router.get(
    "/",
    response_model=list[AccountOut],
    summary="List all accounts",
    description="Retrieve a paginated list of all bank accounts in the system.",
    response_description="List of accounts with their details",
)
async def read_accounts(
    limit: Annotated[int, Query(description="Maximum number of accounts to return", ge=1, le=100)] = 10,
    skip: Annotated[int, Query(description="Number of accounts to skip for pagination", ge=0)] = 0,
):
    """
    List all accounts with pagination support.

    - **limit**: Maximum number of accounts to return (1-100)
    - **skip**: Number of accounts to skip (offset for pagination)
    """
    return await account_service.read_all(limit=limit, skip=skip)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=AccountOut,
    summary="Create new account",
    description="Create a new bank account for a user with an initial balance.",
    response_description="The created account with generated ID",
)
async def create_account(account: AccountIn):
    """
    Create a new bank account.

    - **user_id**: ID of the user who owns this account (must be positive)
    - **balance**: Initial account balance (default: 0.0, must be non-negative)

    Returns the created account with its generated ID and timestamp.
    """
    return await account_service.create(account)


@router.get(
    "/{id}/transactions",
    response_model=list[TransactionOut],
    summary="Get account transactions",
    description="Retrieve transaction history (statement) for a specific account.",
    response_description="List of transactions for the account",
)
async def read_account_transactions(
    id: int,
    limit: Annotated[int, Query(description="Maximum number of transactions to return", ge=1, le=100)] = 10,
    skip: Annotated[int, Query(description="Number of transactions to skip for pagination", ge=0)] = 0,
):
    """
    Get transaction history for an account.

    - **id**: Account ID (path parameter)
    - **limit**: Maximum number of transactions to return (1-100)
    - **skip**: Number of transactions to skip (offset for pagination)

    Returns a list of all transactions (deposits and withdrawals) for the specified account.
    """
    return await tx_service.read_all(account_id=id, limit=limit, skip=skip)
