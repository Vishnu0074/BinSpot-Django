from django.urls import path
from .views import BinListCreate

urlpatterns = [
    path('bins/', BinListCreate.as_view(), name='bin-list-create'),
]