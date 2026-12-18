
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import generics

from .models import MenuItem, Order
from .serializers import MenuItemSerializer
from .forms import MenuItemForm, OrderForm


# ==============================
# REST API VIEWS
# ==============================

# GET All Items and POST New Item
class MenuItemListCreateView(generics.ListCreateAPIView):

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


# GET Single Item, UPDATE and DELETE
class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


# ==============================
# TEMPLATE VIEWS
# ==============================

# Home Page
def home(request):

    return render(request, 'menu/home.html')


# Display All Menu Items
def menu_page(request):

    items = MenuItem.objects.all()

    return render(
        request,
        'menu/menu_list.html',
        {'items': items}
    )


# Add Food Item
def menu_create(request):

    form = MenuItemForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('menu-page')

    return render(
        request,
        'menu/menu_form.html',
        {'form': form}
    )


# Update Food Item
def menu_update(request, pk):

    item = get_object_or_404(MenuItem, pk=pk)

    form = MenuItemForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('menu-page')

    return render(
        request,
        'menu/menu_form.html',
        {'form': form}
    )


# Delete Food Item
def menu_delete(request, pk):

    item = get_object_or_404(MenuItem, pk=pk)

    if request.method == 'POST':
        item.delete()
        return redirect('menu-page')

    return render(
        request,
        'menu/menu_confirm_delete.html',
        {'item': item}
    )
# Create Customer Order
def order_create(request):

    form = OrderForm(request.POST or None)

    if form.is_valid():

        order = form.save(commit=False)

        order.total_price = (
            order.food_item.price * order.quantity
        )

        order.save()

        return redirect('order-success')

    return render(
        request,
        'menu/order_form.html',
        {'form': form}
    )


# Order Success Page
def order_success(request):

    return render(request, 'menu/order_success.html')