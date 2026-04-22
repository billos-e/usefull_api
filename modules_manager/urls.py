from django.urls import path

from .views import (
    ModuleListView,
    ToogleModuleActivationView
)

urlpatterns = [
    path('', ModuleListView.as_view(), name='module_list'),
    path(
        '<int:module_id>/activate/', ToogleModuleActivationView.as_view(), 
        {'active' : True }, name='activate_module'
    ),
    path(
        '<int:module_id>/deactivate/', ToogleModuleActivationView.as_view(), 
        {'active' : False }, name='deactivate_module'
    ),
]