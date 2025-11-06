from django.db import models
from django.utils import timezone

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Designation(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    empcode = models.CharField(max_length=20, unique=True)  # Used for login
    name = models.CharField(max_length=200)
    doj = models.DateField()  # Date of Joining
    dob = models.DateField()  # Date of Birth
    dom = models.DateField(null=True, blank=True)  # Date of Marriage, optional
    reportingto = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)  # Self-referential FK for manager
    photo = models.ImageField(upload_to='employee_photos/')  # Store employee face photo
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    designation = models.ForeignKey(Designation, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.empcode} - {self.name}"

class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')  # FK to Employee (using empcode internally)
    date = models.DateField(default=timezone.now)
    timein = models.TimeField(null=True, blank=True)
    timeout = models.TimeField(null=True, blank=True)

    class Meta:
        unique_together = ('employee', 'date')  # One attendance per employee per day

    def __str__(self):
        return f"{self.employee.empcode} - {self.date}"