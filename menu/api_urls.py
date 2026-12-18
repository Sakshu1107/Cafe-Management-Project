from django.urls import path
from . import views

urlpatterns = [

    path(
        'menu/',
        views.MenuItemListCreateView.as_view(),
        name='menu-list-create'
    ),

    path(
        'menu/<int:pk>/',
        views.MenuItemDetailView.as_view(),
        name='menu-detail'
    ),

]