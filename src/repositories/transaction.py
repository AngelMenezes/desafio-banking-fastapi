"""Repository for transaction-related database operations."""

from databases.interfaces import Record

from src.database import database
from src.models.transaction import TransactionType, transactions


class TransactionRepository:
    """Handles all database operations for transactions."""

    async def find_all(self, account_id: int, limit: int, offset: int = 0) -> list[Record]:
        """
        Retrieve all transactions for a specific account with pagination.

        Args:
            account_id: The account ID to filter transactions
            limit: Maximum number of transactions to retrieve
            offset: Number of transactions to skip

        Returns:
            List of transaction records
        """
        query = transactions.select().where(transactions.c.account_id == account_id).limit(limit).offset(offset)
        return await database.fetch_all(query)

    async def find_by_id(self, transaction_id: int) -> Record | None:
        """
        Find a transaction by its ID.

        Args:
            transaction_id: The transaction ID to search for

        Returns:
            Transaction record if found, None otherwise
        """
        query = transactions.select().where(transactions.c.id == transaction_id)
        return await database.fetch_one(query)

    async def create(self, account_id: int, transaction_type: TransactionType, amount: float) -> int:
        """
        Create a new transaction.

        Args:
            account_id: The account ID for the transaction
            transaction_type: Type of transaction (DEPOSIT or WITHDRAWAL)
            amount: Transaction amount

        Returns:
            The ID of the created transaction
        """
        command = transactions.insert().values(
            account_id=account_id,
            type=transaction_type,
            amount=amount,
        )
        return await database.execute(command)
