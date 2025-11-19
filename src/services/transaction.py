"""Service layer for transaction business logic."""

from databases.interfaces import Record

from src.database import database
from src.exceptions import AccountNotFoundError, InsufficientBalanceError
from src.logger import logger
from src.models.transaction import TransactionType
from src.repositories.account import AccountRepository
from src.repositories.transaction import TransactionRepository
from src.schemas.transaction import TransactionIn


class TransactionService:
    """Handles business logic for transaction operations."""

    def __init__(
        self, transaction_repo: TransactionRepository | None = None, account_repo: AccountRepository | None = None
    ):
        """
        Initialize the transaction service.

        Args:
            transaction_repo: Transaction repository instance
            account_repo: Account repository instance
        """
        self.transaction_repo = transaction_repo or TransactionRepository()
        self.account_repo = account_repo or AccountRepository()

    async def read_all(self, account_id: int, limit: int, skip: int = 0) -> list[Record]:
        """
        Retrieve all transactions for an account with pagination.

        Args:
            account_id: The account ID to filter transactions
            limit: Maximum number of transactions to retrieve
            skip: Number of transactions to skip

        Returns:
            List of transaction records
        """
        return await self.transaction_repo.find_all(account_id=account_id, limit=limit, offset=skip)

    @database.transaction()
    async def create(self, transaction: TransactionIn) -> Record:
        """
        Create a new transaction and update account balance.

        This method implements the core business logic:
        - Validates the account exists
        - For withdrawals: validates sufficient balance
        - Calculates new balance
        - Creates transaction record
        - Updates account balance

        Args:
            transaction: Transaction creation data

        Returns:
            The created transaction record

        Raises:
            AccountNotFoundError: If the account doesn't exist
            InsufficientBalanceError: If withdrawal amount exceeds available balance
        """
        logger.info(
            f"Creating {transaction.type} transaction for account {transaction.account_id}, amount: {transaction.amount}"
        )

        # Validate account exists
        account = await self.account_repo.find_by_id(transaction.account_id)
        if not account:
            logger.warning(f"Transaction failed: Account {transaction.account_id} not found")
            raise AccountNotFoundError(account_id=transaction.account_id)

        current_balance = float(account.balance)

        # Calculate new balance based on transaction type
        if transaction.type == TransactionType.WITHDRAWAL:
            new_balance = current_balance - transaction.amount
            if new_balance < 0:
                logger.warning(
                    f"Withdrawal failed: Insufficient balance in account {transaction.account_id}. "
                    f"Available: {current_balance}, Requested: {transaction.amount}"
                )
                raise InsufficientBalanceError(
                    account_id=transaction.account_id,
                    available_balance=current_balance,
                    requested_amount=transaction.amount,
                )
        else:  # DEPOSIT
            new_balance = current_balance + transaction.amount

        # Create transaction record
        transaction_id = await self.transaction_repo.create(
            account_id=transaction.account_id,
            transaction_type=transaction.type,
            amount=transaction.amount,
        )

        # Update account balance
        await self.account_repo.update_balance(transaction.account_id, new_balance)

        logger.info(
            f"Transaction {transaction_id} created successfully. "
            f"Account {transaction.account_id} new balance: {new_balance}"
        )

        # Return the created transaction
        return await self.transaction_repo.find_by_id(transaction_id)
