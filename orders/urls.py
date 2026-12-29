from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_history, name='order_history'),
    path('account/', views.my_account, name='my_account'),
    path('<str:order_number>/', views.order_detail, name='order_detail'),
]