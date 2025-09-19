from rest_framework import generics
from .models import Bin
from .serializers import BinSerializer

class BinListCreate(generics.ListCreateAPIView):
    queryset = Bin.objects.all()
    serializer_class = BinSerializer