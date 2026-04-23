from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    
    def get_balance(self):
        sended = self.sended_transaction.values_list('amount', flat=True)
        received = self.received_transaction.values_list('amount', flat=True)

        return sum(received) - sum(sended)