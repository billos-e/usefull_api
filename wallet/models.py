from django.db import models

# Create your models here.

# class TransactionManager(models.Manager):

#     def own_by(self, owner_id):
#         return super().get_queryset().filter(receiver_id=owner_id)

#     def balance(self, user_id):

#         user_transactions = self.own_by(user_id)

#         balance = 0



class Transaction(models.Model):

    TRANSFERT = 'TR'
    TOPUP = 'TU'

    TRANSACTION_TYPE = [
        (TRANSFERT, "Transfert"),
        (TOPUP, "TopUp"),
    ]

    amount = models.FloatField()
    sender = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name="sended_transaction", null=True)
    receiver = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name="received_transaction")
    # direction = models.CharField(max_length=3, choices=TRANSACTION_DIRECTION, default="IN")
    type = models.CharField(max_length=3, choices=TRANSACTION_TYPE, default=TRANSFERT)
    status = models.CharField(max_length=7)
    created_at = models.DateTimeField(auto_now_add=True)
    random = models.CharField()

    # objects = TransactionManager()
        

        


