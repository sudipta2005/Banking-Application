from django.db import models

# Create your models here.

from accounts.models import BankAccount

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('Deposit', 'Deposit'),
        ('Withdraw', 'Withdraw'),
        ('Transfer', 'Transfer'),
    )

    from_account = models.ForeignKey(
        BankAccount,
        related_name='sent_transactions',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    to_account = models.ForeignKey(
        BankAccount,
        related_name='received_transactions',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    
   
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.TextField()

    def __str__(self):
        return f"{self.transaction_type} - {self.amount}"
