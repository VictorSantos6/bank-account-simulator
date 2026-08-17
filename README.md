# Bank Account Simulator

This project was originally created in 2023 during my first semester of college. I am revisiting it now to improve the structure, readability, and user experience.

The first version was a single Python file built around terminal prompts. This updated version keeps the original banking rules while presenting them through a desktop interface and a testable account model.

> This is an educational project and is not affiliated with any bank.

## Before and after

| 2023 version | Updated version |
| --- | --- |
| Command-line interaction | Tkinter desktop interface |
| One file with global state | Separate account logic, UI, and entry point |
| `input()` and `print()` workflow | Forms, controls, dialogs, and transaction history |
| Floating-point money values | Exact `Decimal` calculations |
| Manual-only verification | Automated account-rule tests |

The untouched original source is preserved in [`archive/2023_original`](archive/2023_original).

## Features

- Create an account with a name and positive starting balance
- Deposit and withdraw funds
- Apply the original 1% and 3% overdraft penalty tiers
- Block withdrawals that reach or exceed the overdraft limit
- Show a cash and coin breakdown after each withdrawal
- Track deposits, withdrawals, penalties, and balance changes
- Prevent account closure while the balance is negative
- Display a final statement when the account closes

## Run the application

Python 3.10 or newer with Tkinter is required. Tkinter is included with many Python installations, though some package managers distribute it separately.

```bash
python3 main.py
```

If Python reports `No module named '_tkinter'`, install the Tkinter package that matches your Python distribution or run the app with another installed Python that includes Tk support.

## Run the tests

The project uses Python's built-in `unittest` framework and has no third-party runtime dependencies.

```bash
python3 -m unittest
```

## Project structure

```text
bank-account-simulator/
|-- archive/2023_original/   # Untouched first-semester project
|-- tests/                   # Account model tests
|-- bank_account.py          # Banking rules and account state
|-- ui.py                    # Tkinter desktop interface
|-- main.py                  # Application entry point
`-- README.md
```

## Screenshots

Application screenshots will be added here as the refreshed project evolves.

## What I improved

Revisiting this project was less about hiding the beginner code and more about showing what changed after gaining experience. The new version separates responsibilities, gives money calculations predictable precision, reports validation problems clearly, and adds tests around the edge cases that were previously embedded in a long loop.
