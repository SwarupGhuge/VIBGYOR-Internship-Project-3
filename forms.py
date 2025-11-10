from django import forms
from .models import Employee

class Employeeform(forms.ModelForm):
    class Meta:
        model = Employee
        fields = "__all__"

        widgets = {
            'Password':forms.PasswordInput(
                attrs={'class':'form-control','placeholder':"Enter password"}
            )
        }

    