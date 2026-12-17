from .models import Product
from .serializer import ProductSerializer
from rest_framework import viewsets

class ProductViewset(viewsets.ModelViewSet):
    """
        A viewset that provides default `create()`, `retrieve()`, `update()`,
        `partial_update()`, `destroy()` and `list()` actions.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer