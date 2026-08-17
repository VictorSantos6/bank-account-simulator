"""Application entry point for the Bank Account Simulator."""

from ui import BankingApp


def main() -> None:
    app = BankingApp()
    app.mainloop()


if __name__ == "__main__":
    main()

