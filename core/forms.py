from django import forms
from .models import Employee, Department, Designation

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        widgets = {
            'doj': forms.DateInput(attrs={'type': 'date'}),
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'dom': forms.DateInput(attrs={'type': 'date'}),
        }