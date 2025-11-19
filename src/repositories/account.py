"""Repository for account-related database operations."""

from databases.interfaces import Record

from src.database import database
from src.models.account import accounts


class AccountRepository:
    """Handles all database operations for accounts."""

    async def find_all(self, limit: int, offset: int = 0) -> list[Record]:
        """
        Retrieve all accounts with pagination.

        Args:
            limit: Maximum number of accounts to retrieve
            offset: Number of accounts to skip

        Returns:
            List of account records
        """
        query = accounts.select().limit(limit).offset(offset)
        return await database.fetch_all(query)

    async def find_by_id(self, account_id: int) -> Record | None:
        """
        Find an account by its ID.

        Args:
            account_id: The account ID to search for

        Returns:
            Account record if found, None otherwise
        """
        query = accounts.select().where(accounts.c.id == account_id)
        return await database.fetch_one(query)

    async def find_by_user_id(self, user_id: int) -> list[Record]:
        """
        Find all accounts for a specific user.

        Args:
            user_id: The user ID to search for

        Returns:
            List of account records for the user
        """
        query = accounts.select().where(accounts.c.user_id == user_id)
        return await database.fetch_all(query)

    async def create(self, user_id: int, balance: float = 0.0) -> Record:
        """
        Create a new account.

        Args:
            user_id: The user ID for the new account
            balance: Initial account balance (default: 0.0)

        Returns:
            The created account record
        """
        command = accounts.insert().values(user_id=user_id, balance=balance)
        account_id = await database.execute(command)

        query = accounts.select().where(accounts.c.id == account_id)
        return await database.fetch_one(query)

    async def update_balance(self, account_id: int, new_balance: float) -> None:
        """
        Update the balance of an account.

        Args:
            account_id: The ID of the account to update
            new_balance: The new balance value
        """
        command = accounts.update().where(accounts.c.id == account_id).values(balance=new_balance)
        await database.execute(command)
