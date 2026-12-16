from .serializer import ProductSerializer
from .models import Product
from rest_framework import mixins, generics
from api.mixins import StaffEditorPermissionsMixin

#Here we use base view django rest framework
# Detail view
class DetailProductview(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    

# Create 
class CreateProductView(StaffEditorPermissionsMixin, generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
#update
class UpdateProductView(
    StaffEditorPermissionsMixin,
    generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
# Delete
class DeleteProductView(StaffEditorPermissionsMixin, generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'
    
# View / 
class ListProductView(generics.ListAPIView): 
    
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    # add filter
    def get_queryset(self):
        return super().get_queryset().filter(name='Raisin')
    
# ListCreateAPIView 
class CreateOrShowProductView(
    StaffEditorPermissionsMixin,
    generics.ListCreateAPIView):
    # or We can use ListCreateAPIView
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


# Mixins are reusable classes that each add one action (list, create, retrieve, update, destroy) to a view, 
# and are combined with GenericAPIView to avoid rewriting the same code.  
class ProductMixinsView(
    StaffEditorPermissionsMixin,
    mixins.CreateModelMixin, 
    mixins.UpdateModelMixin, 
    mixins.DestroyModelMixin, 
    mixins.ListModelMixin, 
    mixins.RetrieveModelMixin,
    generics.GenericAPIView):
    
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        if pk is not None:
            return self.retrieve(request, *args, **kwargs)   # détail d'un produit
        return self.list(request, *args, **kwargs)           # liste des produits

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)