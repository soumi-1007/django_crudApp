from django.urls import path
from .views import student_list, student_detail

urlpatterns = [
    path('students/', student_list, name='students'),
    path('students/<int:id>/', student_detail, name='student-detail'),
]
