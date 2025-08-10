from django.db import models
from django import forms

class Employee(models.Model):
    Employee_name = models.CharField(max_length=100)
    Employee_id = models.IntegerField(unique=True)
    Department = models.CharField(max_length=200)
    Designation = models.CharField(max_length=100)
    Basic_pay = models.DecimalField(max_digits=10, decimal_places=2)
    employee_pf = models.DecimalField(max_digits=10, decimal_places=2)
    Allowance = models.DecimalField(max_digits=10, decimal_places=2)
    Net_salary = models.DecimalField(max_digits=10, decimal_places=2)

    
    
    def clean_Employee_id(self):
        employee_id = self.cleaned_data['Employee_id']
        if Employee.objects.filter(Employee_id=employee_id).exists():
            raise forms.ValidationError("Employee ID already exists.")
        return employee_id

    
    def save(self, *args, **kwargs):
        self.Net_salary = self.Basic_pay + self.Allowance - self.employee_pf
        super().save(*args, **kwargs) 

    def __str__(self):
        return self.Employee_name