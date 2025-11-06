from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_employee/', views.add_employee, name='add_employee'),
    path('employees/', views.employee_list, name='employee_list'),
    path('face_login/', views.face_login, name='face_login'),
    path('report/<str:empcode>/<int:year>/<int:month>/', views.monthly_report, name='monthly_report'),
]