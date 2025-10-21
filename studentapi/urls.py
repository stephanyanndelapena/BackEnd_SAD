from django.urls import path
from .views import view_students, add_student

urlpatterns = [
    path('students/', view_students, name='view-students'),      # GET: /api/students/
    path('students/add/', add_student, name='add-student'),      # POST: /api/students/add/
]