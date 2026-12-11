from django import forms

from .models import Dish, Order


class OrderForm(forms.ModelForm):
    quantity = forms.IntegerField(
        min_value=1,
        label="Quantity",
        widget=forms.NumberInput(attrs={"min": 1, "placeholder": "Enter quantity"}),
    )

    class Meta:
        model = Order
        fields = ["customer_name", "dish", "quantity", "parcel"]
        labels = {
            "dish": "Select Dish",
            "quantity": "Quantity",
            "parcel": "Parcel order",
        }
        widgets = {
            "customer_name": forms.TextInput(attrs={"placeholder": "Enter your name"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["dish"].queryset = Dish.objects.filter(is_available=True).order_by("name")
        self.fields["dish"].required = True
        self.fields["quantity"].required = True
