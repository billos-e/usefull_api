from rest_framework import views, generics

from modules_manager.mixins import BaseModuleMixin as DefaultMixin
from .serializers import (
    HistorySerializer,
    TopupSerializer,
    TransfertSerializer,
)
from .models import Transaction

class BaseModuleView(DefaultMixin):
    
    module_id = 2
    queryset = Transaction.objects.all()

class GetBalanceView(BaseModuleView, views.APIView):

    def get(self, request, *args, **kwargs):

        current_user = request.user

        return views.Response({
            'user_id' : current_user.id,
            'balance' : current_user.get_balance()
        })

class GetTransactionHistory(BaseModuleView, generics.ListAPIView):

    serializer_class = HistorySerializer
    
class MakeTransfer(BaseModuleView, generics.CreateAPIView):

    serializer_class = TransfertSerializer

class MakeTopUp(BaseModuleView, generics.CreateAPIView):

    serializer_class = TopupSerializer

    