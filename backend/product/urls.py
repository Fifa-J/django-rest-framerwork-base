from django.urls import path

from .views import CreateOrShowProductView, ProductMixinsView

urlpatterns = [
    # path('<int:pk>/', DetailProductview.as_view()),
    # path('<int:pk>/update', UpdateProductView.as_view()),
    # path('<int:pk>/delete', DeleteProductView.as_view()),
    # path('create/', CreateProductView.as_view()),
    # path('list/', ListProductView.as_view()),
    path('create-show/', CreateOrShowProductView.as_view()),
    
    path('<int:pk>/', ProductMixinsView.as_view(), name ='product-detail'),
    path('<int:pk>/update/', ProductMixinsView.as_view(), name ='product-update'),
    path('<int:pk>/delete/', ProductMixinsView.as_view()),
    path('create/', ProductMixinsView.as_view()),
    path('list/', ProductMixinsView.as_view()),
] 