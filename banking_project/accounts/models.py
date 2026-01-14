from django.db import models

# Create your models here.

from django.contrib.auth.models import User
import random

ACCOUNT_PREFIX = "2026"

class BankAccount(models.Model):
    ACCOUNT_TYPES = (
        ('Savings', 'Savings'),
        ('Current', 'Current'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    account_number = models.CharField(max_length=6, unique=True)
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPES)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new and not self.account_number:
            # zero-padded auto increment id
            self.account_number = f"{ACCOUNT_PREFIX}{self.id:03d}"
            super().save(update_fields=['account_number'])


    def __str__(self):
        return self.account_number

