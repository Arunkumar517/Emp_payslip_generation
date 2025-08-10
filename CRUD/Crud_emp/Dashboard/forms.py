from django import forms
from .models import Employee
from Dashboard.models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [ 
            'Employee_name',
            'Employee_id',
            'Department',
            'Designation',
            'Basic_pay',
            'employee_pf',
            'Allowance'
      ]