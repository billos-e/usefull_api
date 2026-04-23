from rest_framework import views, permissions, generics
from django.db.models import Q

from modules_manager.permissions import CheckModuleActive
from .serializers import (
    # HandleTransactionSerializer,
    HistorySerializer,
    TopupSerializer,
    TransfertSerializer,
)
from .models import Transaction

class BaseModuleView(views.APIView):
    
    module_id = 2
    queryset = Transaction.objects.all()
    permission_classes = [permissions.IsAuthenticated, CheckModuleActive]

class GetBalanceView(BaseModuleView):

    # serializer_class = HandleTransactionSerializer

    def get(self, request, *args, **kwargs):

        current_user = request.user
        # user_transactions = Transaction.objects.filter(receiver_id=current_user.id)
        # serializer = self.serializer_class(data=user_transactions)

        # serializer.get_balance(current_user)
        return views.Response({
            'balance' : Transaction.objects.filter(Q(sender=current_user.id))
        })

class GetTransactionHistory(BaseModuleView, generics.ListAPIView):

    serializer_class = HistorySerializer
    
class MakeTransfer(BaseModuleView, generics.CreateAPIView):

    serializer_class = TransfertSerializer

class MakeTopUp(BaseModuleView, generics.CreateAPIView):

    serializer_class = TopupSerializer

    