# Low Level Design
# Functional Requirements
    User
    Register/Login
    View dashboard
    View current balance
    Transactions
    Add income
    Add expense
    Select category
    Add note
    View transaction history
    Edit transaction (optional MVP+)
    Undo/Delete transaction
    Reports
    Monthly summary
    Category-wise spending
    Download Excel report

# Entities & Relationships
User (1) -------- (1) Account

Account (1) ----- (N) Transaction

Category (1) ---- (N) Transaction

Report (1) ------ (N) Transaction


# Class Design
# 1.User
    User
    ----------------------
    id
    username
    email
    password

    + login()
    + logout()

# 2.Account

    Account
    ------------------------
    id
    owner

    + addIncome()
    + addExpense()
    + getBalance() - generated using query on transactions
    + getTransactionHistory()
    + undoTransaction()

This class is responsible for maintaining money.

# 3.Transaction

        Transaction
        ------------------------
        id
        type
        amount
        payment_mode
        category
        note
        date
        is_deleted

    + save()
    + undo()

    Instead of deleting, set

    is_deleted = True


# 4.Category

    Category
    ------------------------
    id
    name
    transaction_type

    Examples: 
        Income - Business, Investment, Loan
        Expense - Salary,Rent,Gas,Raw Materials,Others,Report


# 5.ReportGenerator [Service]

    + generateMonthlyReport()
    + generateYearlyReport()
    + exportExcel()
    + exportCSV()
    + getCategorySummary()

    This is a service, not an entity.

# Interaction

User -> Account -> Transaction -> Category

# Methods

Account - addIncome(), addExpense(), getBalance(), getCashBalance(), getUPIBalance(), undoTransaction(), getTransactions()

Transaction - create(), update(), delete(), undo()

ReportGenerator - generateMonthlySummary(), generateCategorySummary(), generateCashFlow(), exportExcel(), exportCSV()

# Django Model Mapping

user app
--------
UserProfile

accounts app
------------
Account

transactions app
----------------
Transaction
Category

reports app
-----------
services.py

ReportGenerator is a service (services.py) rather than a Django model.



# Approach

models.py      # Database schema and model-specific behavior
views.py       # Handle HTTP requests/responses
forms.py       # Validation and forms
services.py    # Business logic (create expense, undo transaction, reports)
utils.py       # Helper functions