from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import Todo
from .serializers import TodoSerializer

class TodoPagination(PageNumberPagination):
    page_size=2

class TodoViewSet(viewsets.ModelViewSet):
    queryset=Todo.objects.all().order_by("created")
    serializer_class=TodoSerializer
    pagination_class=TodoPagination



# Create your views here.
