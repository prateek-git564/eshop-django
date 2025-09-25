from django.urls import path
from . import views
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



urlpatterns = [
    path('home/', views.aa, name = "aa"),
    path('pr/upload_images/', views.upload_product_images, name='photo_upload'),
    path('product/', views.chani, name="get_products"),
    path('products/<int:pk>/', views.aaru, name='details hai yo'),
    path('<int:pk>/rev/', views.create_review, name='ceate_update_review'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh')
]
