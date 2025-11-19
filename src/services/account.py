"""Service layer for account business logic."""

from databases.interfaces import Record

from src.repositories.account import AccountRepository
from src.schemas.account import AccountIn


class AccountService:
    """Handles business logic for account operations."""

    def __init__(self, repository: AccountRepository | None = None):
        """
        Initialize the account service.

        Args:
            repository: Account repository instance (optional, creates new if not provided)
        """
        self.repository = repository or AccountRepository()

    async def read_all(self, limit: int, skip: int = 0) -> list[Record]:
        """
        Retrieve all accounts with pagination.

        Args:
            limit: Maximum number of accounts to retrieve
            skip: Number of accounts to skip

        Returns:
            List of account records
        """
        return await self.repository.find_all(limit=limit, offset=skip)

    async def create(self, account: AccountIn) -> Record:
        """
        Create a new account.

        Args:
            account: Account creation data

        Returns:
            The created account record
        """
        return await self.repository.create(user_id=account.user_id, balance=account.balance)
