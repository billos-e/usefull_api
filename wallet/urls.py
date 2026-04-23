from django.urls import path

from .views import (
    GetBalanceView,
    GetTransactionHistory,
    MakeTopUp,
    MakeTransfer
)

urlpatterns = [
    path('', GetBalanceView.as_view(), name='balance'),
    path('transfer', MakeTransfer.as_view(), name='transfer'),
    path('topup', MakeTopUp.as_view(), name='topup'),
    path('transactions', GetTransactionHistory.as_view(), name='transactions'),
]