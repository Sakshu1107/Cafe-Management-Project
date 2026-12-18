
from django.urls import path
from . import views

urlpatterns = [

    # Home Page
    path('', views.home, name='home'),

    # Menu Page
    path('menu-page/', views.menu_page, name='menu-page'),

    # Food Item CRUD
    path('add-item/', views.menu_create, name='menu-create'),

    path('update-item/<int:pk>/', views.menu_update, name='menu-update'),

    path('delete-item/<int:pk>/', views.menu_delete, name='menu-delete'),

    # Customer Order
    path('place-order/', views.order_create, name='order-create'),

    path('order-success/', views.order_success, name='order-success'),

]
