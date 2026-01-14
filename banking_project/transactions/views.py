#from django.shortcuts import render

# Create your views here.
from decimal import Decimal
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import BankAccount
from accounts.models import models
from .models import Transaction
from django.db import transaction

@login_required
def deposit(request):
    if request.method == 'POST':
        amount = Decimal(request.POST['amount'])
        account = BankAccount.objects.get(user=request.user)

        with transaction.atomic():
            account.balance += amount
            account.save()
            Transaction.objects.create(
                account=account,
                transaction_type='Deposit',
                amount=amount,
                description='Cash Deposit'
            )
        return redirect('dashboard')
    return render(request, 'deposit.html')

@login_required
def withdraw(request):
    account = BankAccount.objects.get(user=request.user)

    if request.method == 'POST':
        amount = Decimal(request.POST['amount'])

        if amount <= account.balance:
            with transaction.atomic():
                account.balance -= amount
                account.save()
                Transaction.objects.create(
                    account=account,
                    transaction_type='Withdraw',
                    amount=amount,
                    description='Cash Withdrawal'
                )
            return redirect('dashboard')
        else:
            return render(request, 'withdraw.html', {'error': 'Insufficient Balance'})

    return render(request, 'withdraw.html')

@login_required
def transfer(request):
    sender = BankAccount.objects.get(user=request.user)

    if request.method == 'POST':
        acc_no = request.POST['account_number']
        amount = Decimal(request.POST['amount'])

        try:
            receiver = BankAccount.objects.get(account_number=acc_no)

            if amount <= sender.balance:
                with transaction.atomic():
                    sender.balance -= amount
                    receiver.balance += amount
                    sender.save()
                    receiver.save()

                    Transaction.objects.create(
                        account=sender,
                        from_account=sender,
                        to_account=receiver,
                        #account=sender,
                        transaction_type='Transfer',
                        amount=amount,
                        description=f'Transfer to {receiver.account_number}'
                    )

                return redirect('dashboard')
            else:
                return render(request, 'transfer.html', {'error': 'Insufficient Balance'})

        except BankAccount.DoesNotExist:
            return render(request, 'transfer.html', {'error': 'Invalid Account Number'})

    return render(request, 'transfer.html')

@login_required
def transaction_history(request):
    account = BankAccount.objects.get(user=request.user)

    transactions = Transaction.objects.filter(
        models.Q(from_account=account) | models.Q(to_account=account)
    ).order_by('-timestamp')

    return render(request, 'history.html', {
        'transactions': transactions,
        'account': account
    })
    #account = BankAccount.objects.get(user=request.user)
    #transactions = Transaction.objects.filter(account=account).order_by('-timestamp')
    #return render(request, 'history.html', {'transactions': transactions})
