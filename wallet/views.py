from rest_framework import views, permissions, generics

from modules_manager.permissions import CheckModuleActive
from .serializers import (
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

    