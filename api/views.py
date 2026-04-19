from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from rest_framework_simplejwt.authentication import JWTAuthentication

from .serializers import UserRegistrationSerialiser, UserSerializer

# Create your views here.

class RegisterView(APIView):

    """
    Validate and register new users
    """
    
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerialiser

    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid(raise_exception=True):

            user = serializer.save()
            return Response({
                'message': 'Registration successful',
                'user': UserSerializer(user).data
            })

class LogoutView(APIView):

    def post(self, request):

        user = request.user
        user.auth_token.delete()

        return Response({
            'message' : 'Deconnection successfull'
        }, status=200)