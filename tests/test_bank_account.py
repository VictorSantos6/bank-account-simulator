import unittest
from decimal import Decimal

from bank_account import (
    AccountClosedError,
    BankAccount,
    BankAccountError,
    InvalidAmountError,
    OverdraftLimitError,
    parse_money,
)


class MoneyValidationTests(unittest.TestCase):
    def test_accepts_whole_and_two_decimal_values(self) -> None:
        self.assertEqual(parse_money("25"), Decimal("25.00"))
        self.assertEqual(parse_money(" 10.50 "), Decimal("10.50"))

    def test_rejects_invalid_non_positive_and_overprecise_values(self) -> None:
        for value in ("", "hello", "0", "-1", "1.001", "NaN", True):
            with self.subTest(value=value):
                with self.assertRaises(InvalidAmountError):
                    parse_money(value)


class BankAccountTests(unittest.TestCase):
    def setUp(self) -> None:
        self.account = BankAccount("Victor", "100.00")

    def test_requires_an_account_name_and_positive_starting_balance(self) -> None:
        with self.assertRaises(BankAccountError):
            BankAccount("   ", "100")
        with self.assertRaises(InvalidAmountError):
            BankAccount("Victor", "0")

    def test_deposit_updates_balance_counter_and_history(self) -> None:
        transaction = self.account.deposit("25.50")

        self.assertEqual(self.account.balance, Decimal("125.50"))
        self.assertEqual(self.account.deposit_count, 1)
        self.assertEqual(transaction.kind, "Deposit")
        self.assertEqual(self.account.transactions, [transaction])

    def test_withdrawal_to_negative_one_hundred_has_no_penalty(self) -> None:
        transaction = self.account.withdraw("200")

        self.assertEqual(transaction.penalty, Decimal("0.00"))
        self.assertEqual(self.account.balance, Decimal("-100.00"))
        self.assertEqual(self.account.overdraft_penalty_count, 0)

    def test_one_percent_overdraft_penalty(self) -> None:
        transaction = self.account.withdraw("300")

        self.assertEqual(transaction.penalty, Decimal("3.00"))
        self.assertEqual(self.account.balance, Decimal("-203.00"))
        self.assertEqual(self.account.overdraft_penalty_count, 1)

    def test_three_percent_penalty_starts_at_negative_one_thousand(self) -> None:
        transaction = self.account.withdraw("1100")

        self.assertEqual(transaction.penalty, Decimal("33.00"))
        self.assertEqual(self.account.balance, Decimal("-1033.00"))

    def test_rejects_withdrawal_at_overdraft_limit_without_changing_state(self) -> None:
        with self.assertRaises(OverdraftLimitError):
            self.account.withdraw("5100")

        self.assertEqual(self.account.balance, Decimal("100.00"))
        self.assertEqual(self.account.withdrawal_count, 0)
        self.assertEqual(self.account.transactions, [])

    def test_preserves_pre_penalty_overdraft_limit_check(self) -> None:
        transaction = self.account.withdraw("5000")

        self.assertEqual(transaction.penalty, Decimal("150.00"))
        self.assertEqual(self.account.balance, Decimal("-5050.00"))

    def test_currency_breakdown_uses_largest_denominations_first(self) -> None:
        self.assertEqual(
            self.account.currency_breakdown("186.41"),
            (
                ("$100 bills", 1),
                ("$50 bills", 1),
                ("$20 bills", 1),
                ("$10 bills", 1),
                ("$5 bills", 1),
                ("$1 bills", 1),
                ("Quarters", 1),
                ("Dimes", 1),
                ("Nickels", 1),
                ("Pennies", 1),
            ),
        )

    def test_statement_reports_change_and_transaction_counts(self) -> None:
        self.account.deposit("50")
        self.account.withdraw("25")

        statement = self.account.statement()
        self.assertEqual(statement.final_balance, Decimal("125.00"))
        self.assertEqual(statement.percentage_change, Decimal("25.00"))
        self.assertEqual(statement.deposit_count, 1)
        self.assertEqual(statement.withdrawal_count, 1)

    def test_negative_account_cannot_close(self) -> None:
        self.account.withdraw("150")

        with self.assertRaises(BankAccountError):
            self.account.close()

    def test_closed_account_rejects_new_transactions(self) -> None:
        statement = self.account.close()

        self.assertEqual(statement.final_balance, Decimal("100.00"))
        with self.assertRaises(AccountClosedError):
            self.account.deposit("1")


if __name__ == "__main__":
    unittest.main()

