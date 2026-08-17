"""Tkinter interface for the Bank Account Simulator."""

from __future__ import annotations

import tkinter as tk
from decimal import Decimal
from tkinter import messagebox, ttk

from bank_account import AccountStatement, BankAccount, BankAccountError, Transaction


COLORS = {
    "background": "#F3F5F7",
    "surface": "#FFFFFF",
    "ink": "#1C252C",
    "muted": "#62717D",
    "border": "#D9E0E5",
    "accent": "#087E8B",
    "accent_dark": "#066873",
    "navy": "#263A4A",
    "success": "#18794E",
    "danger": "#B42318",
    "warning": "#9A6700",
    "soft_teal": "#E7F4F5",
    "soft_red": "#FCE8E6",
}


def format_money(value: Decimal) -> str:
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.2f}"


def format_percentage(value: Decimal) -> str:
    sign = "+" if value >= 0 else ""
    return f"{sign}{value:.2f}%"


class BankingApp(tk.Tk):
    """Main application window and screen coordinator."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Bank Account Simulator")
        self.geometry("980x680")
        self.minsize(860, 600)
        self.configure(bg=COLORS["background"])
        self.protocol("WM_DELETE_WINDOW", self._request_exit)

        self.account: BankAccount | None = None
        self.amount_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Ready")
        self.balance_var = tk.StringVar(value="$0.00")
        self.account_name_var = tk.StringVar()
        self.account_state_var = tk.StringVar(value="In good standing")
        self.summary_vars = {
            "initial": tk.StringVar(value="$0.00"),
            "change": tk.StringVar(value="+0.00%"),
            "deposits": tk.StringVar(value="0"),
            "withdrawals": tk.StringVar(value="0"),
            "penalties": tk.StringVar(value="0"),
        }

        self._configure_styles()
        self._center_window()
        self._show_setup()

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=COLORS["background"])
        style.configure("Surface.TFrame", background=COLORS["surface"])
        style.configure(
            "TLabel",
            background=COLORS["background"],
            foreground=COLORS["ink"],
            font=("Helvetica", 11),
        )
        style.configure(
            "Surface.TLabel", background=COLORS["surface"], foreground=COLORS["ink"]
        )
        style.configure(
            "Muted.TLabel",
            background=COLORS["surface"],
            foreground=COLORS["muted"],
            font=("Helvetica", 10),
        )
        style.configure(
            "Section.TLabel",
            background=COLORS["surface"],
            foreground=COLORS["ink"],
            font=("Helvetica", 13, "bold"),
        )
        style.configure(
            "Accent.TButton",
            background=COLORS["accent"],
            foreground="white",
            borderwidth=0,
            padding=(18, 10),
            font=("Helvetica", 11, "bold"),
        )
        style.map(
            "Accent.TButton",
            background=[("active", COLORS["accent_dark"]), ("disabled", "#AAB8BC")],
        )
        style.configure(
            "Secondary.TButton",
            background="#E8EDF0",
            foreground=COLORS["ink"],
            borderwidth=0,
            padding=(18, 10),
            font=("Helvetica", 11, "bold"),
        )
        style.map("Secondary.TButton", background=[("active", "#DCE3E7")])
        style.configure(
            "Danger.TButton",
            background=COLORS["danger"],
            foreground="white",
            borderwidth=0,
            padding=(14, 9),
            font=("Helvetica", 10, "bold"),
        )
        style.map(
            "Danger.TButton",
            background=[("active", "#8F1C14"), ("disabled", "#C8CED2")],
        )
        style.configure("TEntry", padding=10, fieldbackground="white")
        style.configure(
            "Treeview",
            rowheight=31,
            background="white",
            fieldbackground="white",
            foreground=COLORS["ink"],
            bordercolor=COLORS["border"],
            font=("Helvetica", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#E8EDF0",
            foreground=COLORS["ink"],
            font=("Helvetica", 10, "bold"),
            padding=7,
        )
        style.map("Treeview", background=[("selected", COLORS["accent"])])

    def _center_window(self) -> None:
        self.update_idletasks()
        width, height = 980, 680
        x = max((self.winfo_screenwidth() - width) // 2, 0)
        y = max((self.winfo_screenheight() - height) // 2, 0)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def _clear_window(self) -> None:
        for child in self.winfo_children():
            child.destroy()

    def _show_setup(self) -> None:
        self._clear_window()
        self.account = None

        header = tk.Frame(self, bg=COLORS["navy"], height=112)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="BANK ACCOUNT SIMULATOR",
            bg=COLORS["navy"],
            fg="white",
            font=("Helvetica", 18, "bold"),
        ).pack(anchor="w", padx=42, pady=(30, 4))
        tk.Label(
            header,
            text="A desktop refresh of a 2023 college project",
            bg=COLORS["navy"],
            fg="#CAD5DC",
            font=("Helvetica", 10),
        ).pack(anchor="w", padx=42)

        body = ttk.Frame(self, padding=(42, 42))
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=1)

        intro = ttk.Frame(body)
        intro.grid(row=0, column=0, sticky="nw", padx=(0, 52), pady=(28, 0))
        ttk.Label(
            intro,
            text="Create an account",
            font=("Helvetica", 27, "bold"),
            foreground=COLORS["ink"],
        ).pack(anchor="w")
        ttk.Label(
            intro,
            text="Enter an account name and a positive starting balance to begin.",
            font=("Helvetica", 12),
            foreground=COLORS["muted"],
            wraplength=350,
            justify="left",
        ).pack(anchor="w", pady=(12, 0))

        form = ttk.Frame(body, style="Surface.TFrame", padding=30)
        form.grid(row=0, column=1, sticky="nsew")
        form.columnconfigure(0, weight=1)

        ttk.Label(form, text="Account details", style="Section.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 22)
        )
        ttk.Label(form, text="Account name", style="Surface.TLabel").grid(
            row=1, column=0, sticky="w", pady=(0, 7)
        )
        name_entry = ttk.Entry(form, font=("Helvetica", 12))
        name_entry.grid(row=2, column=0, sticky="ew", pady=(0, 20))

        ttk.Label(form, text="Starting balance", style="Surface.TLabel").grid(
            row=3, column=0, sticky="w", pady=(0, 7)
        )
        balance_entry = ttk.Entry(form, font=("Helvetica", 12))
        balance_entry.grid(row=4, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(
            form,
            text="Use dollars and up to two decimal places.",
            style="Muted.TLabel",
        ).grid(row=5, column=0, sticky="w", pady=(0, 24))

        create_button = ttk.Button(
            form,
            text="Create account",
            style="Accent.TButton",
            command=lambda: self._create_account(name_entry.get(), balance_entry.get()),
        )
        create_button.grid(row=6, column=0, sticky="ew")
        name_entry.bind(
            "<Return>", lambda _event: balance_entry.focus_set()
        )
        balance_entry.bind(
            "<Return>",
            lambda _event: self._create_account(name_entry.get(), balance_entry.get()),
        )
        name_entry.focus_set()

    def _create_account(self, name: str, starting_balance: str) -> None:
        try:
            self.account = BankAccount(name, starting_balance)
        except BankAccountError as error:
            messagebox.showerror("Could not create account", str(error), parent=self)
            return
        self._show_dashboard()

    def _show_dashboard(self) -> None:
        self._clear_window()
        assert self.account is not None

        topbar = tk.Frame(self, bg=COLORS["navy"], height=92)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        title_group = tk.Frame(topbar, bg=COLORS["navy"])
        title_group.pack(side="left", padx=34, pady=20)
        tk.Label(
            title_group,
            text="BANK ACCOUNT SIMULATOR",
            bg=COLORS["navy"],
            fg="white",
            font=("Helvetica", 15, "bold"),
        ).pack(anchor="w")
        self.account_name_var.set(self.account.name)
        tk.Label(
            title_group,
            textvariable=self.account_name_var,
            bg=COLORS["navy"],
            fg="#CAD5DC",
            font=("Helvetica", 10),
        ).pack(anchor="w", pady=(3, 0))

        self.close_button = ttk.Button(
            topbar,
            text="Close account",
            style="Danger.TButton",
            command=self._close_account,
        )
        self.close_button.pack(side="right", padx=34, pady=25)

        balance_group = tk.Frame(topbar, bg=COLORS["navy"])
        balance_group.pack(side="right", padx=(0, 24), pady=15)
        tk.Label(
            balance_group,
            text="CURRENT BALANCE",
            bg=COLORS["navy"],
            fg="#CAD5DC",
            font=("Helvetica", 9, "bold"),
        ).pack(anchor="e")
        self.header_balance = tk.Label(
            balance_group,
            textvariable=self.balance_var,
            bg=COLORS["navy"],
            fg="white",
            font=("Helvetica", 22, "bold"),
        )
        self.header_balance.pack(anchor="e")

        content = ttk.Frame(self, padding=28)
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=2)
        content.rowconfigure(0, weight=1)

        activity_panel = ttk.Frame(content, style="Surface.TFrame", padding=22)
        activity_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        activity_panel.columnconfigure(0, weight=1)
        activity_panel.rowconfigure(4, weight=1)

        ttk.Label(activity_panel, text="Account activity", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            activity_panel,
            text="Enter an amount, then choose a transaction.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 16))

        controls = ttk.Frame(activity_panel, style="Surface.TFrame")
        controls.grid(row=2, column=0, sticky="ew", pady=(0, 20))
        controls.columnconfigure(0, weight=1)
        self.amount_entry = ttk.Entry(
            controls, textvariable=self.amount_var, font=("Helvetica", 12)
        )
        self.amount_entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        ttk.Button(
            controls,
            text="Deposit",
            style="Accent.TButton",
            command=self._deposit,
        ).grid(row=0, column=1, padx=(0, 8))
        ttk.Button(
            controls,
            text="Withdraw",
            style="Secondary.TButton",
            command=self._withdraw,
        ).grid(row=0, column=2)
        self.amount_entry.bind("<Return>", lambda _event: self._deposit())

        ttk.Label(activity_panel, text="Transaction history", style="Surface.TLabel").grid(
            row=3, column=0, sticky="w", pady=(0, 8)
        )
        history_frame = ttk.Frame(activity_panel, style="Surface.TFrame")
        history_frame.grid(row=4, column=0, sticky="nsew")
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)

        self.transaction_tree = ttk.Treeview(
            history_frame,
            columns=("type", "amount", "fee", "balance"),
            show="headings",
            selectmode="browse",
        )
        for column, heading, width, anchor in (
            ("type", "Type", 105, "w"),
            ("amount", "Amount", 95, "e"),
            ("fee", "Fee", 75, "e"),
            ("balance", "Balance", 105, "e"),
        ):
            self.transaction_tree.heading(column, text=heading)
            self.transaction_tree.column(
                column, width=width, minwidth=65, anchor=anchor, stretch=True
            )
        scrollbar = ttk.Scrollbar(
            history_frame, orient="vertical", command=self.transaction_tree.yview
        )
        self.transaction_tree.configure(yscrollcommand=scrollbar.set)
        self.transaction_tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        summary_panel = ttk.Frame(content, style="Surface.TFrame", padding=22)
        summary_panel.grid(row=0, column=1, sticky="nsew", padx=(12, 0))
        summary_panel.columnconfigure(0, weight=1)
        ttk.Label(summary_panel, text="Account statement", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            summary_panel,
            text="A live summary of this session.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 22))

        rows = (
            ("Initial balance", "initial"),
            ("Balance change", "change"),
            ("Deposits", "deposits"),
            ("Withdrawals", "withdrawals"),
            ("Overdraft penalties", "penalties"),
        )
        for row, (label, key) in enumerate(rows, start=2):
            line = ttk.Frame(summary_panel, style="Surface.TFrame")
            line.grid(row=row, column=0, sticky="ew", pady=9)
            line.columnconfigure(0, weight=1)
            ttk.Label(line, text=label, style="Muted.TLabel").grid(
                row=0, column=0, sticky="w"
            )
            ttk.Label(
                line,
                textvariable=self.summary_vars[key],
                style="Surface.TLabel",
                font=("Helvetica", 11, "bold"),
            ).grid(row=0, column=1, sticky="e")

        ttk.Separator(summary_panel).grid(
            row=7, column=0, sticky="ew", pady=(18, 14)
        )
        ttk.Label(summary_panel, text="Account status", style="Muted.TLabel").grid(
            row=8, column=0, sticky="w"
        )
        self.account_state_label = tk.Label(
            summary_panel,
            textvariable=self.account_state_var,
            bg=COLORS["soft_teal"],
            fg=COLORS["success"],
            font=("Helvetica", 11, "bold"),
            padx=12,
            pady=9,
        )
        self.account_state_label.grid(row=9, column=0, sticky="ew", pady=(8, 0))

        self.status_label = tk.Label(
            self,
            textvariable=self.status_var,
            bg="#E8EDF0",
            fg=COLORS["muted"],
            anchor="w",
            padx=28,
            pady=10,
            font=("Helvetica", 10),
        )
        self.status_label.pack(fill="x", side="bottom")

        self._refresh_dashboard()
        self.amount_entry.focus_set()

    def _deposit(self) -> None:
        account = self._active_account()
        if account is None:
            return
        try:
            transaction = account.deposit(self.amount_var.get())
        except BankAccountError as error:
            self._show_transaction_error("Deposit failed", error)
            return
        self._record_transaction(transaction)
        self._set_status(
            f"Deposited {format_money(transaction.amount)} successfully.", "success"
        )
        self._finish_transaction()

    def _withdraw(self) -> None:
        account = self._active_account()
        if account is None:
            return
        try:
            transaction = account.withdraw(self.amount_var.get())
        except BankAccountError as error:
            self._show_transaction_error("Withdrawal failed", error)
            return

        self._record_transaction(transaction)
        if transaction.penalty:
            message = (
                f"Withdrew {format_money(transaction.amount)} with an overdraft fee "
                f"of {format_money(transaction.penalty)}."
            )
            tone = "warning"
        else:
            message = f"Withdrew {format_money(transaction.amount)} successfully."
            tone = "success"
        self._set_status(message, tone)
        self._finish_transaction()

        breakdown = account.currency_breakdown(transaction.amount)
        breakdown_text = "\n".join(f"{label}: {count}" for label, count in breakdown)
        messagebox.showinfo(
            "Currency withdrawn",
            f"{format_money(transaction.amount)} can be dispensed as:\n\n{breakdown_text}",
            parent=self,
        )

    def _show_transaction_error(self, title: str, error: Exception) -> None:
        self._set_status(str(error), "danger")
        messagebox.showerror(title, str(error), parent=self)

    def _record_transaction(self, transaction: Transaction) -> None:
        self.transaction_tree.insert(
            "",
            "end",
            values=(
                transaction.kind,
                format_money(transaction.amount),
                format_money(transaction.penalty),
                format_money(transaction.balance_after),
            ),
        )
        children = self.transaction_tree.get_children()
        if children:
            self.transaction_tree.see(children[-1])

    def _finish_transaction(self) -> None:
        self.amount_var.set("")
        self._refresh_dashboard()
        self.amount_entry.focus_set()

    def _refresh_dashboard(self) -> None:
        account = self._active_account()
        if account is None:
            return
        statement = account.statement()
        self.balance_var.set(format_money(account.balance))
        self.summary_vars["initial"].set(format_money(statement.initial_balance))
        self.summary_vars["change"].set(format_percentage(statement.percentage_change))
        self.summary_vars["deposits"].set(str(statement.deposit_count))
        self.summary_vars["withdrawals"].set(str(statement.withdrawal_count))
        self.summary_vars["penalties"].set(str(statement.overdraft_penalty_count))

        if account.balance < 0:
            self.account_state_var.set("Overdrawn - deposit funds to close")
            self.account_state_label.configure(
                bg=COLORS["soft_red"], fg=COLORS["danger"]
            )
            self.header_balance.configure(fg="#FFB4AB")
            self.close_button.state(["disabled"])
        else:
            self.account_state_var.set("In good standing")
            self.account_state_label.configure(
                bg=COLORS["soft_teal"], fg=COLORS["success"]
            )
            self.header_balance.configure(fg="white")
            self.close_button.state(["!disabled"])

    def _set_status(self, message: str, tone: str) -> None:
        palette = {
            "success": ("#E7F4EE", COLORS["success"]),
            "danger": (COLORS["soft_red"], COLORS["danger"]),
            "warning": ("#FFF3CD", COLORS["warning"]),
        }
        background, foreground = palette.get(
            tone, ("#E8EDF0", COLORS["muted"])
        )
        self.status_var.set(message)
        self.status_label.configure(bg=background, fg=foreground)

    def _close_account(self) -> None:
        account = self._active_account()
        if account is None:
            return
        if not messagebox.askyesno(
            "Close account",
            "Close this account and view the final statement?",
            parent=self,
        ):
            return
        try:
            statement = account.close()
        except BankAccountError as error:
            self._show_transaction_error("Account cannot be closed", error)
            return
        self._show_final_statement(statement)

    def _show_final_statement(self, statement: AccountStatement) -> None:
        dialog = tk.Toplevel(self)
        dialog.title("Final Account Statement")
        dialog.geometry("460x500")
        dialog.resizable(False, False)
        dialog.configure(bg=COLORS["surface"])
        dialog.transient(self)
        dialog.grab_set()

        tk.Label(
            dialog,
            text="FINAL ACCOUNT STATEMENT",
            bg=COLORS["navy"],
            fg="white",
            font=("Helvetica", 15, "bold"),
            padx=24,
            pady=22,
        ).pack(fill="x")

        body = ttk.Frame(dialog, style="Surface.TFrame", padding=28)
        body.pack(fill="both", expand=True)
        ttk.Label(
            body,
            text=statement.account_name,
            style="Section.TLabel",
            font=("Helvetica", 19, "bold"),
        ).pack(anchor="w", pady=(0, 20))

        values = (
            ("Initial balance", format_money(statement.initial_balance)),
            ("Final balance", format_money(statement.final_balance)),
            ("Balance change", format_percentage(statement.percentage_change)),
            ("Deposits", str(statement.deposit_count)),
            ("Withdrawals", str(statement.withdrawal_count)),
            ("Overdraft penalties", str(statement.overdraft_penalty_count)),
        )
        for label, value in values:
            row = ttk.Frame(body, style="Surface.TFrame")
            row.pack(fill="x", pady=7)
            ttk.Label(row, text=label, style="Muted.TLabel").pack(side="left")
            ttk.Label(
                row,
                text=value,
                style="Surface.TLabel",
                font=("Helvetica", 11, "bold"),
            ).pack(side="right")

        ttk.Separator(body).pack(fill="x", pady=18)
        ttk.Label(
            body,
            text="Account closed successfully.",
            style="Surface.TLabel",
            foreground=COLORS["success"],
            font=("Helvetica", 11, "bold"),
        ).pack(anchor="w", pady=(0, 18))

        finish = lambda: (dialog.destroy(), self.destroy())
        ttk.Button(
            body, text="Finish", style="Accent.TButton", command=finish
        ).pack(fill="x")
        dialog.protocol("WM_DELETE_WINDOW", finish)

    def _active_account(self) -> BankAccount | None:
        return self.account

    def _request_exit(self) -> None:
        if self.account is None or self.account.is_closed:
            self.destroy()
            return
        if messagebox.askyesno(
            "Exit simulator",
            "Exit without closing the current account? Session data will be lost.",
            parent=self,
        ):
            self.destroy()

