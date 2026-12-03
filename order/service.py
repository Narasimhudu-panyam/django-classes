from django import forms
from django.core.validators import RegexValidator


DISH_CHOICES = [
    ("", "-- Select a Dish --"),
    ("Pizza", "Pizza - Rs 100"),
    ("Burger", "Burger - Rs 60"),
    ("Pasta", "Pasta - Rs 75"),
    ("Salad", "Salad - Rs 50"),
    ("Sushi", "Sushi - Rs 120"),
    ("Tacos", "Tacos - Rs 80"),
]


class ServiceForm(forms.Form):
    customer_name = forms.CharField(
        max_length=100, 
        required=True,
        label="Customer Name", 
        widget=forms.TextInput(attrs={"placeholder": "Enter customer name"})
    )
    
    contact_no = forms.CharField(
        max_length=10,
        min_length=10,
        required=True,
        label="Contact No",
        validators=[
            RegexValidator(
                regex=r"^\d{10}$",
                message="Contact number must be exactly 10 digits."
            )
        ],
        widget=forms.TextInput(attrs={
            "placeholder": "Enter 10-digit number",
            "pattern": r"\d{10}",
            "title": "Please enter exactly 10 digits"
        })
    )
    
    dish_name = forms.ChoiceField(
        choices=DISH_CHOICES,
        required=True,
        label="Select Dish"
    )
    
    mail = forms.EmailField(
        required=True,
        label="Mail", 
        widget=forms.EmailInput(attrs={"placeholder": "example@email.com"})
    )

    def clean_contact_no(self):
        contact = self.cleaned_data.get("contact_no", "").strip()
        if not contact.isdigit() or len(contact) != 10:
            raise forms.ValidationError("Contact number must be exactly 10 digits.")
        return contact

    def clean_mail(self):
        mail = self.cleaned_data.get("mail", "").strip()
        if "@" not in mail:
            raise forms.ValidationError("Mail must be a valid email containing '@'.")
        return mail

    def clean_dish_name(self):
        dish = self.cleaned_data.get("dish_name")
        if not dish:
            raise forms.ValidationError("Please select a dish from the list.")
        return dish
