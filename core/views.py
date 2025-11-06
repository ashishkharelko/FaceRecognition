from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required  # If using auth
from .models import Employee, Attendance
from .forms import EmployeeForm
from .utils import mark_attendance
from django.utils import timezone
from datetime import datetime

def home(request):
    return render(request, 'core/home.html')

@login_required  # Optional: For admin
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'core/add_employee.html', {'form': form})

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'core/employee_list.html', {'employees': employees})

def face_login(request):
    if request.method == 'POST':
        empcode = request.POST.get('empcode')
        action = request.POST.get('action')  # 'checkin' or 'checkout'
        is_checkin = action == 'checkin'
        result = mark_attendance(empcode, is_checkin)
        return render(request, 'core/face_login.html', {'result': result})
    return render(request, 'core/face_login.html')

def monthly_report(request, empcode, year, month):
    employee = get_object_or_404(Employee, empcode=empcode)
    start_date = datetime(year, month, 1).date()
    end_date = (start_date + timezone.timedelta(days=31)).replace(day=1) - timezone.timedelta(days=1)
    
    attendances = Attendance.objects.filter(
        employee=employee,
        date__range=(start_date, end_date)
    ).order_by('date')
    
    return render(request, 'core/monthly_report.html', {
        'employee': employee,
        'attendances': attendances,
        'month': month,
        'year': year,
    })