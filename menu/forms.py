
from django import forms
from .models import MenuItem, Order


class MenuItemForm(forms.ModelForm):

    class Meta:
        model = MenuItem

        fields = [
            'item_name',
            'price',
            'food_type',
            'description'
        ]
from .models import MenuItem, Order


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order

        fields = [
            'customer_name',
            'mobile_number',
            'food_item',
            'quantity'
        ]