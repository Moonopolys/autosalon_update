from django.urls import path

from .views import home, car_by_brand, car_detail

urlpatterns = [
    path('', home, name='home'),
    path('brands/<int:brand_id>/', car_by_brand, name='by_brand'),
    path('cars/<int:pk>/', car_detail, name='detail'),

]
