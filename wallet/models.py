from django.db import models

class Transaction(models.Model):

    TRANSFERT = 'TR'
    TOPUP = 'TU'

    TRANSACTION_TYPE = [
        (TRANSFERT, "Transfert"),
        (TOPUP, "TopUp"),
    ]

    amount = models.FloatField()
    sender = models.ForeignKey('api.User', on_delete=models.CASCADE, related_name="sended_transaction", null=True)
    receiver = models.ForeignKey('api.User', on_delete=models.CASCADE, related_name="received_transaction")
    type = models.CharField(max_length=3, choices=TRANSACTION_TYPE, default=TRANSFERT)
    status = models.CharField(max_length=7)
    created_at = models.DateTimeField(auto_now_add=True)        

        


