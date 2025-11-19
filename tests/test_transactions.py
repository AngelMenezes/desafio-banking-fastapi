"""
Example unit tests for transaction service.

These tests demonstrate how to test the business logic layer.
To run the tests: pytest tests/
"""

import pytest
from unittest.mock import AsyncMock, MagicMock

from src.exceptions import AccountNotFoundError, InsufficientBalanceError
from src.models.transaction import TransactionType
from src.repositories.account import AccountRepository
from src.repositories.transaction import TransactionRepository
from src.schemas.transaction import TransactionIn
from src.services.transaction import TransactionService


@pytest.fixture
def mock_account_repo():
    """Create a mock account repository."""
    return AsyncMock(spec=AccountRepository)


@pytest.fixture
def mock_transaction_repo():
    """Create a mock transaction repository."""
    return AsyncMock(spec=TransactionRepository)


@pytest.fixture
def transaction_service(mock_account_repo, mock_transaction_repo):
    """Create a transaction service with mocked repositories."""
    return TransactionService(transaction_repo=mock_transaction_repo, account_repo=mock_account_repo)


class TestTransactionService:
    """Test cases for TransactionService."""

    @pytest.mark.asyncio
    async def test_create_deposit_success(self, transaction_service, mock_account_repo, mock_transaction_repo):
        """Test successful deposit transaction."""
        # Arrange
        account_data = MagicMock(id=1, user_id=1, balance=100.0)
        mock_account_repo.find_by_id.return_value = account_data
        mock_transaction_repo.create.return_value = 1
        mock_transaction_repo.find_by_id.return_value = MagicMock(
            id=1, account_id=1, type=TransactionType.DEPOSIT, amount=50.0
        )

        transaction_data = TransactionIn(account_id=1, type=TransactionType.DEPOSIT, amount=50.0)

        # Act
        result = await transaction_service.create(transaction_data)

        # Assert
        assert result.id == 1
        mock_account_repo.update_balance.assert_called_once_with(1, 150.0)

    @pytest.mark.asyncio
    async def test_create_withdrawal_success(self, transaction_service, mock_account_repo, mock_transaction_repo):
        """Test successful withdrawal transaction."""
        # Arrange
        account_data = MagicMock(id=1, user_id=1, balance=100.0)
        mock_account_repo.find_by_id.return_value = account_data
        mock_transaction_repo.create.return_value = 1
        mock_transaction_repo.find_by_id.return_value = MagicMock(
            id=1, account_id=1, type=TransactionType.WITHDRAWAL, amount=50.0
        )

        transaction_data = TransactionIn(account_id=1, type=TransactionType.WITHDRAWAL, amount=50.0)

        # Act
        result = await transaction_service.create(transaction_data)

        # Assert
        assert result.id == 1
        mock_account_repo.update_balance.assert_called_once_with(1, 50.0)

    @pytest.mark.asyncio
    async def test_create_withdrawal_insufficient_balance(
        self, transaction_service, mock_account_repo, mock_transaction_repo
    ):
        """Test withdrawal with insufficient balance raises error."""
        # Arrange
        account_data = MagicMock(id=1, user_id=1, balance=30.0)
        mock_account_repo.find_by_id.return_value = account_data

        transaction_data = TransactionIn(account_id=1, type=TransactionType.WITHDRAWAL, amount=50.0)

        # Act & Assert
        with pytest.raises(InsufficientBalanceError) as exc_info:
            await transaction_service.create(transaction_data)

        assert exc_info.value.account_id == 1
        assert exc_info.value.available_balance == 30.0
        assert exc_info.value.requested_amount == 50.0
        mock_account_repo.update_balance.assert_not_called()

    @pytest.mark.asyncio
    async def test_create_transaction_account_not_found(
        self, transaction_service, mock_account_repo, mock_transaction_repo
    ):
        """Test transaction creation with non-existent account."""
        # Arrange
        mock_account_repo.find_by_id.return_value = None

        transaction_data = TransactionIn(account_id=999, type=TransactionType.DEPOSIT, amount=50.0)

        # Act & Assert
        with pytest.raises(AccountNotFoundError) as exc_info:
            await transaction_service.create(transaction_data)

        assert exc_info.value.account_id == 999
        mock_transaction_repo.create.assert_not_called()
