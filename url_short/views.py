from modules_manager.permissions import CheckModuleActive
from .serializers import ShortenUrlSerializer, LinkSerializer
from .models import Link

from django.shortcuts import redirect
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import views, generics

class BaseModuleView(views.APIView):
    
    module_id = 1
    permission_classes = [IsAuthenticated, CheckModuleActive]

class ShortenUrlView(BaseModuleView):

    serializer_class = ShortenUrlSerializer

    def post(self, request):

        serializer = self.serializer_class(
            data=request.data,
            context={'request': request}
        )
        if serializer.is_valid(raise_exception=True):
            return views.Response(
                LinkSerializer(serializer.save()).data, 
                status=201
            )

class DeleteLinkView(BaseModuleView):

    serializer_class = LinkSerializer

    def delete(self, request, *args, **kwargs):

        link = Link.objects.filter(id=kwargs['id'], user=request.user).first()
        if not link:
            return views.Response({ "message":"Link not found" }, status=404)

        link.delete()
        return views.Response({ "message":"Link deleted successfully" }, status=200)
    
class ListLinksView(BaseModuleView, generics.ListAPIView):

    serializer_class = LinkSerializer

    def get_queryset(self):
        return Link.objects.filter(user=self.request.user)
    
class RedirectUrlView(views.APIView):

    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):

        link = Link.objects.filter(code=kwargs['code']).first()
        if not link:
            return views.Response({ "message":"Link not found" }, status=404)

        original_url = link.original_url
        link.clicks += 1
        link.save()

        return redirect(original_url)    