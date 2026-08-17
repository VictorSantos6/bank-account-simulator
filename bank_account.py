"""Core banking rules for the Bank Account Simulator."""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Final


CENT: Final = Decimal("0.01")
ONE_PERCENT: Final = Decimal("0.01")
THREE_PERCENT: Final = Decimal("0.03")


class BankAccountError(ValueError):
    """Base exception for account operations."""


class InvalidAmountError(BankAccountError):
    """Raised when a monetary value is missing or malformed."""


class OverdraftLimitError(BankAccountError):
    """Raised when a withdrawal would exceed the original overdraft limit."""


class AccountClosedError(BankAccountError):
    """Raised when an operation is attempted on a closed account."""


@dataclass(frozen=True, slots=True)
class Transaction:
    """A completed deposit or withdrawal."""

    kind: str
    amount: Decimal
    balance_after: Decimal
    penalty: Decimal = Decimal("0.00")


@dataclass(frozen=True, slots=True)
class AccountStatement:
    """Summary values shown in the account statement."""

    account_name: str
    initial_balance: Decimal
    final_balance: Decimal
    percentage_change: Decimal
    deposit_count: int
    withdrawal_count: int
    overdraft_penalty_count: int


def parse_money(value: object, *, field_name: str = "Amount") -> Decimal:
    """Convert a user-entered monetary value to an exact two-decimal amount."""

    if isinstance(value, bool):
        raise InvalidAmountError(f"{field_name} must be a positive number.")

    raw_value = value.strip() if isinstance(value, str) else value
    if raw_value == "" or raw_value is None:
        raise InvalidAmountError(f"{field_name} is required.")

    try:
        amount = Decimal(str(raw_value))
    except (InvalidOperation, ValueError):
        raise InvalidAmountError(f"{field_name} must be a valid number.") from None

    if not amount.is_finite() or amount <= 0:
        raise InvalidAmountError(f"{field_name} must be greater than zero.")

    rounded = amount.quantize(CENT, rounding=ROUND_HALF_UP)
    if rounded != amount:
        raise InvalidAmountError(f"{field_name} cannot have more than two decimal places.")
    return rounded


@dataclass(slots=True)
class BankAccount:
    """Bank account state and the transaction rules from the 2023 project."""

    name: str
    initial_balance: Decimal | str | int
    balance: Decimal = field(init=False)
    transactions: list[Transaction] = field(default_factory=list, init=False)
    deposit_count: int = field(default=0, init=False)
    withdrawal_count: int = field(default=0, init=False)
    overdraft_penalty_count: int = field(default=0, init=False)
    is_closed: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise BankAccountError("Account name is required.")
        self.initial_balance = parse_money(
            self.initial_balance, field_name="Starting balance"
        )
        self.balance = self.initial_balance

    def deposit(self, value: object) -> Transaction:
        """Deposit funds and return the resulting transaction."""

        self._ensure_open()
        amount = parse_money(value, field_name="Deposit amount")
        self.balance = (self.balance + amount).quantize(CENT)
        self.deposit_count += 1
        transaction = Transaction("Deposit", amount, self.balance)
        self.transactions.append(transaction)
        return transaction

    def withdraw(self, value: object) -> Transaction:
        """Withdraw funds, applying the original overdraft penalty tiers."""

        self._ensure_open()
        amount = parse_money(value, field_name="Withdrawal amount")
        projected_balance = self.balance - amount

        if projected_balance >= Decimal("-100.00"):
            penalty_rate = Decimal("0")
        elif projected_balance > Decimal("-1000.00"):
            penalty_rate = ONE_PERCENT
        elif projected_balance > Decimal("-5000.00"):
            penalty_rate = THREE_PERCENT
        else:
            raise OverdraftLimitError(
                "Withdrawal amount exceeds the $5,000 overdraft limit."
            )

        penalty = (amount * penalty_rate).quantize(CENT, rounding=ROUND_HALF_UP)
        self.balance = (projected_balance - penalty).quantize(CENT)
        self.withdrawal_count += 1
        if penalty:
            self.overdraft_penalty_count += 1

        transaction = Transaction("Withdrawal", amount, self.balance, penalty)
        self.transactions.append(transaction)
        return transaction

    def currency_breakdown(self, value: object) -> tuple[tuple[str, int], ...]:
        """Return a largest-first cash and coin breakdown for an amount."""

        amount = parse_money(value, field_name="Withdrawal amount")
        remaining_cents = int(amount * 100)
        denominations = (
            ("$100 bills", 10000),
            ("$50 bills", 5000),
            ("$20 bills", 2000),
            ("$10 bills", 1000),
            ("$5 bills", 500),
            ("$1 bills", 100),
            ("Quarters", 25),
            ("Dimes", 10),
            ("Nickels", 5),
            ("Pennies", 1),
        )
        result: list[tuple[str, int]] = []
        for label, cents in denominations:
            count, remaining_cents = divmod(remaining_cents, cents)
            if count:
                result.append((label, count))
        return tuple(result)

    def statement(self) -> AccountStatement:
        """Return a snapshot suitable for current or final account statements."""

        percentage_change = (
            (self.balance - self.initial_balance)
            / self.initial_balance
            * Decimal("100")
        ).quantize(CENT, rounding=ROUND_HALF_UP)
        return AccountStatement(
            account_name=self.name,
            initial_balance=self.initial_balance,
            final_balance=self.balance,
            percentage_change=percentage_change,
            deposit_count=self.deposit_count,
            withdrawal_count=self.withdrawal_count,
            overdraft_penalty_count=self.overdraft_penalty_count,
        )

    def close(self) -> AccountStatement:
        """Close a non-negative account and return its final statement."""

        self._ensure_open()
        if self.balance < 0:
            raise BankAccountError("Bring the balance to $0.00 or higher before closing.")
        self.is_closed = True
        return self.statement()

    def _ensure_open(self) -> None:
        if self.is_closed:
            raise AccountClosedError("This account is already closed.")

