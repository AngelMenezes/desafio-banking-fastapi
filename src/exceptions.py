class AccountNotFoundError(Exception):
    """Raised when an account is not found in the database."""

    def __init__(self, account_id: int | None = None):
        self.account_id = account_id
        message = f"Account {account_id} not found" if account_id else "Account not found"
        super().__init__(message)


class BusinessError(Exception):
    """Raised when a business rule validation fails."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class InsufficientBalanceError(BusinessError):
    """Raised when an account has insufficient balance for a withdrawal."""

    def __init__(self, account_id: int, available_balance: float, requested_amount: float):
        self.account_id = account_id
        self.available_balance = available_balance
        self.requested_amount = requested_amount
        message = (
            f"Insufficient balance in account {account_id}. "
            f"Available: {available_balance:.2f}, Requested: {requested_amount:.2f}"
        )
        super().__init__(message)
