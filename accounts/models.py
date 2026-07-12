from django.db import models
from django.conf import settings
from transactions.models import Transactions, Categories


class Accounts(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Accounts"
    def __str__(self):
        return f"Account of {self.user.username}"
    
    from django.db import models
from django.db.models import Sum, Q

# Place these optimized methods inside your Accounts model class:

def get_balance(self):
    totals = Transactions.objects.filter(account=self, is_deleted=False).aggregate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense'))
    )
    return (totals['income'] or 0) - (totals['expense'] or 0)

def get_transactions(self):
    # This is clean and optimal for pulling records
    return Transactions.objects.filter(account=self, is_deleted=False).order_by('-transaction_date')

def get_upi_balance(self):
    totals = Transactions.objects.filter(account=self, payment_mode='upi', is_deleted=False).aggregate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense'))
    )
    return (totals['income'] or 0) - (totals['expense'] or 0)

def get_cash_balance(self):
    totals = Transactions.objects.filter(account=self, payment_mode='cash', is_deleted=False).aggregate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense'))
    )
    return (totals['income'] or 0) - (totals['expense'] or 0)

def get_income_total(self):
    result = Transactions.objects.filter(account=self, type='income', is_deleted=False).aggregate(total=Sum('amount'))
    return result['total'] or 0

def get_expense_total(self):
    result = Transactions.objects.filter(account=self, type='expense', is_deleted=False).aggregate(total=Sum('amount'))
    return result['total'] or 0

def get_transactions_between_dates(self, start_date, end_date):
    return Transactions.objects.filter(
        account=self, 
        transaction_date__range=(start_date, end_date), 
        is_deleted=False
    ).order_by('-transaction_date')

def get_monthly_summary(self, year, month):
    # Pulls all summary statistics in exactly ONE database query
    summary = Transactions.objects.filter(
        account=self, 
        transaction_date__year=year, 
        transaction_date__month=month, 
        is_deleted=False
    ).aggregate(
        inc=Sum('amount', filter=Q(type='income')),
        exp=Sum('amount', filter=Q(type='expense')),
        inc_upi=Sum('amount', filter=Q(type='income', payment_mode='upi')),
        exp_upi=Sum('amount', filter=Q(type='expense', payment_mode='upi')),
        inc_cash=Sum('amount', filter=Q(type='income', payment_mode='cash')),
        exp_cash=Sum('amount', filter=Q(type='expense', payment_mode='cash'))
    )
    
    inc = summary['inc'] or 0
    exp = summary['exp'] or 0

    return {
        'total_income_upi': summary['inc_upi'] or 0,
        'total_expense_upi': summary['exp_upi'] or 0,
        'total_income_cash': summary['inc_cash'] or 0,
        'total_expense_cash': summary['exp_cash'] or 0,
        'income_total': inc,
        'expense_total': exp,
        'net_balance': inc - exp
    }
